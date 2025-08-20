# Unduh model MNIST TF.js ke folder ./model
# Cara pakai:
#   python download_model.py
# Lalu jalankan aplikasi (buka index.html via Live Server / hosting statis) atau upload ke GitHub Pages.

import os, json, urllib.request

BASE_URL = "https://storage.googleapis.com/tfjs-examples/mnist/dist"  # basis lokasi model
TARGET_DIR = os.path.join(os.path.dirname(__file__), "model")
MODEL_JSON_URL = f"{BASE_URL}/model.json"

def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path, exist_ok=True)

def download_file(url, dest_path):
    print(f"Mengunduh: {url}")
    with urllib.request.urlopen(url) as response:
        data = response.read()
    with open(dest_path, "wb") as f:
        f.write(data)
    size_kb = os.path.getsize(dest_path) / 1024
    print(f"✔ Selesai: {dest_path} ({size_kb:.1f} KB)")

def main():
    ensure_dir(TARGET_DIR)

    # 1) Unduh model.json
    model_json_path = os.path.join(TARGET_DIR, "model.json")
    download_file(MODEL_JSON_URL, model_json_path)

    # 2) Baca model.json untuk mencari daftar file bobot (weightsManifest)
    with open(model_json_path, "r", encoding="utf-8") as f:
        model_spec = json.load(f)

    manifests = model_spec.get("weightsManifest", [])
    paths = []
    for m in manifests:
        paths.extend(m.get("paths", []))

    # 3) Unduh semua shard .bin sesuai daftar
    for p in paths:
        url = f"{BASE_URL}/{p}"
        dest = os.path.join(TARGET_DIR, p)
        # pastikan subfolder jika ada
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        download_file(url, dest)

    print("\\nSemua file model berhasil diunduh ke folder ./model")
    print("Sekarang Anda bisa menjalankan aplikasi atau mengunggah folder ke GitHub Pages.")

if __name__ == "__main__":
    main()
