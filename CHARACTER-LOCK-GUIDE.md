# Panduan Mengunci Karakter (Character Lock) untuk Semua AI Gratis

> **WAJIB BACA** bagi AI lain (Muse AI / Adi, Gemini Web, Google Whisk, ChatGPT, dll.) atau operator manual saat membuat **Keyframe 16:9 (`frames/scene_06..28.jpg`)** dan **Video Bergerak (`Video Manual/06..28.mp4`)** memakai tools AI gratis agar wajah aktor & kucing **100% TIDAK BERUBAH** dari awal sampai akhir film!

---

## 5 Aturan Emas Character Lock (Anti Ganti Muka!)

### 1. WAJIB Upload Foto Referensi Master (`characters/ref_*.jpg`) — Jangan Cuma Teks!
Teks saja akan selalu menghasilkan wajah aktor berbeda-beda. **SELALU upload foto referensi dari repo ini** pada setiap pembuatan gambar:
- Adegan **Kayden Manusia** (Scene 02–05, 07–08, 28): upload **`characters/ref_kayden_human.jpg`** *(rambut panjang hitam pekat half-up, trench coat hitam, mata biru petir)*
- Adegan **Kayden Kucing Oren** (Scene 09–11, 16, 18–23, 25–28): upload **`characters/ref_kayden_cat.jpg`** *(kucing tabby oren-putih gendut fotorealistis, mata kuning tajam sombong)*
- Adegan **Seo Jiwoo** (Scene 12–15, 17–22, 24, 27): upload **`characters/ref_jiwoo.jpg`** *(remaja SMA Korea, rambut pirang lembut / cream-blonde pendek fluffy, seragam blazer abu-abu gelap + dasi navy longgar)*
- **Adegan 2 Karakter Sekaligus** (Scene 18–22: Jiwoo + Kayden Kucing): upload **KEDUA foto** (`ref_jiwoo.jpg` + `ref_kayden_cat.jpg`) sekaligus!

### 2. Wajib Tempel Kalimat Pengunci di Awal Prompt
Setiap kali menjalankan prompt dari `episodes/eleceed-ep01-part1/SCRIPT-AND-PROMPTS.md` di AI gambar gratis, **selalu awali dengan kalimat pengunci ini**:
```text
STRICT CHARACTER LOCK: Keep the EXACT same person/cat face, age, hair color, hairstyle, eye color, and clothing from the uploaded reference image(s). Do NOT change facial structure, hair color, or outfit. Only change the pose, camera angle, expression, and environment to match this scene:
```
Lalu tempel **Keyframe Prompt (16:9)** scene yang sedang dikerjakan.

### 3. Trik Kontinuitas Lokasi ("Chaining Reference")
Jika 2 scene terjadi di **tempat & waktu yang sama** (contoh: Scene 07 → Scene 08 di balik kardus gang hujan, atau Scene 20 → Scene 22 di ruang tamu apartemen Jiwoo):
- Upload **`ref_*.jpg`** (kunci wajah) **+ gambar scene sebelumnya** (`scene_07.jpg` saat membuat `scene_08.jpg`) dengan instruksi *"Keep the exact same alley background, lighting, and wet cardboard boxes from the second image."*
- Hasilnya warna langit, bentuk gang, pencahayaan lampu apartemen, dan baju basah akan **100% menyambung seperti syuting film asli**!

### 4. Wajib Mode `Image-to-Video` (Start Frame) Saat Membuat Video Bergerak
- **JANGAN** pernah memakai `Text-to-Video` untuk adegan yang ada tokohnya (pasti ganti wajah!).
- **SELALU** masukkan foto `frames/scene_XX.jpg` yang sudah lolos QC sebagai **Start Frame** di generator video gratis (**Kling AI**, **Hailuo AI**, **PixVerse**, **Google Flow**), lalu tempel **Motion Prompt (I2V)** dari `SCRIPT-AND-PROMPTS.md`.
- Untuk adegan cepat di mana wajah berputar, tambahkan di akhir Motion Prompt: *"Maintain exact facial identity and clothing from the starting frame, smooth 24fps cinema motion, no face morphing."*

### 5. Checklist QC 3 Detik Sebelum Render Video (Wajib Lolos Semua!)
Jangan buang kuota video sebelum foto `scene_XX.jpg` lolos 4 cek ini:
- [ ] **Wajah & rambut 100% cocok kanon?** (Jiwoo = **pirang lembut / cream-blonde**; Kayden Manusia = **hitam panjang half-up**; Kayden Kucing = **oren-putih gendut mata tajam**).
- [ ] **Kostum tidak berubah?** (Trench coat hitam + turtleneck Kayden; blazer abu gelap + kemeja putih + dasi navy Jiwoo).
- [ ] **Rasio 16:9 widescreen, gaya film K-Drama realistis (BUKAN anime/kartun 3D), bebas teks/watermark?**
- [ ] **Sudut kamera & cuaca nyambung** dengan scene sebelumnya?

---

## Rekomendasi Tools AI Gratis Terbaik untuk Character Lock
| Kebutuhan | Tool Gratis Terbaik | Keunggulan Kunci Karakter |
|---|---|---|
| **Foto Keyframe 16:9** | **Google Whisk** (`labs.google/fx/tools/whisk`) | Punya slot terpisah **Subject** (taruh `ref_*.jpg`) + **Scene** + **Style** — paling akurat! |
| **Foto Keyframe 16:9** | **Gemini Web** (`gemini.google.com`) | Tinggal upload `ref_*.jpg` + tempel prompt (pakai Nano Banana gratis harian). |
| **Foto Keyframe 16:9** | **Muse AI (Adi)** | Bisa baca repo GitHub langsung & lampirkan `characters/ref_*.jpg` tiap batch 4 gambar. |
| **Video Bergerak (I2V)** | **Kling AI / Hailuo AI / PixVerse / Google Flow** | Gunakan mode **Image-to-Video (Start Frame)** memakai `frames/scene_XX.jpg` + Motion Prompt! |
