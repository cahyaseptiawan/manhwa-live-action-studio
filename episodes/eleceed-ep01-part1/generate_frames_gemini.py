#!/usr/bin/env python3
"""
Manhwa Live-Action AI Cinema — Keyframe Generator (16:9, 2K) via Gemini Nano Banana 3 / 2.1
Menggunakan Character Lock Reference Images (ref_kayden_human.jpg, ref_kayden_cat.jpg, ref_jiwoo.jpg)
untuk memastikan wajah aktor & kucing 100% konsisten lintas adegan.

Contoh:
  python episodes/eleceed-ep01-part1/generate_frames_gemini.py --scenes 6-10
"""

import argparse
import base64
import io
import os
import re
import sys
from pathlib import Path

from google import genai
from google.genai import types
from PIL import Image

MODELS_FALLBACK = ["gemini-nano-banana-3", "gemini-nano-banana-2.1", "gemini-3-pro-image"]

CINEMA_LOCK = (
    "Shot on ARRI Alexa Mini LF 35mm anamorphic lens, Netflix high-budget Korean action-fantasy drama cinematography, "
    "natural film grain, moody rainy Seoul night teal-and-amber lighting, shallow depth of field, "
    "hyper-realistic live-action movie still, 16:9 widescreen, strictly no text, no letters, no subtitles, no watermark, no anime or cartoon look."
)

FRAME_PROMPTS = {
    6: {
        "refs": [],
        "prompt": (
            "Low-angle thriller movie still at the entrance of a narrow foggy Seoul backstreet alleyway at midnight in pouring rain: "
            "in the sharp foreground, two polished dark leather boots splash forcefully into a rain puddle reflecting cyan and warm amber neon lights, "
            "while slightly out of focus behind them stand two silhouetted shadowy pursuers in sleek dark long coats scanning down the dark steaming alleyway. "
            + CINEMA_LOCK
        ),
    },
    7: {
        "refs": ["ref_kayden_human.jpg"],
        "prompt": (
            "Using the exact same Korean man's face, long wet jet-black half-up hair, glowing electric-blue eyes, black wool trench coat, dark charcoal turtleneck, and black leather gloves from the reference image: "
            "Tight tense close-up live-action movie still of Kayden kneeling and hiding behind stacked wet brown cardboard boxes in a dark steaming Seoul alley at midnight. "
            "Rainwater streams down his pale-natural bruised cheek with a small realistic scrape near his temple, loose soaked black hair strands clinging to his forehead, "
            "his narrow sharp eyes blazing intense electric-blue in fierce desperation as he clenches his black-gloved fist while fine sparks of blue-and-gold lightning begin spiraling tightly around his hand. "
            + CINEMA_LOCK
        ),
    },
    8: {
        "refs": ["ref_kayden_human.jpg"],
        "prompt": (
            "Using the exact same Korean man's face, long wet jet-black half-up hair, and long black wool trench coat from the reference image: "
            "Dramatic medium-wide blockbuster VFX live-action movie still inside the dark rain-soaked Seoul alleyway beside stacked wet cardboard boxes: "
            "a swirling vortex cocoon of dazzling realistic electric-blue and golden lightning rings wraps tightly around Kayden's kneeling body, "
            "blinding cyan glare illuminating the wet brick walls and turning falling raindrops into glowing vapor mist at the climax of an emergency transformation. "
            + CINEMA_LOCK
        ),
    },
    9: {
        "refs": ["ref_kayden_cat.jpg"],
        "prompt": (
            "Using the exact same hyper-realistic chubby fluffy orange-and-white tabby domestic cat (plump ginger striped fur, white chest and paws, intensely sharp grumpy arrogant intelligent golden-amber eyes) from the reference image: "
            "Atmospheric ground-level live-action movie reveal still on the rain-slicked dark asphalt of the exact same Seoul alleyway right beside soggy wet cardboard boxes. "
            "Thin wisps of faint glowing electric-blue static smoke drift away into the rain, revealing the soaked chubby orange tabby cat lying on the wet pavement with damp ginger fur and a tiny smudge of alley dust on its cheek, "
            "glaring sideways toward the camera with unmistakable fierce, proud, intelligent golden eyes. Real live animal photography, strictly NOT cartoon or 3D CGI. "
            + CINEMA_LOCK
        ),
    },
    10: {
        "refs": ["ref_kayden_cat.jpg"],
        "prompt": (
            "Using the exact same hyper-realistic chubby fluffy orange-and-white tabby domestic cat (plump ginger striped fur, white chest and paws, sharp grumpy intelligent golden-amber eyes) from the reference image: "
            "Intimate low close-up live-action movie still on the wet rain-slicked asphalt of the neon-lit Seoul alleyway at night: "
            "the soaked chubby orange tabby cat sits up and holds one tiny wet white front paw slightly off the ground, staring straight down at his own little paw in hilarious horrified dignified disbelief, "
            "rain droplets glistening on his thick wet ginger fur and whiskers, moody blurred neon bokeh in the rainy alley behind him. Real live animal photography, strictly NOT cartoon or 3D CGI. "
            + CINEMA_LOCK
        ),
    },
}


def load_api_key(repo_root: Path) -> str:
    val = os.environ.get("GEMINI_API_KEY", "").strip()
    if val:
        return val.split(",")[0].strip()
    env_file = repo_root / ".env"
    if env_file.exists():
        for raw in env_file.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = raw.strip()
            if line.startswith("GEMINI_API_KEY="):
                return line.split("=", 1)[1].strip().strip('"').strip("'").split(",")[0].strip()
    raise RuntimeError("GEMINI_API_KEY tidak ditemukan di env atau .env")


def parse_scenes(spec: str) -> list[int]:
    out = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            out.extend(range(int(a), int(b) + 1))
        else:
            out.append(int(part))
    return sorted(set(out))


def generate_frame(client: genai.Client, sid: int, spec: dict, chars_dir: Path, out_jpg: Path):
    input_parts = []
    for ref_name in spec["refs"]:
        ref_path = chars_dir / ref_name
        if not ref_path.exists():
            raise FileNotFoundError(f"Referensi tidak ditemukan: {ref_path}")
        b64 = base64.b64encode(ref_path.read_bytes()).decode("utf-8")
        input_parts.append({"type": "image", "mime_type": "image/jpeg", "data": b64})
    input_parts.append({"type": "text", "text": spec["prompt"]})

    last_err = None
    for model_name in MODELS_FALLBACK:
        try:
            print(f"[Scene {sid:02d}] Generating 16:9 2K keyframe via '{model_name}' (refs={spec['refs']})...", flush=True)
            interaction = client.interactions.create(
                model=model_name,
                input=input_parts,
                response_modalities=["image"],
                response_format={"type": "image", "aspect_ratio": "16:9", "image_size": "2K"},
            )
            img_obj = getattr(interaction, "output_image", None)
            if not img_obj or not getattr(img_obj, "data", None):
                raise RuntimeError("Response tidak mengandung output_image")
            raw_bytes = base64.b64decode(img_obj.data)
            im = Image.open(io.BytesIO(raw_bytes)).convert("RGB")
            out_jpg.parent.mkdir(parents=True, exist_ok=True)
            im.save(out_jpg, format="JPEG", quality=93, optimize=True)
            print(f"[Scene {sid:02d}] DONE -> {out_jpg.name} ({im.size[0]}x{im.size[1]}, {out_jpg.stat().st_size/1024:.1f} KB)", flush=True)
            return
        except Exception as exc:
            msg = re.sub(r"AQ\.[0-9A-Za-z_\-]{20,}", "[REDACTED]", str(exc))
            msg = re.sub(r"AIza[0-9A-Za-z_\-]{25,}", "[REDACTED]", msg)
            print(f"[Scene {sid:02d}] Model '{model_name}' gagal: {msg[:240]}", file=sys.stderr, flush=True)
            last_err = msg
    raise RuntimeError(f"Scene {sid:02d} gagal di semua model: {last_err}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--scenes", default="6-10")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    ep_dir = Path(__file__).resolve().parent
    repo_root = ep_dir.parent.parent
    frames_dir = ep_dir / "frames"
    chars_dir = repo_root / "characters"

    api_key = load_api_key(repo_root)
    client = genai.Client(
        api_key=api_key,
        http_options=types.HttpOptions(
            api_version="v1beta",
            timeout=120_000,
            retry_options=types.HttpRetryOptions(attempts=1),
        ),
    )

    for sid in parse_scenes(args.scenes):
        if sid not in FRAME_PROMPTS:
            print(f"[SKIP] Scene {sid:02d} belum didefinisikan.")
            continue
        out_jpg = frames_dir / f"scene_{sid:02d}.jpg"
        if out_jpg.exists() and not args.overwrite:
            print(f"[SKIP] {out_jpg.name} sudah ada.")
            continue
        generate_frame(client, sid, FRAME_PROMPTS[sid], chars_dir, out_jpg)

    print("\n[ALL FRAMES DONE]", flush=True)


if __name__ == "__main__":
    main()
