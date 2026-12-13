# Aturan Sinematografi, Variasi Sudut Kamera & Lip-Sync (WAJIB SEMUA AI!)

> **Evaluasi Kritis Yahana (13 Des 2026):**
> 1. **DILARANG** membuat semua foto dari sudut depan tengah (*front-facing center*) — itu membuat video terasa kaku & monoton seperti poster, bukan film!
> 2. **WAJIB ADA PERCAKAPAN (DIALOG) & LIP-SYNC** agar terasa seperti film drama K-Drama nyata, bukan slideshow narator!
> 3. **DILARANG SKIP CERITA TERLALU JAUH:** Episode 1 Long-Form minimal **7–9 menit (80 scene sinematik × 6–7 detik)** dengan sambungan aksi yang rapat dari awal sampai akhir.

---

## 1. Aturan Rotasi 8 Sudut Kamera Film (TIDAK BOLEH 2 Shot Depan Berturut-turut!)

Setiap adegan di naskah wajib memakai kode sudut kamera di bawah ini secara bergantian (**Rule of Thirds + 180° Continuity Rule**):

| Kode | Sudut Kamera | Deskripsi Visual & Efek Film |
|---|---|---|
| **`WIDE-EST`** | Wide Establishing / Aerial | Menunjukkan skala lokasi Seoul, atap, gang, atau apartemen. |
| **`OTS`** | Over-the-Shoulder (Dari Belakang Bahu) | **WAJIB untuk adegan dialog!** Kamera di belakang bahu Pembicara A (blur tipis) menghadap wajah Pembicara B yang sedang berbicara (sepertiga kiri/kanan frame). |
| **`SIDE-90`** | Side Profile 90° / Tracking Samping | Kamera sejajar menyamping saat berlari, berjalan, menoleh, atau menghindar serangan — memberi rasa gerak film asli! |
| **`LOW-UP`** | Low-Angle (Kamera Rendah Menengadah) | Kamera dekat lantai/genangan air menatap ke atas — membuat Kayden atau pengejar tampak besar & mengintimidasi! |
| **`HIGH-DOWN`** | High-Angle / Top-Down | Kamera tinggi menunduk ke bawah — menunjukkan isolasi, kejar-kejaran di gang, atau sudut pandang manusia menatap kucing kecil! |
| **`POV`** | Point of View (Sudut Pandang Mata Karakter) | Kamera = mata Jiwoo (menyorot senter ke kardus) atau mata Kayden Kucing (menengadah melihat wajah Jiwoo yang tinggi). |
| **`ECU`** | Extreme Close-Up Insert | Detail dramatis tanpa wajah penuh: mata menyala, tetesan darah jatuh ke genangan, tangan mengepal petir, kaleng makanan kucing dibuka, kumis bergetar listrik, tangan menjatuhkan selimut. |
| **`3/4-OFF`** | Three-Quarter Off-Center (Rule of Thirds) | Karakter ditempatkan di **sepertiga kiri atau kanan frame** (bukan di tengah!), menatap ke arah ruang kosong lawan bicaranya (*eyeline match*). |

> **ATURAN KERAS:** Jika Scene N memakai `3/4-OFF` menghadap kanan, maka Scene N+1 **WAJIB** membalas dengan `OTS` / `ECU` / `SIDE-90` / `LOW-UP` / `POV` — **DILARANG** dua kali berturut-turut menghadap lurus ke kamera tengah!

---

## 2. Aturan Dialog & Lip-Sync (Suara + Gerakan Bibir Sinkron!)

Setiap scene yang memiliki dialog (`[KAYDEN]`, `[JIWOO]`, `[PURSUER]`) **WAJIB** menerapkan 2 jalur agar kompatibel dengan semua generator video AI:

### Jalur A — Generator Video dengan Native Dialogue & Lip-Sync (Google Flow / Veo 3 / Sora / Kling Audio)
- Masukkan kalimat dialog persis di dalam tanda kutip pada Motion Prompt + arahan intonasi & gerakan mulut:
  ```text
  SPEAKING LIP-SYNC: [Character] speaks clearly with natural jaw, lip, and breath movement synchronized to the exact spoken English line ("..."), matching facial emotion and eye contact.
  ```
- **JANGAN** pernah menulis `"No dialogue"` pada adegan percakapan!

### Jalur B — Audio-Driven Lip-Sync (Kling AI Lip-Sync / HeyGen / Hedra / Sync Labs)
- Jalankan `python episodes/eleceed-ep01-full/generate_dialogue_audio.py` untuk membuat file audio dialog terpisah per scene & per tokoh:
  - `dialogue_audio/scene_XX_kayden.mp3` *(suara pria dewasa dalam, tenang, tajam & arogan)*
  - `dialogue_audio/scene_XX_jiwoo.mp3` *(suara remaja pria hangat, ramah, polos & ekspresif)*
  - `dialogue_audio/scene_XX_pursuer.mp3` *(suara antagonis dingin & mengancam)*
- Buat dulu klip video I2V dengan mulut natural, lalu upload klip MP4 + file `dialogue_audio/scene_XX_*.mp3` ke fitur **Lip-Sync** di Kling AI agar gerakan bibir 100% sinkron per suku kata!

---

## 3. Aturan Kontinuitas Tanpa Skip (Match-Cut Bridge)
- Setiap scene memiliki catatan **`Cut From → Cut To`**:
  - Arah gerak karakter harus konsisten (jika berjalan dari kiri ke kanan, scene berikutnya tetap lanjut kiri ke kanan).
  - Baju basah tetap basah sampai adegan handuk/ganti baju di apartemen (Act 5).
  - Luka gores pipi Kayden tetap konsisten di seluruh Act 1–2; luka kecil kucing tetap konsisten sampai dibersihkan Jiwoo di Act 5.
