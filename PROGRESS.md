# PROGRESS & CHECKLIST MULTI-AI — Manhwa Live-Action AI Cinema Studio

> **UNTUK SEMUA AI YANG MEMBACA REPO INI (Antigravity, Muse AI / Adi, atau AI Lain):**
> Baca file ini **PERTAMA KALI** sebelum mengerjakan apa pun agar **tidak mengulang pekerjaan yang sudah selesai** dan tahu persis langkah berikutnya!
> **OTORITAS OTONOM PENUH (Arahan Yahana, 13 Des 2026):** Semua AI studio memiliki **persetujuan penuh otomatis** untuk langsung meng-generate keyframe, membuat video, merapikan `Video Manual/`, menyiapkan episode/part berikutnya, melakukan QC, dan auto-push ke GitHub **tanpa perlu menunggu persetujuan manual** selama tetap mematuhi `CHARACTER-LOCK-GUIDE.md` & tidak menggabung film final sebelum semua 28 klip selesai.
> **ATURAN WAJIB:** Setiap kali menyelesaikan satu item di bawah, ubah `[ ]` menjadi `[x]`, catat nama AI + tanggal, lalu commit & push.

---

## Ringkasan Status Proyek Saat Ini

| Item | Status | PIC / Pemilik | Keterangan |
|---|---|---|---|
| **Repo Terpisah Khusus Live-Action** | **SELESAI** | Antigravity | 100% terpisah dari `arcadia-shorts-studio` (ChibiQuest ID) |
| **Episode Aktif (v2 FULL 8 MENIT):** `eleceed-ep01-full` | **NASKAH 80 SCENE SIAP — PRODUKSI SUDUT KAMERA BERAGAM + LIP-SYNC** | Antigravity → Produksi Visual & Lip-Sync | Diupgrade dari 28 scene (3 mnt tanpa dialog) → **80 scene berkesinambungan (±8 menit 35 dtk)** dengan **8 sudut kamera bergantian (anti-depan!)**, **60 baris dialog antar tokoh + Lip-Sync**, dan tanpa skip cerita! |
| **Channel YouTube Baru (Bersih 1 Niche)** | **TERBUAT + SEO LENGKAP** | Antigravity + Yahana | **`Manhwa Live Cinema`** (`@ManhwaLiveCinema`, ID `UC2gQ65WPpINlQaCXFIg1UUw`, email `cahyaseptiawan.live@gmail.com`) — tinggal verifikasi HP (Fitur Menengah), pasang Avatar/Banner, & warm-up 2 hari! |

---

## 1. CHECKLIST YANG SUDAH SELESAI (`[x]`) — JANGAN DIULANG!

### Fondasi Studio & Strategi Channel
- [x] **Struktur repo terpisah** khusus Long-Form 16:9 Manhwa Live-Action AI Cinema (`README.md`, `.gitignore`, `PROGRESS.md`) — *(Antigravity, 13 Des 2026)*
- [x] **Blueprint Channel Baru & Aturan Anti-Copyright** di [`CHANNEL-BLUEPRINT.md`](CHANNEL-BLUEPRINT.md) (branding, bio English, checklist warm-up 2–3 hari, kebijakan Fan-Made bebas panel Webtoon) — *(Antigravity, 13 Des 2026)*

### Episode 1 FULL PILOT v2 (8 Menit | 80 Scene | Full Dialog & Lip-Sync)
- [x] **Aturan Sinematografi Anti-Front-Shot & Lip-Sync** di [`CINEMATOGRAPHY-RULES.md`](CINEMATOGRAPHY-RULES.md) (rotasi 8 sudut kamera: `WIDE-EST`, `OTS`, `SIDE-90`, `LOW-UP`, `HIGH-DOWN`, `POV`, `ECU`, `3/4-OFF` — dilarang 2 shot depan berurutan!) — *(Antigravity, 13 Des 2026)*
- [x] **Naskah Lengkap 8 Babak (80 Scene Berkesinambungan, ±8:35)** di [`episodes/eleceed-ep01-full/SCREENPLAY-8MIN-80SCENES.md`](episodes/eleceed-ep01-full/SCREENPLAY-8MIN-80SCENES.md) — mencakup duel dialog atap, transformasi & pantulan genangan, penyelamatan anak kucing kecepatan super Jiwoo, adegan apartemen penuh, debat kucing berbicara, hingga pengejar datang di depan pintu! — *(Antigravity, 13 Des 2026)*
- [x] **Generator Audio Dialog Per Tokoh Siap Lip-Sync** di [`episodes/eleceed-ep01-full/generate_dialogue_audio.py`](episodes/eleceed-ep01-full/generate_dialogue_audio.py) (suara berbeda untuk Kayden, Kayden Batin, Seo Jiwoo, dan Pengejar — siap upload langsung ke Kling Lip-Sync / Veo 3 / Hedra!) — *(Antigravity, 13 Des 2026)*
- [x] **60 File Audio Dialog Terpisah Per Tokoh (Siap Lip-Sync!)** sudah ter-generate lengkap di lokal `episodes/eleceed-ep01-full/dialogue_audio/` (`scene_02_pursuer.mp3` s.d. `scene_80_kayden.mp3` — suara berbeda untuk Kayden, Kayden Batin, Seo Jiwoo, & Pengejar) — *(Antigravity, 13 Des 2026)*
- [x] **ACT 1 (Scene 01–10) 100% SELESAI + 8/10 ACT 2 = 18 Keyframe 16:9 Sudut Beragam Sudah Siap di `episodes/eleceed-ep01-full/frames/`:**
  - **Act 1 Lengkap (10/10 — `01–10`):** `scene_01` (`WIDE-EST`), `scene_02` (`LOW-UP`), `scene_03` (`OTS`), `scene_04` (`3/4-OFF` kanan), `scene_05` (`ECU` tangan petir), `scene_06` (`SIDE-90` lompat menghindar), `scene_07` (`HIGH-DOWN` kena serangan ungu), `scene_08` (`LOW-UP` petir balasan), `scene_09` (`SIDE-90` lompat tepi atap), `scene_10` (`HIGH-DOWN` pengejar menatap ke bawah) — *(Antigravity, 13 Des 2026)*
  - **Act 2 (8/10):** `scene_11` (`SIDE-90` jalan terluka di gang), `scene_12` (`ECU` darah & percikan di genangan), `scene_13` (`LOW-UP` sepatu gang), `scene_14` (`3/4-OFF` sembunyi balik kardus + senter pengejar di belakang), `scene_16` (`WIDE` pusaran petir), `scene_17` (`HIGH-DOWN` kucing muncul), `scene_18` (`POV` kucing tatap cakar), `scene_20` (`SIDE-90` kucing di kardus kiri + cahaya minimarket di kejauhan kanan) — *(Antigravity, 13 Des 2026)*
- [ ] **Lanjutkan Generate Sisa Keyframe Sudut Beragam (`eleceed-ep01-full/frames/`):** 2 sisa Act 2 (`scene_15` `OTS` & `scene_19` `ECU` pantulan genangan — draft 19 ditolak QC), lalu **Act 3 Seo Jiwoo (`scene_21–32`, wajib rambut pirang lembut `ref_jiwoo.jpg`!)**, dst. hingga `scene_80`!
- [ ] **Generate 80 Klip Video Bergerak + Lip-Sync** di `episodes/eleceed-ep01-full/clips/` (**Google Flow Veo 3.1 - Lite 720p · 24fps · 8 dtk + Audio/Lip-Sync**, JANGAN digabung dulu sebelum lengkap!):
  - **Sudah Ter-download & Lolos `ffprobe` (1280×720, 24fps, 8.0s, H.264 + AAC):** `clips/scene_03.mp4` (`OTS` Pengejar bicara Lip-Sync, 7,04 MB), `clips/scene_04.mp4` (`3/4-OFF` Kayden menyeringai bicara Lip-Sync, 6,08 MB), `clips/scene_05.mp4` (`ECU` tangan sarung kulit petir biru-emas, 6,26 MB) — *(Antigravity via Google Flow, 13 Des 2026)*
  - **Sudah Ter-render di Google Flow (tinggal klik Download):** `scene_01.mp4` (aerial badai Seoul — project `b583fef6-e358-47d8-8211-06f0e07e4547`)
  - **Sisa 10 Kredit Google Flow (refund dari Sc 02):** `scene_02` sempat ditolak filter nama *"Kayden Break"* (10 kredit dikembalikan) — siap retry dengan prompt tanpa nama tokoh (`"Nowhere left to run."`)! Kredit reset harian pukul **21.57 WITA** (+50 kredit/hari = 5 klip/hari).

### Arsip Pilot Awal (28 Scene) & Aset Reusable:
- [x] **Character Lock Bible (3 Aktor K-Drama Realistis)** di [`characters/ELECEED-EP01-CAST.md`](characters/ELECEED-EP01-CAST.md) — *(Antigravity, 13 Des 2026)*
- [x] **3 Gambar Referensi Master Character Lock** sudah digenerate, lolos cek visual, dan **tersimpan langsung di repo** agar semua AI memakai wajah & kucing yang sama persis:
  - [x] [`characters/ref_jiwoo.jpg`](characters/ref_jiwoo.jpg) — Seo Jiwoo (**rambut pirang lembut / light cream-blonde** & mata amber-cokelat sesuai kanon Eleceed, 16:9 ARRI Alexa look)
  - [x] [`characters/ref_kayden_human.jpg`](characters/ref_kayden_human.jpg) — Kayden wujud manusia (**rambut panjang hitam pekat kebiruan half-up**, mata biru petir, trench coat hitam sesuai kanon Eleceed)
  - [x] [`characters/ref_kayden_cat.jpg`](characters/ref_kayden_cat.jpg) — Kayden wujud kucing oren gendut fotorealistis (tatapan sombong berwibawa)
- [x] **Skrip Film 5 Babak + 28 Prompt Keyframe (16:9) + 28 Motion Prompt (I2V)** untuk Veo 3 / Google Flow / Kling AI / Hailuo AI di [`episodes/eleceed-ep01-part1/SCRIPT-AND-PROMPTS.md`](episodes/eleceed-ep01-part1/SCRIPT-AND-PROMPTS.md) — *(Antigravity, 13 Des 2026)*
- [x] **Paket SEO YouTube Global + Chapters + Tags + 3 Prompt Thumbnail High-CTR** di [`episodes/eleceed-ep01-part1/YOUTUBE-SEO.md`](episodes/eleceed-ep01-part1/YOUTUBE-SEO.md) — *(Antigravity, 13 Des 2026)*
- [x] **Skrip Assembly Otomatis 1080p 24fps (`assemble_cinema.py`)** di [`episodes/eleceed-ep01-part1/assemble_cinema.py`](episodes/eleceed-ep01-part1/assemble_cinema.py) (sudah diuji `py_compile` + `--vo-only` sukses: **191,96 detik / 3 menit 12 detik**) — *(Antigravity, 13 Des 2026)*
- [x] **File Subtitle Bahasa Inggris (`.srt`)** siap upload YouTube CC di [`episodes/eleceed-ep01-part1/eleceed-ep01-part1-1080p-24fps.srt`](episodes/eleceed-ep01-part1/eleceed-ep01-part1-1080p-24fps.srt) — *(Antigravity, 13 Des 2026)*
- [x] **Skrip Generator Keyframe (`generate_frames_gemini.py`) & Generator Video (`generate_i2v_gemini.py`)** (butuh Gemini API Paid Tier / billing aktif) — *(Antigravity, 13 Des 2026)*
- [x] **10 Keyframe Start-Frame 16:9 Scene 01–10** sudah digenerate, lolos QC ketat kanon Kayden (manusia hitam half-up & kucing oren gendut), dan tersimpan di repo (`episodes/eleceed-ep01-part1/frames/scene_01..10.jpg`) — *(Antigravity, 13 Des 2026)*
- [x] **5 Klip Video Bergerak Scene 01–05** sudah dibuat manual oleh Yahana & dipindahkan rapi ke folder **`Video Manual/01.mp4` s.d. `Video Manual/05.mp4`** *(JANGAN digabung jadi 1 dulu sampai semua 28 scene selesai!)* — *(Yahana + Antigravity, 13 Des 2026)*

---

## 2. CHECKLIST YANG BELUM SELESAI (`[ ]`) — TUGAS BERIKUTNYA!

### A. Persiapan Channel YouTube Baru (`Manhwa Live Cinema` — `cahyaseptiawan.live@gmail.com`)
- [x] Buat channel YouTube baru 100% bersih khusus *Manhwa Live Action*: **`Manhwa Live Cinema`** (`https://www.youtube.com/@ManhwaLiveCinema`, Channel ID `UC2gQ65WPpINlQaCXFIg1UUw`, akun `cahyaseptiawan.live@gmail.com`) — *(Yahana + Antigravity, 13 Des 2026)*
- [x] Atur SEO lengkap YouTube Studio: Deskripsi global + Disclaimer Fan-Made, 20 Channel Keywords (`370/500` karakter English + Korea `일렉시드 실사화`), Audiens `Tidak dibuat untuk anak-anak`, Default Upload Kategori `Film & Animasi`, Bahasa Video & Judul `English (United States)` (siap Auto-Dubbing), Komentar `Aktif` — *(Antigravity, 13 Des 2026)*
- [ ] Verifikasi Nomor HP di YouTube Studio → Setelan → Channel → Kelayakan fitur → **Fitur menengah** *(wajib agar bisa upload Thumbnail Custom 16:9!)*
- [ ] Pasang **Avatar & Banner 2560×1440** sinematik bertema *Manhwa Live Cinema*
- [ ] Warm-up akun 2–3 hari (nonton/like/sub 10–15 channel niche Manhwa/AI Film secara wajar)

### B. Produksi Aset Visual Bergerak — *ELECEED Episode 1 (Part 1)*
> **WAJIB:** Hasil akhir tiap adegan harus **VIDEO BERGERAK ASLI (Image-to-Video MP4)** dari **Google Flow / Veo 3**, **Kling AI**, **Hailuo AI**, atau **Runway** — **BUKAN slideshow gambar diam!**
> Simpan Keyframe di `episodes/eleceed-ep01-part1/frames/scene_01.jpg..scene_28.jpg` dan Video Bergerak di `episodes/eleceed-ep01-part1/clips/scene_01.mp4..scene_28.mp4`.

- [ ] **Generate 28 Keyframe Start-Frame (16:9)** *(lampirkan `characters/ref_*.jpg` sesuai label tiap scene!)*
- [ ] **Generate 28 Klip Video Bergerak (I2V MP4, 5–6 detik/klip)** memakai Motion Prompt di `SCRIPT-AND-PROMPTS.md`
- [ ] **Generate & Finalisasi Thumbnail 16:9** dari `YOUTUBE-SEO.md` (+ tambah teks besar `ELECEED` / `LIVE ACTION • EP 1`)
- [ ] *(Opsional)* Pilih 1 lagu BGM K-Drama sinematik bebas royalti dari YouTube Audio Library untuk `--bgm`

### C. Perakitan Film Final, QC & Upload YouTube
- [ ] Jalankan `assemble_cinema.py` untuk merakit 28 klip bergerak + VO + SFX + BGM menjadi `eleceed-ep01-part1-1080p-24fps.mp4` (`1920×1080`, 24 fps, ~3:12)
- [ ] **QC Visual & Audio Penuh:** pastikan semua 28 klip bergerak halus seperti film asli, wajah Jiwoo & Kayden konsisten, tidak ada teks/watermark AI bocor, suara VO + hujan/petir seimbang
- [ ] Upload Long Video ke channel YouTube baru + tempel Judul, Deskripsi, Chapters, Tags dari `YOUTUBE-SEO.md`
- [ ] Upload file `.srt` sebagai Closed Captions (English) & aktifkan **YouTube Auto-Dubbing**
- [ ] Centang AI Disclosure (`Ya` — konten diubah/sintetis realistis) & Audiens (`Tidak dibuat untuk anak-anak`)
- [ ] Tempel link tayang YouTube di tabel bawah & ubah status episode ke `TERBIT`
- [ ] *(Setelah 24 jam tayang)* Potong 1–2 klip Shorts teaser paling epic (25–35 dtk) lalu tautkan ke Long Video lewat **Related Video**

### D. Episode Selanjutnya (Belum Mulai)
- [ ] **ELECEED Episode 1 (Part 2):** *Jiwoo's Hidden Speed & Awakening* (siapkan setelah Part 1 rampung/tayang)

---

## 3. Pelacak Per-Scene (28 Adegan — `eleceed-ep01-part1`)

> Tandai `[x]` saat file lokal sudah selesai & lolos QC karakter.

| Scene | Babak | Ref Aktor Wajib | Keyframe (`frames/`) | Video Bergerak I2V (`clips/`) | Catatan / Generator Dipakai |
|---:|---|---|---:|---:|---|
| 01 | Act 1: Seoul Midnight Storm | *(tanpa aktor)* | `[x]` | `[x]` | Video selesai: `Video Manual/01.mp4` |
| 02 | Act 1: Enter Kayden (Human) | `ref_kayden_human.jpg` | `[x]` | `[x]` | Video selesai: `Video Manual/02.mp4` |
| 03 | Act 1: Surrounded on Rooftop | `ref_kayden_human.jpg` | `[x]` | `[x]` | Video selesai: `Video Manual/03.mp4` |
| 04 | Act 1: Lightning Climax Clash | `ref_kayden_human.jpg` | `[x]` | `[x]` | Video selesai: `Video Manual/04.mp4` |
| 05 | Act 1: Falling Into Neon Alley | `ref_kayden_human.jpg` | `[x]` | `[x]` | Video selesai: `Video Manual/05.mp4` |
| 06 | Act 1: Pursuers Closing In | *(siluet)* | `[x]` | `[ ]` | Keyframe 16:9 lolos QC (`frames/scene_06.jpg`, gang sama dgn Scene 05) |
| 07 | Act 2: Cornered Behind Boxes | `ref_kayden_human.jpg` | `[x]` | `[ ]` | Keyframe 16:9 lolos QC (`frames/scene_07.jpg`, wajah/rambut hitam half-up terkunci) |
| 08 | Act 2: Lightning Cocoon VFX | `ref_kayden_human.jpg` | `[x]` | `[ ]` | Keyframe 16:9 lolos QC (`frames/scene_08.jpg`, pusaran petir biru-emas) |
| 09 | Act 2: Smoke Clears — Orange Cat | `ref_kayden_cat.jpg` | `[x]` | `[ ]` | Keyframe 16:9 lolos QC (`frames/scene_09.jpg`, kucing oren + asap biru statis) |
| 10 | Act 2: Proud Cat Sees His Paws | `ref_kayden_cat.jpg` | `[x]` | `[ ]` | Keyframe 16:9 lolos QC (`frames/scene_10.jpg`, kucing tatap cakar putihnya) |
| 11 | Act 2: Collapsing in Rain | `ref_kayden_cat.jpg` | `[ ]` | `[ ]` | — |
| 12 | Act 3: Convenience Store Night | `ref_jiwoo.jpg` | `[ ]` | `[ ]` | — |
| 13 | Act 3: Feeding Stray Cats | `ref_jiwoo.jpg` | `[ ]` | `[ ]` | — |
| 14 | Act 3: Hearing Alley Sound | `ref_jiwoo.jpg` | `[ ]` | `[ ]` | — |
| 15 | Act 3: Stepping Into Alley | `ref_jiwoo.jpg` | `[ ]` | `[ ]` | — |
| 16 | Act 3: First Eye Contact (Glare) | `ref_kayden_cat.jpg` | `[ ]` | `[ ]` | — |
| 17 | Act 3: Jiwoo Sees Wounds | `ref_jiwoo.jpg` | `[ ]` | `[ ]` | — |
| 18 | Act 3: Reaching Gentle Hand | `ref_jiwoo.jpg` + `ref_kayden_cat.jpg` | `[ ]` | `[ ]` | — |
| 19 | Act 3: Running Home in Rain | `ref_jiwoo.jpg` + `ref_kayden_cat.jpg` | `[ ]` | `[ ]` | — |
| 20 | Act 4: Drying Cat With Towel | `ref_jiwoo.jpg` + `ref_kayden_cat.jpg` | `[ ]` | `[ ]` | — |
| 21 | Act 4: First-Aid Treatment | `ref_jiwoo.jpg` + `ref_kayden_cat.jpg` | `[ ]` | `[ ]` | — |
| 22 | Act 4: Serving Cat Food | `ref_jiwoo.jpg` + `ref_kayden_cat.jpg` | `[ ]` | `[ ]` | — |
| 23 | Act 4: Kayden Senses Jiwoo | `ref_kayden_cat.jpg` | `[ ]` | `[ ]` | — |
| 24 | Act 4: Jiwoo Grabs Blanket | `ref_jiwoo.jpg` | `[ ]` | `[ ]` | — |
| 25 | Act 5: Lamp Flickers & Sparks | `ref_kayden_cat.jpg` | `[ ]` | `[ ]` | — |
| 26 | Act 5: Kayden Speaks! (Twist) | `ref_kayden_cat.jpg` | `[ ]` | `[ ]` | — |
| 27 | Act 5: Jiwoo Freezes in Shock | `ref_jiwoo.jpg` | `[ ]` | `[ ]` | — |
| 28 | Act 5: Warrior Shadow Finale | `ref_kayden_cat.jpg` + `ref_kayden_human.jpg` | `[ ]` | `[ ]` | — |

---

## 4. Pembagian Tugas Multi-AI (Anti-Bentrok)

- **Antigravity (Showrunner, Scriptwriter, Director & Analyst):**
  - Menentukan seri manhwa, struktur cerita, Character Lock Bible & 3 Master Reference Images (`characters/`), skrip 28 adegan + Motion Prompt I2V, skrip `assemble_cinema.py`, copywriting SEO YouTube, dan analisis performa.
- **AI Pelaksana Produksi / Muse AI / Operator Video (Visual I2V, Assembly & Upload):**
  - **BACA `PROGRESS.md` dulu** lalu kerjakan item yang masih `[ ]`:
    1. Generate keyframe 16:9 (wajib lampirkan `characters/ref_*.jpg`) dan ubah menjadi **klip video bergerak asli (MP4)** via Veo 3 / Google Flow / Kling AI / Hailuo AI.
    2. Jalankan `assemble_cinema.py` untuk menyatukan 28 klip + VO + SFX + BGM menjadi 1 film MP4 1080p 24fps + QC.
    3. Upload ke channel YouTube baru menyalin persis teks dari `YOUTUBE-SEO.md` + upload `.srt`, lalu centang `[x]` di `PROGRESS.md` dan push update teks ke GitHub.
