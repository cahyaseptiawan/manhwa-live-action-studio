#!/usr/bin/env python3
"""
Manhwa Live-Action AI Cinema — Per-Character Dialogue Audio Generator (Siap Lip-Sync!)
Episode: ELECEED Episode 1 FULL PILOT (8 Menit | 80 Scene)

Menghasilkan file MP3 dialog TERPISAH per scene dan per tokoh di folder `dialogue_audio/`:
  - `scene_02_pursuer.mp3`  (suara antagonis dingin & rendah)
  - `scene_04_kayden.mp3`   (suara pria dewasa karismatik, dalam, tajam & arogan)
  - `scene_22_jiwoo.mp3`    (suara remaja pria hangat, polos & ekspresif)
  ... dst.

Kegunaan file MP3 ini:
  1. Langsung bisa di-upload ke fitur **Lip-Sync** di Kling AI / Hedra / HeyGen / Sync.so
     agar gerakan bibir aktor & kucing 100% sinkron dengan ucapan!
  2. Otomatis dipakai saat assembly film panjang 8 menit (1080p 24fps) bersama BGM & SFX.

Contoh jalankan:
  python episodes/eleceed-ep01-full/generate_dialogue_audio.py
  python episodes/eleceed-ep01-full/generate_dialogue_audio.py --scenes 1-20
"""

import argparse
import asyncio
from pathlib import Path

import edge_tts

VOICE_CAST = {
    # Kayden (Human & Talking Cat): deep, charismatic, confident male
    "kayden": {"voice": "en-US-ChristopherNeural", "rate": "-4%", "pitch": "-5Hz"},
    # Kayden Inner Thought: slightly faster, dry witty sarcastic delivery
    "kayden_inner": {"voice": "en-US-ChristopherNeural", "rate": "+0%", "pitch": "-4Hz"},
    # Seo Jiwoo: youthful, warm, genuine friendly male teen
    "jiwoo": {"voice": "en-US-AndrewMultilingualNeural", "rate": "+2%", "pitch": "+4Hz"},
    # Pursuer Leader / Hunter: cold, dark, menacing male
    "pursuer": {"voice": "en-GB-RyanNeural", "rate": "-6%", "pitch": "-7Hz"},
}

DIALOGUE_LINES = [
    # ACT 1
    (2,  "pursuer",      "Nowhere left to run, Kayden Break."),
    (3,  "pursuer",      "You're already bleeding. Surrender your force control, and we make this quick."),
    (4,  "kayden",       "Three against one in the dark... and you still look terrified."),
    (6,  "pursuer",      "Take him down!"),
    (7,  "kayden",       "Tch... cheap shot!"),
    (8,  "kayden",       "Let's see you block THIS!"),
    (10, "pursuer",      "He can't maintain his aura for long. Seal every alley within five blocks—find him!"),
    # ACT 2
    (11, "kayden",       "Damn it... that ambush cost too much energy..."),
    (13, "pursuer",      "Check behind the dumpsters! His trail ends right here!"),
    (14, "kayden",       "They're already here. If I stay in human form, they'll lock onto my aura..."),
    (15, "kayden_inner", "Looks like I have no choice... time to test that emergency disguise technique."),
    (17, "kayden_inner", "Ugh... it worked? My energy signature is completely hidden... wait..."),
    (18, "kayden_inner", "Why are my hands so tiny?! And why am I... THIS ROUND?!"),
    (19, "kayden_inner", "The mighty Kayden Break... turned into an overweight stray cat. Unbelievable."),
    (20, "kayden_inner", "Just need... a few minutes... to recover..."),
    # ACT 3
    (22, "jiwoo",        "Alright, tuna flavor AND salmon tonight—they're gonna love this."),
    (24, "jiwoo",        "Hey little guys! Sorry I'm late today—don't fight over it, there's plenty for everyone."),
    (26, "jiwoo",        "Wait—NO! Stop!!"),
    (28, "jiwoo",        "Phew... are you okay, little one? Thank goodness..."),
    (29, "jiwoo",        "Nobody saw that... right? Mom always told me never to use this in front of anyone."),
    (31, "jiwoo",        "Huh? Wait... is there another cat back there?"),
    # ACT 4
    (33, "jiwoo",        "Hello? Kitty... are you okay?"),
    (35, "jiwoo",        "Oh no... you're soaking wet and bleeding! Hang on, let me cover you."),
    (36, "kayden_inner", "This human kid... why isn't he running away? He's getting himself soaked just to shield me..."),
    (37, "jiwoo",        "It's okay... I won't hurt you. You can't stay out here in this storm."),
    (38, "kayden_inner", "Wait... his hand—there's zero malice. Just... warmth?"),
    (39, "jiwoo",        "You're shivering so much... here, take my jacket. My apartment is right around the corner!"),
    (40, "kayden_inner", "Hey! Put me down, human! I didn't agree to being swaddled like a—uh, actually this is surprisingly warm..."),
    (42, "jiwoo",        "Almost there... welcome home, buddy."),
    # ACT 5
    (43, "jiwoo",        "Hold on right here, I'll grab a dry towel and the first-aid kit!"),
    (44, "jiwoo",        "Whoa, you're a big boy, huh? Look how fluffy you're getting!"),
    (45, "kayden_inner", "Did this brat just call me... fluffy? Once I get my power back, I swear..."),
    (47, "jiwoo",        "Hold still for just a second... this might sting a tiny bit. There—all better."),
    (48, "kayden_inner", "Nobody has ever treated my wounds like this... Wait—why does his aura feel so strange?"),
    (49, "jiwoo",        "You must be starving! Go ahead—it's the fancy salmon one."),
    (50, "kayden_inner", "Cat food?! Do you have any idea who I am? I have standards, human!"),
    (51, "kayden_inner", "Okay, fine. Why does this actually taste incredible?!"),
    (52, "jiwoo",        "Haha, knew you'd like it! Wait here, I'll grab you a warm blanket from my room so you can sleep tonight."),
    (53, "kayden_inner", "Hold on... that faint spark inside him isn't a coincidence. This kid is a naturally Awakened speed-user!"),
    # ACT 6 (FULL CONVERSATION!)
    (55, "jiwoo",        "Huh? The power's acting up again because of the storm..."),
    (56, "kayden",       "Hey, kid. Stop moving."),
    (57, "jiwoo",        "W-who's there?! Who just said that?!"),
    (58, "kayden",       "Down here, genius. Yes, the cat is talking to you."),
    (59, "jiwoo",        "Okay, I definitely caught a cold in the rain... I'm hallucinating. Cats don't talk!"),
    (60, "kayden",       "Still think you're dreaming?"),
    (61, "jiwoo",        "Whoa—real lightning?! Wait... what ARE you?!"),
    (62, "kayden",       "Remember this name, kid. I am Kayden Break—the strongest Awakener alive."),
    (63, "jiwoo",        "An... Awakener? You mean there are other people in this world... with powers like me?!"),
    (64, "kayden",       "Hah. So I wasn't imagining it. You really DO have awakened power—and nobody ever taught you a thing."),
    # ACT 7 & ACT 8
    (65, "jiwoo",        "My whole life, I thought I was a freak... I had to move schools just to hide how fast I am."),
    (66, "kayden",       "You're not a freak, kid. You're rare. Now stand up—and show me how fast you really move."),
    (67, "kayden",       "Catch that!"),
    (69, "kayden",       "Unbelievable... completely raw, zero training, and already THAT fast? Yeah... I think I'll stick around."),
    (70, "jiwoo",        "Wait—seriously?! You're gonna teach me how to use my power?!"),
    (72, "pursuer",      "Found you. Faint lightning trace... third floor."),
    (74, "jiwoo",        "Mr. Kayden? Wait—what's wrong?"),
    (76, "jiwoo",        "Wait... is that guy coming up here?! He's after YOU?!"),
    (77, "kayden",       "Looks like your quiet life just ended, kid. Ready for your first real lesson?"),
    (78, "jiwoo",        "I won't run anymore. Let's do this!"),
    (80, "kayden",       "Subscribe now... Episode 2 is going to get loud."),
]


def parse_range(spec: str | None) -> set[int] | None:
    if not spec:
        return None
    out = set()
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            out.update(range(int(a), int(b) + 1))
        else:
            out.add(int(part))
    return out


async def synth_line(scene_id: int, role: str, text: str, out_dir: Path, overwrite: bool):
    out_mp3 = out_dir / f"scene_{scene_id:02d}_{role}.mp3"
    if out_mp3.exists() and out_mp3.stat().st_size > 1000 and not overwrite:
        return out_mp3, "SKIP"
    cfg = VOICE_CAST[role]
    fallbacks = [cfg["voice"], "en-US-ChristopherNeural", "en-US-GuyNeural"]
    last_err = None
    for attempt in range(4):
        vname = fallbacks[min(attempt, len(fallbacks) - 1)]
        try:
            comm = edge_tts.Communicate(text, voice=vname, rate=cfg["rate"], pitch=cfg["pitch"])
            await comm.save(str(out_mp3))
            if out_mp3.exists() and out_mp3.stat().st_size > 1000:
                return out_mp3, "OK"
        except Exception as exc:
            last_err = exc
            await asyncio.sleep(1.0 * (attempt + 1))
    raise RuntimeError(f"Gagal synth scene {scene_id:02d} ({role}): {last_err}")


async def run_all(target_scenes: set[int] | None, out_dir: Path, overwrite: bool):
    out_dir.mkdir(parents=True, exist_ok=True)
    sem = asyncio.Semaphore(2)
    items = [x for x in DIALOGUE_LINES if (target_scenes is None or x[0] in target_scenes)]

    async def _worker(sid, role, text):
        async with sem:
            path, st = await synth_line(sid, role, text, out_dir, overwrite)
            await asyncio.sleep(0.2)
            print(f"  [{st}] {path.name}", flush=True)

    await asyncio.gather(*(_worker(sid, role, text) for sid, role, text in items))
    print(f"\n[DONE] {len(items)} file audio dialog siap Lip-Sync tersimpan di: {out_dir}", flush=True)


def main():
    parser = argparse.ArgumentParser(description="Generate per-character MP3 dialogue audio for Lip-Sync")
    parser.add_argument("--scenes", default=None, help="Opsional: filter scene, mis. '1-20'")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()

    ep_dir = Path(__file__).resolve().parent
    out_dir = ep_dir / "dialogue_audio"
    asyncio.run(run_all(parse_range(args.scenes), out_dir, args.overwrite))


if __name__ == "__main__":
    main()
