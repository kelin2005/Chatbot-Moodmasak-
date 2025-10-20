import os
import io
from typing import List, Dict

import streamlit as st
import google.generativeai as genai
from PyPDF2 import PdfReader

import config_gemini as cfg
from pdf_recipes import get_all_pdf_recipes


# ==================== PAGE CONFIG ====================
st.set_page_config(page_title=cfg.PAGE_TITLE, page_icon=cfg.PAGE_ICON, layout=cfg.LAYOUT)


# ==================== HELPERS ====================
def get_api_key() -> str:
    # Priority: sidebar input > st.secrets > env > config default
    key = st.session_state.get("_api_key_override") or st.secrets.get("GEMINI_API_KEY", "") or os.getenv("GEMINI_API_KEY", "") or cfg.GEMINI_API_KEY
    return key


def build_system_prompt(style: str, diet: str, spice: str, domain: str, memory_snippets: List[str]) -> str:
    extra = []
    if style:
        extra.append(f"Gaya bahasa: {style}.")
    if diet and diet != "Bebas":
        extra.append(f"Batasan diet: {diet}.")
    if spice and spice != "Netral":
        extra.append(f"Preferensi level pedas: {spice}.")
    if domain:
        extra.append(f"Fokus domain pengetahuan: {domain}.")
    if memory_snippets:
        extra.append("Ringkasan memori percakapan: " + " | ".join(memory_snippets[-3:]))

    return cfg.SYSTEM_PROMPT + "\n\n" + "\n".join(extra)


def ensure_model(model_name: str | None = None, generation_config: Dict | None = None):
    api_key = get_api_key()
    if not api_key or api_key == "your-gemini-api-key-here":
        return None
    genai.configure(api_key=api_key)
    selected_model = model_name or st.session_state.get("model_name", cfg.GEMINI_MODEL)
    gen_cfg = generation_config or cfg.GENERATION_CONFIG
    model = genai.GenerativeModel(
        model_name=selected_model,
        generation_config=gen_cfg,
        safety_settings=cfg.SAFETY_SETTINGS,
    )
    return model


def extract_pdf_text(uploaded_bytes: bytes) -> str:
    try:
        reader = PdfReader(io.BytesIO(uploaded_bytes))
        pages = []
        for p in reader.pages:
            try:
                pages.append(p.extract_text() or "")
            except Exception:
                pages.append("")
        return "\n".join(pages)
    except Exception:
        return ""


def list_available_models() -> list:
    """Return a list of model names that support generateContent for this API key."""
    models = []
    try:
        api_key = get_api_key()
        if not api_key or api_key == "your-gemini-api-key-here":
            return models
        genai.configure(api_key=api_key)
        for m in genai.list_models():
            # Some SDKs expose 'supported_generation_methods' as a set/list
            methods = getattr(m, "supported_generation_methods", []) or []
            name = getattr(m, "name", None)
            if name and ("generateContent" in methods or "generate_content" in methods):
                # Model names sometimes come like "models/gemini-1.5-pro" -> keep the tail only
                if name.startswith("models/"):
                    name = name.split("/", 1)[1]
                models.append(name)
    except Exception:
        # Fall back silently; caller will use static list
        pass
    return sorted(list(dict.fromkeys(models)))


# ==================== SIDEBAR ====================
with st.sidebar:
    st.header("⚙️ Konfigurasi")
    api_key_input = st.text_input("Gemini API Key", type="password", placeholder="AIza...", help="Bisa juga pakai .env atau st.secrets")
    if api_key_input:
        st.session_state["_api_key_override"] = api_key_input

    st.subheader("Gaya & Preferensi")
    style = st.selectbox("Gaya bahasa", ["Santai", "Formal"], index=0)
    diet = st.selectbox("Diet", ["Bebas", "Vegetarian", "Vegan", "Halal"], index=0)
    spice = st.selectbox("Level pedas", ["Netral", "Mild", "Sedang", "Pedas"], index=0)
    domain = st.text_input("Fokus domain", value="Resep rumahan Indonesia")
    enable_memory = st.toggle("Aktifkan memori percakapan", value=cfg.ENABLE_MEMORY)

    st.subheader("Model")
    dynamic_models = list_available_models()
    fallback_models = [
        "gemini-1.5-flash-latest",
        "gemini-1.5-pro-latest",
        "gemini-1.5-flash",
        "gemini-1.5-pro",
    ]
    model_options = dynamic_models if dynamic_models else fallback_models
    if not dynamic_models:
        st.caption("Model list dinamis tidak tersedia untuk key ini. Menggunakan daftar fallback.")
    model_name = st.selectbox(
        "Model Gemini",
        model_options,
        index=0,
        help="Pilih model yang tersedia untuk akun Anda."
    )
    st.session_state["model_name"] = model_name

    st.subheader("Model Params")
    temperature = st.slider("Temperature", 0.0, 1.5, float(cfg.GENERATION_CONFIG.get("temperature", 0.8)), 0.05)
    top_p = st.slider("Top-p", 0.1, 1.0, float(cfg.GENERATION_CONFIG.get("top_p", 0.95)), 0.05)
    top_k = st.slider("Top-k", 1, 100, int(cfg.GENERATION_CONFIG.get("top_k", 40)), 1)
    max_tokens = st.slider("Max tokens", 128, 2048, int(cfg.GENERATION_CONFIG.get("max_output_tokens", 1000)), 32)

    # Update session config for generation
    if "gen_cfg" not in st.session_state:
        st.session_state["gen_cfg"] = dict(cfg.GENERATION_CONFIG)
    st.session_state["gen_cfg"].update({
        "temperature": temperature,
        "top_p": top_p,
        "top_k": top_k,
        "max_output_tokens": max_tokens,
    })

    st.divider()
    st.subheader("📄 Resep PDF")
    pdf_path = os.path.join(os.getcwd(), "ref-simple-resep-30-hari.pdf")
    if os.path.exists(pdf_path):
        with open(pdf_path, "rb") as f:
            st.download_button("Unduh Buku Resep 30 Hari (PDF)", f, file_name="resep_30_hari.pdf", mime="application/pdf", use_container_width=True)
    uploaded_pdf = st.file_uploader("Upload PDF resep kamu (opsional)", type=["pdf"], accept_multiple_files=False)
    uploaded_pdf_text = None
    if uploaded_pdf is not None:
        uploaded_pdf_bytes = uploaded_pdf.read()
        uploaded_pdf_text = extract_pdf_text(uploaded_pdf_bytes)
        st.caption(f"PDF diupload. Karakter teks: {len(uploaded_pdf_text)}")


# ==================== SESSION STATE ====================
if "messages" not in st.session_state:
    st.session_state.messages = []  # {role, content}
if "memory" not in st.session_state:
    st.session_state.memory = []  # short summaries


# ==================== HEADER ====================
st.title("🍳 MoodMasak - Gemini Chatbot")
st.caption("Asisten AI untuk resep sesuai mood, gaya santai/formal, dan preferensi diet")


# ==================== WELCOME ====================
if len(st.session_state.messages) == 0:
    with st.chat_message("assistant"):
        st.markdown(cfg.WELCOME_MESSAGE)


# ==================== SHOW HISTORY ====================
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])


# ==================== CHAT INPUT ====================
user_prompt = st.chat_input("Tulis pesan di sini...")

if user_prompt:
    st.session_state.messages.append({"role": "user", "content": user_prompt})
    with st.chat_message("user"):
        st.markdown(user_prompt)

    # Prepare model
    gen_cfg = st.session_state.get("gen_cfg", cfg.GENERATION_CONFIG)
    model = ensure_model(st.session_state.get("model_name"), gen_cfg)

    with st.chat_message("assistant"):
        if model is None:
            st.warning("Set GEMINI_API_KEY dulu di sidebar atau .env")
            response_text = "Silakan set API key terlebih dahulu."
        else:
            try:
                # Build conversational history for Gemini
                memory_snips = st.session_state.memory if enable_memory else []
                system_prompt = build_system_prompt(style, diet, spice, domain, memory_snips)

                history_parts = [{"role": "user", "parts": system_prompt}]
                for m in st.session_state.messages:
                    if m["role"] == "user":
                        history_parts.append({"role": "user", "parts": m["content"]})
                    else:
                        history_parts.append({"role": "model", "parts": m["content"]})

                # If user uploaded a PDF, append brief context so model can reference it
                if uploaded_pdf_text and len(uploaded_pdf_text) > 0:
                    brief = uploaded_pdf_text[:3000]  # cap context
                    history_parts.append({"role": "user", "parts": f"Ringkasan PDF (potongan awal):\n{brief}"})

                # Include curated built-in recipes as a short catalog
                try:
                    all_recipes = get_all_pdf_recipes()
                    catalog = "\n".join([f"- {r['nama']} ({r['kategori']})" for r in all_recipes[:20]])
                    history_parts.append({"role": "user", "parts": f"Katalog resep contoh:\n{catalog}"})
                except Exception:
                    pass

                # Use a fresh model instance with current gen_cfg
                live_model = genai.GenerativeModel(
                    model_name=st.session_state.get("model_name", cfg.GEMINI_MODEL),
                    generation_config=gen_cfg,
                    safety_settings=cfg.SAFETY_SETTINGS,
                )
                chat = live_model.start_chat(history=history_parts)
                resp = chat.send_message(user_prompt)
                response_text = resp.text if hasattr(resp, "text") else str(resp)

            except Exception as e:
                response_text = f"Terjadi error saat memanggil Gemini: {e}"

        st.markdown(response_text)
    st.session_state.messages.append({"role": "assistant", "content": response_text})

    # Simple memory: store concise summary of user intent/preferences
    if enable_memory:
        try:
            summary_prompt = f"Ringkas dalam 1 kalimat preferensi/diet/mood pengguna dari pesan berikut: '{user_prompt}'. Jawab sangat singkat."
            model_mem = ensure_model(st.session_state.get("model_name"), st.session_state.get("gen_cfg"))
            if model_mem:
                mem_resp = model_mem.generate_content(summary_prompt)
                mem_text = getattr(mem_resp, "text", "").strip()
                if mem_text:
                    st.session_state.memory.append(mem_text)
                    st.session_state.memory = st.session_state.memory[-cfg.MAX_CONVERSATION_HISTORY:]
        except Exception:
            pass


# ==================== FOOTER CONTROLS ====================
col1, col2, col3 = st.columns([1, 1, 2])
with col1:
    if st.button("🔄 Reset", use_container_width=True):
        st.session_state.messages = []
        st.session_state.memory = []
        st.rerun()
with col2:
    if st.button("🧠 Lihat Memori", use_container_width=True):
        st.session_state.setdefault("_show_mem", False)
        st.session_state["_show_mem"] = not st.session_state["_show_mem"]
with col3:
    st.caption("Ditenagai Google Gemini. Pastikan API key valid.")

if st.session_state.get("_show_mem"):
    st.info("\n".join(st.session_state.memory) if st.session_state.memory else "Belum ada memori.")

