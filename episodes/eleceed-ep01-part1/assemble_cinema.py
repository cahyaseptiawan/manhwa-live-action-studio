#!/usr/bin/env python3
"""
Manhwa Live-Action AI Cinema — 16:9 Long-Form Assembly Engine (1920x1080 @ 24fps)
Episode: ELECEED Live Action — Episode 1 (Part 1): "The Lightning Cat"

Menggabungkan 28 klip video AI bergerak (clips/scene_01.mp4 .. scene_28.mp4) menjadi
1 film Long-Form YouTube 16:9 (1920x1080, 24fps) lengkap dengan:
  - English Cinematic Movie Narration VO (edge-tts en-US-AndrewMultilingualNeural + deep voice untuk Kayden!)
  - Rain & thunder cinematic atmospheric bed + optional custom BGM (--bgm)
  - Optional preserve native Veo 3 clip audio (--keep-clip-audio)
  - Optional Netflix-style burned subtitles (--burn-subs) + otomatis export file .srt untuk YouTube CC!
  - Optional 2.35:1 cinematic letterbox bars (--letterbox)

Contoh jalankan:
  python assemble_cinema.py \
      --clips-dir clips \
      --output eleceed-ep01-part1-1080p-24fps.mp4 \
      --letterbox --keep-clip-audio
"""

import argparse
import asyncio
import math
import subprocess
import wave
from pathlib import Path

import edge_tts
import numpy as np

W, H = 1920, 1080
FPS = 24
SR = 44100

NARRATOR_VOICE = "en-US-AndrewMultilingualNeural"
KAYDEN_VOICE = "en-US-ChristopherNeural"

SCENES = [
    {"id": 1,  "voice": "narrator", "rate": "-4%", "pitch": "-2Hz", "pause": 0.65, "sfx": "thunder", "text": "In the shadows of modern Seoul, a secret war rages... invisible to ordinary eyes."},
    {"id": 2,  "voice": "narrator", "rate": "-4%", "pitch": "-2Hz", "pause": 0.65, "sfx": "spark",   "text": "And at the very top of that hidden world stands one feared name: Kayden."},
    {"id": 3,  "voice": "narrator", "rate": "-2%", "pitch": "-2Hz", "pause": 0.60, "sfx": "none",    "text": "Wounded and outnumbered, even the strongest Awakener can be hunted."},
    {"id": 4,  "voice": "narrator", "rate": "+0%", "pitch": "-1Hz", "pause": 0.70, "sfx": "boom",    "text": "One wrong move meant death... so he unleashed everything he had left."},
    {"id": 5,  "voice": "narrator", "rate": "-3%", "pitch": "-2Hz", "pause": 0.65, "sfx": "none",    "text": "The blast bought him seconds... barely enough to vanish into the city below."},
    {"id": 6,  "voice": "narrator", "rate": "-3%", "pitch": "-2Hz", "pause": 0.60, "sfx": "none",    "text": "His enemies were still sweeping every block, hunting his exact energy signature."},
    {"id": 7,  "voice": "narrator", "rate": "-3%", "pitch": "-2Hz", "pause": 0.65, "sfx": "spark",   "text": "Bleeding out and cornered, Kayden had only one desperate trick left—a technique he had never tested."},
    {"id": 8,  "voice": "narrator", "rate": "-1%", "pitch": "-1Hz", "pause": 0.75, "sfx": "boom",    "text": "In a flash of compressed lightning, he forced his entire body to reshape..."},
    {"id": 9,  "voice": "narrator", "rate": "-4%", "pitch": "-2Hz", "pause": 0.70, "sfx": "none",    "text": "...leaving behind the absolute last disguise anyone on earth would ever suspect."},
    {"id": 10, "voice": "narrator", "rate": "-2%", "pitch": "+0Hz", "pause": 0.65, "sfx": "none",    "text": "The world's most terrifying Awakener... was now stuck inside a very plump, very annoyed stray cat."},
    {"id": 11, "voice": "narrator", "rate": "-5%", "pitch": "-2Hz", "pause": 0.85, "sfx": "none",    "text": "Drained of every ounce of power, his vision faded into the cold midnight rain."},
    {"id": 12, "voice": "narrator", "rate": "-3%", "pitch": "+1Hz", "pause": 0.60, "sfx": "none",    "text": "Just two blocks away, an ordinary high school boy was finishing his nightly routine."},
    {"id": 13, "voice": "narrator", "rate": "-3%", "pitch": "+1Hz", "pause": 0.60, "sfx": "none",    "text": "Seo Jiwoo wasn't rich, famous, or powerful—he was just the kindest kid on the street, especially to stray cats."},
    {"id": 14, "voice": "narrator", "rate": "-3%", "pitch": "+0Hz", "pause": 0.65, "sfx": "none",    "text": "He was about to head home... until a faint, ragged sound echoed from the darkest alley nearby."},
    {"id": 15, "voice": "narrator", "rate": "-3%", "pitch": "+0Hz", "pause": 0.60, "sfx": "none",    "text": "Most people would have walked right past. Jiwoo didn't even hesitate."},
    {"id": 16, "voice": "narrator", "rate": "-4%", "pitch": "-2Hz", "pause": 0.70, "sfx": "boom",    "text": "Out of the shadows glared a pair of golden eyes far too fierce for any ordinary cat."},
    {"id": 17, "voice": "narrator", "rate": "-4%", "pitch": "+1Hz", "pause": 0.60, "sfx": "none",    "text": "Kayden expected the human to run in fear. Instead, Jiwoo's eyes filled with pure worry."},
    {"id": 18, "voice": "narrator", "rate": "-4%", "pitch": "+1Hz", "pause": 0.65, "sfx": "none",    "text": "He whispered softly, 'You're hurt... don't worry, I've got you,' and reached out without flinching."},
    {"id": 19, "voice": "narrator", "rate": "-2%", "pitch": "+1Hz", "pause": 0.65, "sfx": "none",    "text": "Wrapping the grumpy stranger in his own school jacket, Jiwoo ran straight home through the rain."},
    {"id": 20, "voice": "narrator", "rate": "-2%", "pitch": "+1Hz", "pause": 0.60, "sfx": "none",    "text": "Inside his tiny apartment, Jiwoo treated the mighty Kayden like a fragile newborn kitten."},
    {"id": 21, "voice": "narrator", "rate": "-4%", "pitch": "+1Hz", "pause": 0.60, "sfx": "none",    "text": "He carefully cleaned every scratch, never once realizing who was sitting right in front of him."},
    {"id": 22, "voice": "narrator", "rate": "-3%", "pitch": "+1Hz", "pause": 0.65, "sfx": "none",    "text": "Then came dinner—placed down with a smile so genuine, even Kayden didn't know how to react."},
    {"id": 23, "voice": "narrator", "rate": "-4%", "pitch": "-1Hz", "pause": 0.65, "sfx": "spark",   "text": "Still... pride doesn't fill an empty stomach. And as Kayden ate, he sensed something impossible about this boy."},
    {"id": 24, "voice": "narrator", "rate": "-3%", "pitch": "+1Hz", "pause": 0.75, "sfx": "none",    "text": "Jiwoo laughed nervously, saying, 'You're safe here tonight, buddy. I'll grab you a warm blanket.'"},
    {"id": 25, "voice": "narrator", "rate": "-4%", "pitch": "-2Hz", "pause": 0.70, "sfx": "spark",   "text": "Suddenly... the warm apartment lights flickered violently."},
    {"id": 26, "voice": "kayden",   "rate": "-6%", "pitch": "-5Hz", "pause": 0.80, "sfx": "boom",    "text": "Hey, kid. Do you have any idea who you just picked up?"},
    {"id": 27, "voice": "narrator", "rate": "-2%", "pitch": "-2Hz", "pause": 0.70, "sfx": "boom",    "text": "Jiwoo froze dead in his tracks... dropping the blanket onto the floor."},
    {"id": 28, "voice": "narrator", "rate": "-3%", "pitch": "-1Hz", "pause": 1.10, "sfx": "thunder", "text": "That rainy night changed Seo Jiwoo's life forever. Subscribe right now—because in Part 2, Jiwoo discovers his own hidden power."},
]


def decode_pcm_float(audio_path: Path) -> np.ndarray:
    raw = subprocess.check_output(
        [
            "ffmpeg", "-v", "error", "-i", str(audio_path),
            "-f", "s16le", "-acodec", "pcm_s16le", "-ac", "1", "-ar", str(SR), "-",
        ]
    )
    return np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0


def probe_duration(media_path: Path) -> float:
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(media_path),
        ],
        text=True,
    ).strip()
    return float(out)


def fmt_srt_time(sec: float) -> str:
    ms = int(round(max(0.0, sec) * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


async def synth_scene_vo(scene: dict, out_mp3: Path):
    primary = KAYDEN_VOICE if scene["voice"] == "kayden" else NARRATOR_VOICE
    voices_to_try = [primary, "en-US-ChristopherNeural", "en-US-GuyNeural"]
    last_err = None
    for attempt in range(4):
        vname = voices_to_try[min(attempt, len(voices_to_try) - 1)]
        try:
            comm = edge_tts.Communicate(
                scene["text"], voice=vname, rate=scene["rate"], pitch=scene["pitch"]
            )
            await comm.save(str(out_mp3))
            if out_mp3.exists() and out_mp3.stat().st_size > 1000:
                return
        except Exception as exc:
            last_err = exc
            await asyncio.sleep(1.2 * (attempt + 1))
    raise RuntimeError(f"Gagal synth scene {scene['id']}: {last_err}")


async def build_all_vo(work_dir: Path):
    vo_dir = work_dir / "vo_parts"
    vo_dir.mkdir(parents=True, exist_ok=True)
    sem = asyncio.Semaphore(2)

    async def _gen_if_missing(sc):
        mp3 = vo_dir / f"scene_{sc['id']:02d}.mp3"
        if not mp3.exists() or mp3.stat().st_size < 1000:
            async with sem:
                await synth_scene_vo(sc, mp3)
                await asyncio.sleep(0.25)

    await asyncio.gather(*(_gen_if_missing(sc) for sc in SCENES))

    all_pcm = []
    timings = []
    cur_t = 0.35
    all_pcm.append(np.zeros(int(cur_t * SR), dtype=np.float32))

    for sc in SCENES:
        mp3 = vo_dir / f"scene_{sc['id']:02d}.mp3"
        pcm = decode_pcm_float(mp3)
        vo_dur = len(pcm) / SR
        pause_s = float(sc["pause"])
        # Ensure each scene is at least 4.8s so moving cinema clips breathe cleanly
        extra_pad = max(0.0, 4.8 - (vo_dur + pause_s))
        sc_start = cur_t
        all_pcm.append(pcm)
        all_pcm.append(np.zeros(int((pause_s + extra_pad) * SR), dtype=np.float32))
        cur_t += vo_dur + pause_s + extra_pad
        timings.append({
            "id": sc["id"],
            "start": sc_start,
            "vo_end": sc_start + vo_dur,
            "end": cur_t,
            "dur": cur_t - sc_start,
            "sfx": sc["sfx"],
            "text": sc["text"],
        })

    full_vo = np.concatenate(all_pcm)
    vo_wav = work_dir / "cinema_vo.wav"
    pcm16 = (np.clip(full_vo, -0.98, 0.98) * 32767.0).astype(np.int16)
    with wave.open(str(vo_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm16.tobytes())
    return vo_wav, timings, len(full_vo) / SR


def synth_thunder(dur: float = 1.6, amp: float = 0.28) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    rng = np.random.default_rng(77)
    noise = rng.normal(0, 1, n).astype(np.float32)
    low = np.convolve(noise, np.ones(64, dtype=np.float32) / 64.0, mode="same")
    sub = np.sin(2 * np.pi * (55.0 * np.exp(-t * 1.1) + 32.0) * t) * 0.65
    env = np.exp(-t * 1.9) * (1.0 - np.exp(-t * 30.0))
    return ((low * 1.6 + sub) * env * amp).astype(np.float32)


def synth_boom(dur: float = 0.95, amp: float = 0.34) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    freq = 95.0 * np.exp(-t * 3.4) + 34.0
    env = np.exp(-t * 3.1) * (1.0 - np.exp(-t * 140.0))
    return (np.sin(2 * np.pi * np.cumsum(freq) / SR) * env * amp).astype(np.float32)


def synth_spark(dur: float = 0.38, amp: float = 0.20) -> np.ndarray:
    n = int(SR * dur)
    t = np.linspace(0, dur, n, endpoint=False)
    rng = np.random.default_rng(91)
    crackle = rng.normal(0, 1, n).astype(np.float32)
    zaps = np.sin(2 * np.pi * (1400.0 + 900.0 * np.sin(2 * np.pi * 45.0 * t)) * t)
    env = np.exp(-t * 8.0) * (1.0 - np.exp(-t * 240.0))
    return ((crackle * 0.45 + zaps * 0.55) * env * amp).astype(np.float32)


def build_atmosphere_sfx(total_dur: float, timings: list, out_wav: Path):
    total_samples = int(math.ceil((total_dur + 0.5) * SR))
    rng = np.random.default_rng(2026)
    # Soft filtered rain bed for Acts 1-3 (first ~65% of film), fading gently inside apartment
    white = rng.normal(0, 1, total_samples).astype(np.float32)
    rain = np.convolve(white, np.ones(18, dtype=np.float32) / 18.0, mode="same") * 0.032
    t_arr = np.linspace(0, total_samples / SR, total_samples, endpoint=False, dtype=np.float32)
    # Deep subtle cinematic pad drone (A minor: A1 + E2 + C3)
    drone = (
        0.022 * np.sin(2 * np.pi * 55.0 * t_arr)
        + 0.014 * np.sin(2 * np.pi * 82.41 * t_arr)
        + 0.010 * np.sin(2 * np.pi * 130.81 * t_arr) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.09 * t_arr))
    ).astype(np.float32)
    mix = rain + drone

    sfx_bank = {"thunder": synth_thunder(), "boom": synth_boom(), "spark": synth_spark()}
    for item in timings:
        s_arr = sfx_bank.get(item["sfx"])
        if s_arr is not None:
            pos = int(max(0.0, item["start"] - 0.08) * SR)
            end_p = min(total_samples, pos + len(s_arr))
            if pos < total_samples:
                mix[pos:end_p] += s_arr[:end_p - pos]

    fade_n = int(min(1.5, total_dur * 0.1) * SR)
    end_idx = min(total_samples, int(total_dur * SR))
    if fade_n > 0 and end_idx > fade_n:
        mix[end_idx - fade_n:end_idx] *= np.linspace(1.0, 0.0, fade_n, dtype=np.float32)
    mix[end_idx:] = 0.0

    pcm16 = (np.clip(mix, -0.95, 0.95) * 32767.0).astype(np.int16)
    with wave.open(str(out_wav), "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(SR)
        wf.writeframes(pcm16.tobytes())


def write_srt(timings: list, srt_path: Path):
    lines = []
    for idx, item in enumerate(timings, start=1):
        lines.append(str(idx))
        lines.append(f"{fmt_srt_time(item['start'])} --> {fmt_srt_time(item['vo_end'] + 0.15)}")
        lines.append(item["text"])
        lines.append("")
    srt_path.write_text("\n".join(lines), encoding="utf-8")


def normalize_clip(src_mp4: Path, target_dur: float, dst_mp4: Path, letterbox: bool, keep_audio: bool):
    src_dur = max(0.5, probe_duration(src_mp4))
    # Slightly slow down (up to 0.72x) or gently trim/loop to match scene narration cleanly
    vf_parts = [
        f"scale={W}:{H}:force_original_aspect_ratio=increase",
        f"crop={W}:{H}",
        "eq=contrast=1.06:saturation=1.05:brightness=-0.01",
    ]
    if letterbox:
        # 2.35:1 cinema letterbox bars (top & bottom 131px)
        vf_parts.append("drawbox=x=0:y=0:w=iw:h=131:color=black@1:t=fill")
        vf_parts.append("drawbox=x=0:y=ih-131:w=iw:h=131:color=black@1:t=fill")

    speed_ratio = target_dur / src_dur
    if 1.02 < speed_ratio <= 1.38:
        vf_parts.insert(0, f"setpts={speed_ratio:.4f}*PTS")
    vf = ",".join(vf_parts)

    cmd = ["ffmpeg", "-y", "-v", "error"]
    if speed_ratio > 1.38:
        cmd += ["-stream_loop", "-1"]
    cmd += ["-i", str(src_mp4), "-t", f"{target_dur:.3f}", "-vf", vf, "-r", str(FPS)]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p"]
    if keep_audio:
        cmd += ["-c:a", "aac", "-ar", str(SR), "-ac", "2", "-b:a", "128k"]
    else:
        cmd += ["-an"]
    cmd.append(str(dst_mp4))
    subprocess.run(cmd, check=True)


def main():
    parser = argparse.ArgumentParser(description="Assemble 28 moving AI clips into a 16:9 24fps YouTube Long-Form Movie")
    parser.add_argument("--clips-dir", type=Path, required=True, help="Folder berisi scene_01.mp4 .. scene_28.mp4")
    parser.add_argument("--output", type=Path, required=True, help="Output MP4 1920x1080 24fps")
    parser.add_argument("--bgm", type=Path, default=None, help="Opsional: file BGM K-Drama/cinematic bebas royalti (.mp3/.wav)")
    parser.add_argument("--letterbox", action="store_true", help="Tambahkan bar film 2.35:1 sinematik")
    parser.add_argument("--keep-clip-audio", action="store_true", help="Pertahankan suara asli klip (mis. dari Veo 3) pada volume lembut")
    parser.add_argument("--vo-only", action="store_true", help="Hanya generate audio VO + .srt untuk preview pacing sebelum semua klip siap")
    args = parser.parse_args()

    work_dir = args.output.parent / "_work_cinema"
    work_dir.mkdir(parents=True, exist_ok=True)
    args.output.parent.mkdir(parents=True, exist_ok=True)

    print("[1/4] Membuat English Cinematic VO (28 adegan + jeda film) & file .srt...", flush=True)
    vo_wav, timings, total_dur = asyncio.run(build_all_vo(work_dir))
    srt_path = args.output.with_suffix(".srt")
    write_srt(timings, srt_path)
    print(f"      VO selesai: {total_dur:.2f} detik ({total_dur / 60:.2f} menit) | SRT: {srt_path}", flush=True)

    print("[2/4] Membuat atmosfer hujan/petir + SFX film...", flush=True)
    atmo_wav = work_dir / "cinema_atmo_sfx.wav"
    build_atmosphere_sfx(total_dur, timings, atmo_wav)

    if args.vo_only:
        preview_mp3 = args.output.with_suffix(".preview.mp3")
        subprocess.run(
            [
                "ffmpeg", "-y", "-v", "error", "-i", str(vo_wav), "-i", str(atmo_wav),
                "-filter_complex", "[0:a]volume=1.18[v];[1:a]volume=0.85[a];[v][a]amix=inputs=2:duration=first,alimiter=limit=0.95[out]",
                "-map", "[out]", "-c:a", "libmp3lame", "-b:a", "192k", str(preview_mp3),
            ],
            check=True,
        )
        print(f"[VO-ONLY DONE] Preview audio: {preview_mp3}", flush=True)
        return

    print("[3/4] Menormalkan 28 klip video bergerak ke 1920x1080 @ 24fps...", flush=True)
    norm_dir = work_dir / "norm_clips"
    norm_dir.mkdir(parents=True, exist_ok=True)
    concat_lines = []
    for item in timings:
        sid = item["id"]
        cands = sorted(args.clips_dir.glob(f"*scene_{sid:02d}*.mp4")) + sorted(args.clips_dir.glob(f"*scene_{sid:02d}*.mov"))
        if not cands:
            raise FileNotFoundError(f"Klip bergerak scene_{sid:02d}.mp4 belum ditemukan di {args.clips_dir}")
        dst = norm_dir / f"norm_{sid:02d}.mp4"
        normalize_clip(cands[-1], item["dur"], dst, args.letterbox, args.keep_clip_audio)
        concat_lines.append(f"file '{dst.resolve().as_posix()}'")

    concat_txt = work_dir / "concat_list.txt"
    concat_txt.write_text("\n".join(concat_lines), encoding="utf-8")
    merged_video = work_dir / "merged_video.mp4"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(concat_txt), "-c", "copy", str(merged_video)],
        check=True,
    )

    print("[4/4] Mixing final audio sinematik + export MP4 1080p 24fps...", flush=True)
    inputs = ["-i", str(merged_video), "-i", str(vo_wav), "-i", str(atmo_wav)]
    filter_parts = ["[1:a]volume=1.18[vo]", "[2:a]volume=0.80[atmo]"]
    mix_inputs = ["[vo]", "[atmo]"]
    next_idx = 3

    if args.keep_clip_audio:
        filter_parts.append("[0:a]volume=0.35[clipa]")
        mix_inputs.append("[clipa]")
    if args.bgm and args.bgm.exists():
        inputs += ["-stream_loop", "-1", "-i", str(args.bgm)]
        filter_parts.append(f"[{next_idx}:a]volume=0.22[bgm]")
        mix_inputs.append("[bgm]")

    filter_parts.append(
        f"{''.join(mix_inputs)}amix=inputs={len(mix_inputs)}:duration=first,alimiter=limit=0.95[aout]"
    )

    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error",
            *inputs,
            "-filter_complex", ";".join(filter_parts),
            "-map", "0:v:0", "-map", "[aout]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS),
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
            str(args.output),
        ],
        check=True,
    )
    print(f"[DONE] Film siap upload: {args.output} ({args.output.stat().st_size / (1024 * 1024):.2f} MB, {total_dur:.2f} dtk)")
    print(f"       Upload juga subtitle CC ke YouTube Studio: {srt_path}")


if __name__ == "__main__":
    main()
