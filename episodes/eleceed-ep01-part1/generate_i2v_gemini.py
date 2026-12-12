#!/usr/bin/env python3
"""
Manhwa Live-Action AI Cinema — Gemini Video Generator (Image-to-Video)
Model: gemini-omni-1.2-flash (Official google-genai Interactions API)

Fitur utama:
  - Mengubah keyframe 16:9 (frames/scene_XX.jpg) menjadi VIDEO BERGERAK ASLI (clips/scene_XX.mp4)
    menggunakan first-frame-to-video + referensi karakter (ref_kayden_human.jpg / ref_jiwoo.jpg / ref_kayden_cat.jpg)
  - Auto-Resume: otomatis melewati scene yang file MP4-nya sudah ada (tidak buang kuota!)
  - Multi-API-Key friendly:
      * Bisa pakai env var GEMINI_API_KEY
      * Bisa pakai argumen --api-key "AIza..."
      * Bisa taruh banyak key di file lokal .env (gitignored): GEMINI_API_KEYS="key1,key2,key3"
        -> jika kuota 1 key habis (429 / RESOURCE_EXHAUSTED), otomatis ganti ke key berikutnya!
      * Jika semua key habis, berhenti bersih dan sebutkan scene terakhir yang belum selesai.

Contoh jalankan:
  $env:GEMINI_API_KEY = "AIza..."
  python episodes/eleceed-ep01-part1/generate_i2v_gemini.py --scenes 1-5 --resolution 720p --duration 6
"""

import argparse
import os
import re
import sys
import time
from pathlib import Path

from google import genai
from google.genai import errors, types

DEFAULT_MODEL = "gemini-omni-1.2-flash"

SCENE_SPECS = {
    1: {
        "ref": None,
        "motion": (
            "In a single unbroken shot with no scene cuts, use this image as the starting frame. "
            "Camera angle: high wide aerial establishing shot smoothly descending and pushing forward toward the rain-soaked Seoul skyscraper rooftop directly below the lightning strike. "
            "Heavy midnight rain falls diagonally through neon-lit mist as a brilliant electric-blue lightning bolt flashes across dark storm clouds and illuminates the wet rooftop ahead—setting up an exact continuity cut down onto that rooftop. "
            "Natural 24fps Netflix cinema motion. Sound design: deep atmospheric thunder rumble and heavy pouring rain. No dialogue."
        ),
    },
    2: {
        "ref": "ref_kayden_human.jpg",
        "motion": (
            "In a single unbroken shot with no scene cuts, use the first image as the starting frame and keep the character face, long wet black half-up hair, and black wool trench coat consistent with the second reference image. "
            "Camera angle: eye-level medium-wide shot smoothly transitioning into a slow dramatic dolly-in toward Kayden on the flooded Seoul rooftop from Scene 1. "
            "Heavy rain splashes off his coat shoulders and puddles while wind whips loose strands of his black hair; his glowing electric-blue eyes narrow and subtly glance off-screen to the right (eyeline match for approaching enemies) as sharp blue-and-gold lightning sparks crackle along his collar and black-gloved fingertips. "
            "Hyper-realistic 24fps K-Drama cinema motion. Sound design: pouring rain, sharp electric crackle, distant thunder. No dialogue."
        ),
    },
    3: {
        "ref": "ref_kayden_human.jpg",
        "motion": (
            "In a single unbroken shot with no scene cuts, use the first image as the starting frame and keep the black-haired Korean man on frame-left consistent with the second reference image. "
            "Camera angle: wide cinematic standoff two-shot with a slow tense lateral tracking arc circling slightly right across the flooded rooftop, matching Kayden's eyeline from the previous shot toward the three shadowy dark-coated pursuers on frame-right. "
            "Heavy rain hammers the puddles as the three silhouetted enemies step forward slightly wreathed in dark crimson-violet mist, while Kayden lowers his center of gravity and charges bright electric-blue arcs violently around his raised left gloved hand—building directly into an attack. "
            "Hyper-realistic 24fps movie motion. Sound design: pouring rain on concrete, intensifying high-voltage electric hum and sparks. No dialogue."
        ),
    },
    4: {
        "ref": "ref_kayden_human.jpg",
        "motion": (
            "In a single unbroken shot with no scene cuts, use the first image as the starting frame and keep the black-haired Korean man consistent with the second reference image. "
            "Camera angle: dynamic low-angle Dutch-tilt hero action shot pushing in rapidly with subtle handheld energy as a direct action-cut continuation from the standoff charge-up. "
            "Kayden drives his outstretched hand forward unleashing a roaring blinding bolt of realistic blue-and-white lightning across the flooded midnight rooftop; raindrops flash into glowing steam and shattered wet concrete chunks fly past the lens in dramatic brief slow-motion, culminating in a bright cyan electrical flare. "
            "Hyper-realistic blockbuster VFX motion. Sound design: massive explosive thunderclap and roaring electrical shockwave. No dialogue."
        ),
    },
    5: {
        "ref": "ref_kayden_human.jpg",
        "motion": (
            "In a single unbroken shot with no scene cuts, use the first image as the starting frame and keep the black-haired Korean man consistent with the second reference image. "
            "Camera angle: intimate handheld front-tracking camera moving backward steadily at chest level through a narrow neon-lit rain-drenched Seoul alleyway, matching the aftermath of the rooftop blast. "
            "Wounded and breathing heavily, Kayden staggers forward clutching his injured ribs in his soaked long black trench coat while steam drifts upward from wet street grates and faint dying blue electric sparks flicker and fade along his coat collar. "
            "Hyper-realistic 24fps Korean thriller motion. Sound design: rain pattering on alley asphalt, heavy wet footsteps in puddles, faint fizzling static. No dialogue."
        ),
    },
}


def load_api_keys(cli_key: str | None, repo_root: Path) -> list[str]:
    keys: list[str] = []
    if cli_key:
        for k in cli_key.split(","):
            if k.strip():
                keys.append(k.strip())

    for env_name in ("GEMINI_API_KEYS", "GEMINI_API_KEY"):
        val = os.environ.get(env_name, "").strip()
        if val:
            for k in val.split(","):
                if k.strip() and k.strip() not in keys:
                    keys.append(k.strip())

    env_file = repo_root / ".env"
    if env_file.exists():
        for raw_line in env_file.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k_name, k_val = line.split("=", 1)
            k_name = k_name.strip()
            k_val = k_val.strip().strip('"').strip("'")
            if k_name in ("GEMINI_API_KEY", "GEMINI_API_KEYS") and k_val:
                for item in k_val.split(","):
                    if item.strip() and item.strip() not in keys:
                        keys.append(item.strip())
    return keys


def parse_scene_range(spec: str) -> list[int]:
    result: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            result.extend(range(int(a), int(b) + 1))
        else:
            result.append(int(part))
    return sorted(set(result))


def is_quota_error(exc: Exception) -> bool:
    msg = str(exc).lower()
    if isinstance(exc, errors.APIError) and getattr(exc, "code", None) in (429, 403):
        if "quota" in msg or "resource_exhausted" in msg or "rate" in msg or "limit" in msg:
            return True
    return any(tok in msg for tok in ("429", "resource_exhausted", "quota", "rate limit", "billing"))


def sanitize_err(exc: Exception, active_key: str) -> str:
    txt = str(exc)
    if active_key and len(active_key) >= 8:
        txt = txt.replace(active_key, "[REDACTED_KEY]")
    txt = re.sub(r"AIza[0-9A-Za-z_\-]{25,}", "[REDACTED_KEY]", txt)
    txt = re.sub(r"AQ\.[0-9A-Za-z_\-]{20,}", "[REDACTED_KEY]", txt)
    return txt[:450]


def upload_and_wait(client: genai.Client, path: Path) -> tuple[str, str]:
    uploaded = client.files.upload(file=str(path))
    name = uploaded.name
    for _ in range(60):
        meta = client.files.get(name=name)
        state = str(getattr(meta, "state", "")).upper()
        if "ACTIVE" in state or state == "":
            uri = getattr(meta, "uri", None) or getattr(uploaded, "uri", None)
            mime = getattr(meta, "mime_type", None) or "image/jpeg"
            return uri, mime
        if "FAILED" in state:
            raise RuntimeError(f"File upload failed for {path.name}")
        time.sleep(2)
    raise TimeoutError(f"Timed out waiting for uploaded file {path.name} to become ACTIVE")


def generate_one_scene(
    client: genai.Client,
    scene_id: int,
    frame_path: Path,
    ref_path: Path | None,
    motion_prompt: str,
    out_mp4: Path,
    resolution: str,
    duration: int,
    model: str,
):
    print(f"\n[Scene {scene_id:02d}] Uploading start frame '{frame_path.name}'...", flush=True)
    input_parts = []
    f_uri, f_mime = upload_and_wait(client, frame_path)
    input_parts.append({"type": "image", "uri": f_uri, "mime_type": f_mime})

    if ref_path and ref_path.exists():
        print(f"[Scene {scene_id:02d}] Uploading character ref '{ref_path.name}'...", flush=True)
        r_uri, r_mime = upload_and_wait(client, ref_path)
        input_parts.append({"type": "image", "uri": r_uri, "mime_type": r_mime})

    input_parts.append({"type": "text", "text": motion_prompt})

    print(
        f"[Scene {scene_id:02d}] Generating {duration}s {resolution} 16:9 moving video via '{model}'...",
        flush=True,
    )
    interaction = client.interactions.create(
        model=model,
        input=input_parts,
        response_format={
            "type": "video",
            "delivery": "uri",
            "aspect_ratio": "16:9",
            "resolution": resolution,
            "duration": f"{duration}s",
        },
    )

    out_vid = getattr(interaction, "output_video", None)
    if not out_vid or not getattr(out_vid, "uri", None):
        raise RuntimeError(f"Scene {scene_id:02d}: model returned no video URI.")

    print(f"[Scene {scene_id:02d}] Downloading MP4 to '{out_mp4.name}'...", flush=True)
    video_bytes = client.files.download(file=out_vid.uri)
    out_mp4.parent.mkdir(parents=True, exist_ok=True)
    out_mp4.write_bytes(video_bytes)
    size_mb = out_mp4.stat().st_size / (1024 * 1024)
    print(f"[Scene {scene_id:02d}] DONE -> {out_mp4} ({size_mb:.2f} MB)", flush=True)


def main():
    parser = argparse.ArgumentParser(description="Generate moving 16:9 AI video clips via Gemini Omni 1.2 Flash")
    parser.add_argument("--scenes", default="1-5", help="Rentang scene, mis. '1-5' atau '3,4,5'")
    parser.add_argument("--resolution", default="720p", choices=["360p", "720p", "1080p", "4k"])
    parser.add_argument("--duration", type=int, default=6, help="Durasi per klip (3-15 detik, default 6)")
    parser.add_argument("--model", default=DEFAULT_MODEL)
    parser.add_argument("--api-key", default=None, help="Opsional: API key Gemini (atau pisahkan koma untuk beberapa key)")
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--overwrite", action="store_true", help="Timpa klip MP4 yang sudah ada")
    args = parser.parse_args()

    ep_dir = Path(__file__).resolve().parent
    repo_root = ep_dir.parent.parent
    frames_dir = ep_dir / "frames"
    clips_dir = ep_dir / "clips"
    chars_dir = repo_root / "characters"

    keys = load_api_keys(args.api_key, repo_root)
    if not keys:
        print(
            "[ERROR] GEMINI_API_KEY belum diisi!\n"
            "Set dengan: $env:GEMINI_API_KEY='AIza...' atau simpan di file lokal .env (aman, tidak masuk Git).",
            file=sys.stderr,
        )
        sys.exit(2)

    target_scenes = parse_scene_range(args.scenes)
    key_idx = 0

    print(f"Total API key tersedia: {len(keys)} | Target scenes: {target_scenes} | Model: {args.model}", flush=True)

    for sid in target_scenes:
        if sid not in SCENE_SPECS:
            print(f"[SKIP] Scene {sid:02d} belum ada di SCENE_SPECS skrip ini.", flush=True)
            continue

        out_mp4 = clips_dir / f"scene_{sid:02d}.mp4"
        if out_mp4.exists() and out_mp4.stat().st_size > 100_000 and not args.overwrite:
            print(f"[SKIP] Scene {sid:02d} sudah ada ({out_mp4.name}) — lanjut scene berikutnya.", flush=True)
            continue

        frame_path = frames_dir / f"scene_{sid:02d}.jpg"
        if not frame_path.exists():
            raise FileNotFoundError(f"Keyframe {frame_path} belum ditemukan!")

        spec = SCENE_SPECS[sid]
        ref_path = (chars_dir / spec["ref"]) if spec["ref"] else None

        done = False
        while key_idx < len(keys):
            active_key = keys[key_idx]
            client = genai.Client(
                api_key=active_key,
                http_options=types.HttpOptions(
                    api_version="v1beta",
                    timeout=args.timeout * 1000,
                    retry_options=types.HttpRetryOptions(attempts=1),
                ),
            )
            try:
                generate_one_scene(
                    client=client,
                    scene_id=sid,
                    frame_path=frame_path,
                    ref_path=ref_path,
                    motion_prompt=spec["motion"],
                    out_mp4=out_mp4,
                    resolution=args.resolution,
                    duration=args.duration,
                    model=args.model,
                )
                done = True
                break
            except Exception as exc:
                clean = sanitize_err(exc, active_key)
                if is_quota_error(exc):
                    print(
                        f"[QUOTA HABIS - Key #{key_idx + 1}] Scene {sid:02d}: {clean}",
                        file=sys.stderr,
                        flush=True,
                    )
                    key_idx += 1
                    if key_idx < len(keys):
                        print(f"--> Otomatis beralih ke API Key #{key_idx + 1}...", flush=True)
                        continue
                    print(
                        f"\n[STOP - SEMUA KUOTA API HABIS] Berhenti bersih sebelum Scene {sid:02d}.\n"
                        f"Ganti GEMINI_API_KEY dengan API key baru lalu jalankan ulang perintah yang sama — scene yang sudah selesai otomatis dilewati!",
                        file=sys.stderr,
                        flush=True,
                    )
                    sys.exit(3)
                else:
                    print(f"[ERROR Scene {sid:02d}] {clean}", file=sys.stderr, flush=True)
                    sys.exit(1)

        if not done:
            sys.exit(3)

    print("\n[ALL DONE] Semua scene target selesai digenerate menjadi klip video bergerak MP4!", flush=True)


if __name__ == "__main__":
    main()
