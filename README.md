# Manhwa Live-Action AI Cinema Studio

> **BACA DULU UNTUK SEMUA AI:** Cek **[`PROGRESS.md`](PROGRESS.md)** untuk melihat checklist lengkap **mana yang SUDAH selesai (`[x]`)** dan **mana yang BELUM (`[ ]`)** agar tidak mengulang pekerjaan!

Studio **terpisah 100%** (tidak dicampur dengan `arcadia-shorts-studio`) khusus untuk memproduksi video **YouTube Long-Form 16:9 (24 fps)** adaptasi **Manhwa → Live Action AI Cinema** (Bahasa Inggris + YouTube Auto-Dubbing) dengan **video benar-benar bergerak seperti film K-Drama Netflix asli (Image-to-Video)** — bukan slideshow gambar diam.

---

## Struktur Repositori

```text
manhwa-live-action-studio/
├── PROGRESS.md                             # WAJIB BACA: Checklist [x] sudah / [ ] belum & tracker episode
├── CINEMATOGRAPHY-RULES.md                 # WAJIB BACA: 8 sudut kamera anti-depan + panduan Dialog & Lip-Sync!
├── CHARACTER-LOCK-GUIDE.md                 # WAJIB BACA AI GRATIS: 5 aturan kunci wajah/rambut agar tidak berubah!
├── CHANNEL-BLUEPRINT.md                    # Strategi channel Manhwa Live Cinema (@ManhwaLiveCinema) & copyright
├── YOUTUBE-CHANNEL-SEO-RESEARCH.md         # Riset SEO live 2026-2027 (English + Korea native)
├── Video Manual/                           # Klip video bergerak MP4 terpisah (arsip batch awal 01–05.mp4)
├── characters/
│   ├── ELECEED-EP01-CAST.md                # Character Lock Bible (Jiwoo pirang lembut, Kayden hitam half-up, Kucing oren)
│   ├── ref_jiwoo.jpg                       # Master Ref Aktor Seo Jiwoo (WAJIB dilampirkan saat generate!)
│   ├── ref_kayden_human.jpg                # Master Ref Aktor Kayden Manusia (WAJIB dilampirkan!)
│   └── ref_kayden_cat.jpg                  # Master Ref Kayden Kucing Oren Realistis (WAJIB dilampirkan!)
└── episodes/
    ├── eleceed-ep01-full/                  # VERSI UTAMA (8 Menit | 80 Scene | Full Dialog & Lip-Sync | 8 Sudut Kamera!)
    │   ├── SCREENPLAY-8MIN-80SCENES.md     # Naskah film lengkap 8 babak (80 scene rapat tanpa skip + Lip-Sync!)
    │   └── generate_dialogue_audio.py      # Generator MP3 suara terpisah per tokoh (Kayden/Jiwoo/Pursuer) utk Lip-Sync
    └── eleceed-ep01-part1/                 # Versi pilot awal 28 scene (arsip + aset frames/scene_01..10.jpg yg bisa direuse)
```

---

## Cara Pakai Cepat (Lanjutkan Item `[ ]` di `PROGRESS.md`)

1. **Generate 28 Keyframe 16:9** (`frames/scene_01.jpg..scene_28.jpg`) & **28 Klip Video Bergerak MP4** (`clips/scene_01.mp4..scene_28.mp4`) memakai prompt di [`SCRIPT-AND-PROMPTS.md`](episodes/eleceed-ep01-part1/SCRIPT-AND-PROMPTS.md) sambil melampirkan 3 foto `characters/ref_*.jpg`.
2. **Rakit jadi 1 Film Long-Form 1080p 24fps (1 perintah):**
   ```bash
   python episodes/eleceed-ep01-part1/assemble_cinema.py \
     --clips-dir episodes/eleceed-ep01-part1/clips \
     --output episodes/eleceed-ep01-part1/eleceed-ep01-part1-1080p-24fps.mp4 \
     --letterbox --keep-clip-audio
   ```
3. **Update checklist `[x]` di [`PROGRESS.md`](PROGRESS.md)** lalu commit & push (file teks saja — file `.mp4`/`.mp3`/`.wav` otomatis diabaikan `.gitignore`).
