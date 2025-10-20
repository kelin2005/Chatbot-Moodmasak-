"""
Test Context-Aware Conversation Flow
Simulasi percakapan seperti yang user alami
"""

from chatbot import MoodMasakChatbot

# Initialize chatbot
bot = MoodMasakChatbot()

# Simulasi percakapan user
conversation = [
    "halo",
    "mood ku senang banget",
    "rekomendasi menu makanan sesuai mood ku dong",
    "cari resep dong",
]

print("=" * 60)
print("TEST CONTEXT-AWARE CONVERSATION")
print("=" * 60)

for user_input in conversation:
    print(f"\n{'='*60}")
    print(f"USER: {user_input}")
    print(f"{'='*60}")
    response = bot.generate_response(user_input)
    print(f"BOT: {response}")
    print(f"\nMood tersimpan: {bot.last_detected_moods}")

print("\n" + "=" * 60)
print("TEST SELESAI")
print("=" * 60)
