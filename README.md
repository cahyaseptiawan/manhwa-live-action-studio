# Manhwa Live-Action AI Cinema Studio

> **BACA DULU UNTUK SEMUA AI:** Cek **[`PROGRESS.md`](PROGRESS.md)** untuk melihat checklist lengkap **mana yang SUDAH selesai (`[x]`)** dan **mana yang BELUM (`[ ]`)** agar tidak mengulang pekerjaan!

Studio **terpisah 100%** (tidak dicampur dengan `arcadia-shorts-studio`) khusus untuk memproduksi video **YouTube Long-Form 16:9 (24 fps)** adaptasi **Manhwa → Live Action AI Cinema** (Bahasa Inggris + YouTube Auto-Dubbing) dengan **video benar-benar bergerak seperti film K-Drama Netflix asli (Image-to-Video)** — bukan slideshow gambar diam.

---

## Struktur Repositori

```text
manhwa-live-action-studio/
├── PROGRESS.md                             # WAJIB BACA: Checklist [x] sudah / [ ] belum & tracker 28 scene
├── CHARACTER-LOCK-GUIDE.md                 # WAJIB BACA AI GRATIS: 5 aturan kunci wajah/rambut agar tidak berubah!
├── CHANNEL-BLUEPRINT.md                    # Strategi channel baru bersih, warm-up anti-sandbox & aturan copyright
├── Video Manual/                           # Klip video bergerak MP4 terpisah (01.mp4 - 05.mp4 sudah jadi!)
├── characters/
│   ├── ELECEED-EP01-CAST.md                # Character Lock Bible (Locked Cast Block + ARRI Alexa cinema lock)
│   ├── ref_jiwoo.jpg                       # Master Ref Aktor Seo Jiwoo (WAJIB dilampirkan saat generate!)
│   ├── ref_kayden_human.jpg                # Master Ref Aktor Kayden Manusia (WAJIB dilampirkan!)
│   └── ref_kayden_cat.jpg                  # Master Ref Kayden Kucing Oren Realistis (WAJIB dilampirkan!)
└── episodes/
    └── eleceed-ep01-part1/
        ├── SCRIPT-AND-PROMPTS.md           # Skrip 5 babak + 28 Keyframe Prompt 16:9 + 28 I2V Motion Prompt
        ├── YOUTUBE-SEO.md                  # Judul high-CTR, Deskripsi, Chapters, Tags & 3 Prompt Thumbnail
        ├── assemble_cinema.py              # Skrip rakit 28 klip MP4 bergerak -> Film 1080p 24fps + VO + SFX + SRT
        └── eleceed-ep01-part1-1080p-24fps.srt  # Subtitle English siap upload YouTube CC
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
