import os
import numpy as np
import librosa
import pygame
import time
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, confusion_matrix
import joblib

# ========== PLAY AUDIO ==========
def play_audio(file_path):
    pygame.mixer.init()
    try:
        pygame.mixer.music.load(file_path)
        pygame.mixer.music.play()
        print(f"Memutar {os.path.basename(file_path)}...")
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
    except Exception as e:
        print(f"Gagal memutar audio: {e}")
    finally:
        pygame.mixer.music.stop()
        pygame.mixer.quit()

# ========== EKSTRAKSI FITUR ==========
def extract_features(file_path):
    y, sr = librosa.load(file_path, sr=None, mono=True)

    zcr = librosa.feature.zero_crossing_rate(y)[0]
    zcr_mean = np.mean(zcr)

    energy = np.array([sum(abs(y[i:i+2048]**2)) for i in range(0, len(y), 512)])
    energy_mean = np.mean(energy)

    sc = librosa.feature.spectral_centroid(y=y, sr=sr)[0]
    sc_mean = np.mean(sc)

    sb = librosa.feature.spectral_bandwidth(y=y, sr=sr)[0]
    sb_mean = np.mean(sb)

    ro = librosa.feature.spectral_rolloff(y=y, sr=sr)[0]
    ro_mean = np.mean(ro)

    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    mfcc_1_mean = np.mean(mfcc[0])
    mfcc_2_mean = np.mean(mfcc[1])

    tempo, _ = librosa.beat.beat_track(y=y, sr=sr)
    tempo = float(tempo)

    y_harm, y_perc = librosa.effects.hpss(y)
    harmonic_ratio = np.sum(y_harm**2) / np.sum(y**2)

    return {
        'zcr_mean': zcr_mean,
        'energy_mean': energy_mean,
        'spectral_centroid_mean': sc_mean,
        'spectral_bandwidth_mean': sb_mean,
        'spectral_rolloff_mean': ro_mean,
        'mfcc_1_mean': mfcc_1_mean,
        'mfcc_2_mean': mfcc_2_mean,
        'tempo': tempo,
        'harmonic_ratio': harmonic_ratio
    }

# ========== PROSES FOLDER DATA ==========
def extract_all_features(data_dir='Data', output_csv='fitur_audio.csv'):
    rows = []
    labels = ['musik', 'suara']
    total_files = 0
    processed_files = 0

    print("🔍 Mencari file audio...")

    for label in labels:
        folder = os.path.join(data_dir, label)
        if not os.path.isdir(folder):
            print(f"❌ Folder tidak ditemukan: {folder}")
            continue

        print(f"\n📁 Processing folder: {label}/")
        files_in_folder = 0

        for fname in os.listdir(folder):
            if fname.endswith('.wav') or fname.endswith('.mp3'):
                total_files += 1
                files_in_folder += 1
                path = os.path.join(folder, fname)
                try:
                    print(f"  🔄 Processing: {fname}")
                    features = extract_features(path)
                    features['label'] = label
                    features['filename'] = fname
                    rows.append(features)
                    processed_files += 1
                    print(f"  ✅ Success: {fname}")
                except Exception as e:
                    print(f"  ❌ Failed: {fname} - {e}")

        print(f"  📊 Files in {label}/: {files_in_folder}")

    if len(rows) == 0:
        print("\n❌ Tidak ada file audio yang berhasil diproses!")
        print("💡 Pastikan ada file .wav atau .mp3 di folder Data/musik/ dan Data/suara/")
        return None

    df = pd.DataFrame(rows)
    df.to_csv(output_csv, index=False)

    print(f"\n✅ Ekstraksi fitur selesai!")
    print(f"📊 Total files found: {total_files}")
    print(f"✅ Successfully processed: {processed_files}")
    print(f"📈 Classes: {df['label'].value_counts().to_dict()}")
    print(f"💾 Fitur disimpan ke: {output_csv}")

    return df

# ========== TRAIN MODEL ==========
def train_model(csv_file='fitur_audio.csv', model_file='model_klasifikasi.pkl'):
    try:
        if not os.path.exists(csv_file):
            print(f"❌ File {csv_file} tidak ditemukan!")
            print("💡 Jalankan menu 1 terlebih dahulu untuk mengekstrak fitur.")
            return None

        df = pd.read_csv(csv_file)

        if df.empty:
            print("❌ File CSV kosong!")
            return None

        if len(df['label'].unique()) < 2:
            print("❌ Data hanya memiliki satu kelas!")
            return None

        print(f"📊 Data loaded: {len(df)} samples")
        print(f"📈 Classes: {df['label'].value_counts().to_dict()}")

        X = df.drop(columns=['filename', 'label'])
        y = df['label']

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.5, random_state=42, stratify=y
        )

        print(f"🎯 Training samples: {len(X_train)}")
        print(f"🧪 Test samples: {len(X_test)}")

        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X_train, y_train)

        y_pred = model.predict(X_test)

        print("\n=== CLASSIFICATION REPORT ===")
        print(classification_report(y_test, y_pred))
        print("=== CONFUSION MATRIX ===")
        print(confusion_matrix(y_test, y_pred))

        joblib.dump(model, model_file)
        print(f"✅ Model disimpan ke: {model_file}")
        return model

    except Exception as e:
        print(f"❌ Error saat training model: {e}")

    return None

# ========== PREDIKSI SATU FILE ==========
def predict_audio(file_path, model_path='model_klasifikasi.pkl', musik_threshold=0.4):
    try:
        if not os.path.exists(model_path):
            print(f"❌ File model {model_path} tidak ditemukan!")
            print("💡 Jalankan menu 2 terlebih dahulu untuk melatih model.")
            return None

        model = joblib.load(model_path)

        features = extract_features(file_path)
        df = pd.DataFrame([features])

        prediction = model.predict(df)[0]
        proba = model.predict_proba(df)[0]
        class_index = np.argmax(proba)
        confidence = proba[class_index]
        pred_label = model.classes_[class_index]

        # Gunakan threshold untuk override label jika perlu
        if pred_label == 'musik' and confidence < musik_threshold:
            final_label = 'suara'
        else:
            final_label = pred_label

        print(f"\n🎵 File '{os.path.basename(file_path)}' diprediksi sebagai: {final_label.upper()}")
        print(f"📊 Confidence: {confidence * 100:.1f}%")

        return final_label

    except Exception as e:
        print(f"❌ Error saat prediksi: {e}")

    return None

# ========== MENU UTAMA ==========
def main():
    while True:
        print("\n=== MENU UTAMA ===")
        print("1. Ekstrak fitur dari folder Data/")
        print("2. Latih model klasifikasi")
        print("3. Prediksi file audio")
        print("4. Keluar")
        pilihan = input("Pilih opsi (1/2/3/4): ")

        if pilihan == '1':
            extract_all_features()
        elif pilihan == '2':
            train_model()
        elif pilihan == '3':
            path = input("Masukkan path file audio (WAV/MP3): ")
            if not os.path.isfile(path):
                print("❌ File tidak ditemukan.")
                continue

            try:
                threshold_input = input("Masukkan threshold musik (default = 0.4): ")
                musik_threshold = float(threshold_input) if threshold_input.strip() != "" else 0.4
            except ValueError:
                print("❌ Input threshold tidak valid. Menggunakan default 0.4.")
                musik_threshold = 0.4

            play_audio(path)
            predict_audio(path, musik_threshold=musik_threshold)
        elif pilihan == '4':
            print("👋 Keluar dari program. Sampai jumpa!")
            break
        else:
            print("❌ Pilihan tidak valid. Coba lagi.")

if __name__ == "__main__":
    main()
