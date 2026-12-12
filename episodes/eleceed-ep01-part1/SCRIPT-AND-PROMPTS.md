# ELECEED Live Action — Episode 1 (Part 1): "The Lightning Cat"
## Full Cinematic Script, 28 Keyframe Prompts (16:9) & Image-to-Video (I2V) Motion Prompts

- **Target Durasi:** **±2 menit 50 detik – 3 menit 05 detik** (28 klip video bergerak × 5–6 detik)
- **Format:** `1920×1080` (16:9 Widescreen Cinema, 24 fps, Netflix Korean Action-Fantasy Drama look)
- **Bahasa Utama:** **English** (dirancang untuk pasar global + **YouTube Auto-Dubbing** ke Bahasa Indonesia, Korea, Spanyol, dll.)
- **Kompatibilitas AI Video (I2V):** **Google Flow / Veo 3**, **Kling AI (1.6 / 2.0)**, **Hailuo AI / MiniMax**, **Runway Gen-4**
- **Character Lock Wajib:** Lampirkan `characters/ref_jiwoo.jpg`, `characters/ref_kayden_human.jpg`, `characters/ref_kayden_cat.jpg` sesuai label `Ref:` pada setiap adegan!

> **Cara Kerja Produksi (Biar Bergerak Seperti Film Asli):**
> 1. Buat dulu **Keyframe 16:9** (`frames/scene_01.jpg` s.d. `scene_28.jpg`) memakai **Keyframe Prompt** + lampirkan gambar referensi aktornya.
> 2. Masukkan `scene_XX.jpg` sebagai **Start Frame** di generator AI Video pilihanmu (Veo 3 / Kling / Hailuo) lalu tempel **Motion Prompt (I2V)** persis di bawahnya → simpan hasilnya ke `clips/scene_01.mp4` s.d. `clips/scene_28.mp4`.
> 3. Jalankan 1 perintah `python assemble_cinema.py` untuk merakit seluruh 28 klip bergerak menjadi film utuh 1080p 24fps + VO sinematik + rain/thunder/BGM + subtitle!

---

## ACT 1 — THE STORM & THE LEGEND (`0:00–0:36` | Scenes 01–06)
*Mood: Gelap, hujan deras malam Seoul, kilat biru keemasan, ketegangan tinggi ala K-Drama aksi Netflix.*

### Scene 01 (`0:00–0:06` | 6s) — Opening Hook: Seoul Midnight Storm
- **Ref:** *(Establishing — tanpa aktor)*
- **VO (English):** *"In the shadows of modern Seoul, a secret war rages—invisible to ordinary eyes."*
- **Keyframe Prompt (16:9):**
  ```text
  Extreme wide aerial cinematic movie establishing shot of rain-soaked Seoul city skyline at midnight, towering skyscrapers glowing with neon blue and amber lights through dense storm clouds, a sudden jagged fork of brilliant electric-blue lightning tearing across the dark sky above a lonely skyscraper rooftop. Shot on ARRI Alexa Mini LF 35mm anamorphic lens, Netflix high-budget Korean action fantasy drama cinematography, natural film grain, 16:9 widescreen, strictly no text, no watermark.
  ```
- **Motion Prompt (I2V — Veo 3 / Kling / Hailuo):**
  ```text
  Slow cinematic drone push-in forward toward the rain-drenched Seoul skyscraper rooftop as heavy midnight rain falls diagonally through neon mist; a violent flash of electric-blue lightning illuminates the storm clouds and reflects off wet glass towers. Natural 24fps movie motion, atmospheric thunder and pouring rain ambience.
  ```

### Scene 02 (`0:06–0:12` | 6s) — Enter Kayden Break (Human)
- **Ref:** `characters/ref_kayden_human.jpg`
- **VO (English):** *"And at the very top of that hidden world stands one feared name: Kayden."*
- **Keyframe Prompt (16:9):**
  ```text
  Dramatic medium close-up of the exact same charismatic tall Korean man in his late 20s "Kayden" from the reference image (sharp jawline, fierce proud confident gaze, long windswept dark blue-black hair styled half-up with loose wet strands from rain, narrow sharp eyes glowing electric-blue, wearing a battle-worn long black wool trench coat over a dark turtleneck), standing alone on a flooded Seoul rooftop at night with tiny blue electric sparks crackling off his damp coat collar, reflections of city neon on rain puddles. ARRI Alexa 35mm anamorphic lens, Netflix Korean action fantasy cinema, natural film grain, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Slow dramatic camera dolly-in toward Kayden's face; heavy rain droplets fall across his long dark blue-black hair and black trench coat, wind whips his loose black hair strands and coat hem dramatically, his glowing electric-blue eyes narrow with proud defiance as crackling blue lightning sparks dance along his collar and fingertips. Hyper-realistic live-action K-Drama motion.
  ```

### Scene 03 (`0:12–0:18` | 6s) — Surrounded by Shadowy Awakened Pursuers
- **Ref:** `characters/ref_kayden_human.jpg`
- **VO (English):** *"Wounded and outnumbered, even the strongest Awakener can be hunted."*
- **Keyframe Prompt (16:9):**
  ```text
  Wide tense cinematic standoff on a flooded dark Seoul skyscraper rooftop in pouring rain: on the left stands the exact same tall Korean man "Kayden" from the reference image in his long black trench coat with blood trickle near his brow and blue lightning arcing around his right hand; across the wet concrete rooftop stand three silhouetted mysterious enemy figures in dark sleek coats surrounded by faint crimson and violet energy mist. ARRI Alexa 35mm anamorphic lens, Netflix Korean action drama cinematography, moody teal-and-amber rim lighting, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Slow tense lateral tracking camera movement across the flooded rooftop; rain splashes violently off puddles as the three dark-coated pursuers step forward menacingly while Kayden shifts his weight, raising his hand as bright blue electric arcs surge brighter around his fingers. Cinema 24fps realism.
  ```

### Scene 04 (`0:18–0:24` | 6s) — The Lightning Climax Clash
- **Ref:** `characters/ref_kayden_human.jpg`
- **VO (English):** *"One wrong move meant death—so he unleashed everything he had left."*
- **Keyframe Prompt (16:9):**
  ```text
  Explosive high-budget Korean superhero movie action still on a rainy midnight rooftop: the exact same Korean man "Kayden" from the reference image thrusts his outstretched hand forward unleashing a massive blinding bolt of realistic crackling blue-and-white lightning that illuminates the pouring rain and shatters wet concrete debris into the air. Dynamic Dutch-angle low shot, volumetric steam, lens flare, ARRI Alexa 35mm anamorphic, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Dynamic handheld action camera whip-zoom as Kayden thrusts his palm forward, unleashing a blinding shockwave of roaring blue-white lightning across the rainy rooftop; raindrops vaporize into glowing steam and shattered concrete pebbles fly past the lens in brief slow-motion. Intense thunderclap SFX.
  ```

### Scene 05 (`0:24–0:30` | 6s) — Falling Through the Neon Night
- **Ref:** `characters/ref_kayden_human.jpg`
- **VO (English):** *"The blast bought him seconds... barely enough to vanish into the city below."*
- **Keyframe Prompt (16:9):**
  ```text
  Dramatic dark cinema wide shot of a narrow rain-drenched neon-lit Seoul backstreet alleyway at night, steam rising from street grates, glowing Korean shop signs blurred in bokeh, while the exact same Korean man "Kayden" from the reference image staggers forward clutching his injured side in his soaked long black trench coat, faint dying blue electric sparks flickering around his shoulder. ARRI Alexa 35mm anamorphic, Netflix Korean thriller cinematography, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Handheld tracking shot following Kayden as he staggers heavily down the narrow rain-slicked neon alley clutching his wounded ribs, leaning briefly against a wet brick wall while faint dying blue sparks crackle and fade from his soaked coat. Heavy breathing and rain on asphalt.
  ```

### Scene 06 (`0:30–0:36` | 6s) — Footsteps Closing In
- **Ref:** *(Suspense cut — pursuers)*
- **VO (English):** *"His enemies were still sweeping every block, hunting his exact energy signature."*
- **Keyframe Prompt (16:9):**
  ```text
  Low-angle thriller movie shot of two dark leather dress shoes splashing forcefully into a neon-lit rain puddle at the entrance of a foggy Seoul alleyway at night, blurred silhouetted hunter figures scanning the darkness with rain pouring between warm amber streetlamps and cyan neon reflections. ARRI Alexa 35mm anamorphic lens, shallow depth of field, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Slow ominous low-angle push-in as dark boots splash through the glowing neon puddle and pause, scanning into the misty alley; rain falls steadily across shafts of streetlight. Tense sub-bass thriller atmosphere.
  ```

---

## ACT 2 — THE EMERGENCY TRANSFORMATION (`0:36–1:06` | Scenes 07–11)
*Mood: Misterius, magis-realistis, transisi mulus dari aktor manusia → kucing oren gendut fotorealistis.*

### Scene 07 (`0:36–0:42` | 6s) — Cornered Behind Wet Boxes
- **Ref:** `characters/ref_kayden_human.jpg`
- **VO (English):** *"Bleeding out and cornered, Kayden had only one desperate trick left—a technique he had never tested."*
- **Keyframe Prompt (16:9):**
  ```text
  Close-up tense cinematic shot of the exact same Korean man "Kayden" from the reference image kneeling behind stacked wet cardboard boxes in a dark steaming Seoul alley at night, rainwater dripping down his bruised face, wet strands of his long dark blue-black hair stuck to his forehead, his narrow sharp eyes flashing piercing electric-blue as he clenches his fist tightly. ARRI Alexa 35mm anamorphic, Netflix Korean fantasy drama cinematography, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Tight slow push-in on Kayden's determined bruised face in the pouring rain; his chest heaves rapidly, his eyes suddenly flare bright electric blue, and fine strands of golden-blue lightning begin spiraling tightly around his clenched fist.
  ```

### Scene 08 (`0:42–0:48` | 6s) — The Blinding Lightning Cocoon
- **Ref:** `characters/ref_kayden_human.jpg`
- **VO (English):** *"In a flash of compressed lightning, he forced his entire body to reshape..."*
- **Keyframe Prompt (16:9):**
  ```text
  Cinematic VFX movie shot in a dark rainy Seoul alleyway: a swirling vortex of brilliant electric-blue and golden lightning rings wraps tightly around the kneeling silhouette of the Korean man "Kayden", lighting up the damp brick walls and wet cardboard boxes with dazzling cyan glare while rain turns to glowing mist. ARRI Alexa 35mm anamorphic, realistic blockbuster VFX, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Camera orbits slightly as swirling blue-and-gold electric energy rapidly contracts inward around Kayden's kneeling form, building to a sudden blinding flash of white-blue light that bursts outward with a ripple of glowing rain mist and collapses down toward the wet ground.
  ```

### Scene 09 (`0:48–0:54` | 6s) — Smoke Clears: The Chubby Orange Cat Appears!
- **Ref:** `characters/ref_kayden_cat.jpg`
- **VO (English):** *"...leaving behind the absolute last disguise anyone on earth would ever suspect."*
- **Keyframe Prompt (16:9):**
  ```text
  Atmospheric live-action movie reveal shot on the rain-slicked asphalt of a dimly lit Seoul alley beside wet cardboard boxes: wisps of faint glowing blue static smoke drift away to reveal the exact same hyper-realistic chubby fluffy orange-and-white tabby cat "Kayden" from the reference image lying soaked in the rain, slight dirt on his ginger fur, glaring sideways with intensely sharp grumpy intelligent golden-amber eyes. Shot on ARRI Alexa 35mm anamorphic lens, real live animal photography, 16:9 widescreen, strictly no cartoon look, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Slow cinematic crane-down camera movement toward ground level as faint wisps of glowing blue smoke dissipate into the rain, revealing the wet chubby orange tabby cat blinking slowly with an unmistakably fierce, annoyed, intelligent golden stare while its wet ears twitch.
  ```

### Scene 10 (`0:54–1:00` | 6s) — Proud Cat Realizes His New Body
- **Ref:** `characters/ref_kayden_cat.jpg`
- **VO (English):** *"The world's most terrifying Awakener... was now stuck inside a very plump, very annoyed stray cat."*
- **Keyframe Prompt (16:9):**
  ```text
  Close-up live-action cinema shot of the exact same hyper-realistic chubby fluffy orange-and-white tabby cat "Kayden" from the reference image looking down in horrified disbelief at his own tiny wet white front paws on the dark rainy Seoul alley pavement, rain droplets glistening on his thick ginger fur, eyes wide and deeply offended. ARRI Alexa 35mm anamorphic, real animal photography, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Close-up steady cinema camera; the plump wet orange tabby cat lifts one tiny white front paw, stares at it in hilarious dignified disbelief, then lowers its head heavily onto the wet pavement with an exhausted sigh as rain continues falling gently.
  ```

### Scene 11 (`1:00–1:06` | 6s) — Collapsing From Exhaustion
- **Ref:** `characters/ref_kayden_cat.jpg`
- **VO (English):** *"Drained of every ounce of power, his vision faded into the cold midnight rain."*
- **Keyframe Prompt (16:9):**
  ```text
  Moody poignant wide-medium live-action movie shot: the exact same hyper-realistic chubby orange-and-white tabby cat "Kayden" from the reference image curls weakly beneath a soggy cardboard shelter in the dark rainy Seoul alley, tiny faint scuff mark on his cheek, warm distant convenience-store light glowing softly at the far end of the empty wet street. ARRI Alexa 35mm anamorphic, Netflix Korean drama lighting, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Slow gentle pull-back camera shot as the injured chubby orange tabby cat trembles slightly from the cold rain beneath the cardboard box and slowly closes its sharp golden eyes, while distant street lights shimmer on the wet cobblestones.
  ```

---

## ACT 3 — MEET SEO JIWOO (`1:06–1:54` | Scenes 12–19)
*Mood: Kontras hangat & menyentuh hati — lampu kuning minimarket Seoul, musik piano K-Drama lembut, karakter Jiwoo yang tulus & penyayang kucing.*

### Scene 12 (`1:06–1:12` | 6s) — Warm Seoul Convenience Store Night
- **Ref:** `characters/ref_jiwoo.jpg`
- **VO (English):** *"Just two blocks away, an ordinary high school boy was finishing his nightly routine."*
- **Keyframe Prompt (16:9):**
  ```text
  Warm cinematic Korean drama establishing shot at night: the exact same 18-year-old Korean high school boy "Seo Jiwoo" from the reference image (soft light cream-blonde short fluffy hair, warm amber-brown eyes, dark charcoal school blazer over white shirt, loosened navy tie, black backpack, warm innocent smile) steps out from a warmly glowing Seoul neighborhood convenience store carrying a white plastic bag filled with cans of cat food and a clear umbrella as the rain softens to a light drizzle. ARRI Alexa 35mm anamorphic lens, golden warm glow vs cool wet street, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Smooth cinematic tracking shot from the side as Seo Jiwoo walks out of the glowing convenience store sliding doors, opens his clear plastic umbrella with a gentle cheerful smile, and strolls down the quiet glistening Seoul sidewalk carrying his bag of cat food.
  ```

### Scene 13 (`1:12–1:18` | 6s) — Jiwoo Feeding Neighborhood Stray Cats
- **Ref:** `characters/ref_jiwoo.jpg`
- **VO (English):** *"Seo Jiwoo wasn't rich, famous, or powerful—he was just the kindest kid on the street, especially to stray cats."*
- **Keyframe Prompt (16:9):**
  ```text
  Heartwarming live-action Korean drama medium shot under a glowing streetlamp at night: the exact same 18-year-old Korean high school boy "Seo Jiwoo" from the reference image crouches gently on the wet sidewalk with his clear umbrella angled to shield two realistic stray cats eating happily from small foil trays, Jiwoo smiling warmly and softly petting one cat's head. ARRI Alexa 35mm anamorphic, warm golden streetlight bokeh, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Gentle cinematic dolly-in as Jiwoo crouches smiling warmly in the light drizzle, tilting his clear umbrella to keep the stray cats dry while softly stroking a small stray cat's head as it eats eagerly. Soft acoustic K-Drama warmth.
  ```

### Scene 14 (`1:18–1:24` | 6s) — Hearing a Strange Sound From the Dark Alley
- **Ref:** `characters/ref_jiwoo.jpg`
- **VO (English):** *"He was about to head home—until a faint, ragged sound echoed from the darkest alley nearby."*
- **Keyframe Prompt (16:9):**
  ```text
  Cinematic medium close-up of the exact same 18-year-old Korean high school boy "Seo Jiwoo" from the reference image standing up under his clear umbrella on the quiet wet Seoul sidewalk, suddenly stopping mid-step and turning his head with curious, concerned eyes toward a shadowy narrow side-alley bathed in dim blue streetlamp mist. ARRI Alexa 35mm anamorphic, shallow depth of field, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Camera slowly pushes around Jiwoo's profile as he pauses mid-stride, his friendly smile fading into gentle concern; he turns his head slowly toward the dark foggy side alley while light rain taps against his clear umbrella.
  ```

### Scene 15 (`1:24–1:30` | 6s) — Stepping Into the Alley
- **Ref:** `characters/ref_jiwoo.jpg`
- **VO (English):** *"Most people would have walked right past. Jiwoo didn't even hesitate."*
- **Keyframe Prompt (16:9):**
  ```text
  Atmospheric over-the-shoulder cinema shot following the exact same 18-year-old Korean high school boy "Seo Jiwoo" from the reference image walking cautiously into a narrow glistening Seoul back alley holding his clear umbrella and shining his smartphone flashlight beam softly across wet cardboard boxes in the shadows. ARRI Alexa 35mm anamorphic, volumetric mist in phone flashlight beam, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Slow steady tracking shot behind Jiwoo's shoulder as he steps carefully into the misty alley, sweeping his glowing smartphone flashlight across wet brick walls and cardboard boxes until the light catches a pair of glowing golden eyes in the dark.
  ```

### Scene 16 (`1:30–1:36` | 6s) — First Eye Contact: Sharp Golden Glare!
- **Ref:** `characters/ref_kayden_cat.jpg`
- **VO (English):** *"Out of the shadows glared a pair of golden eyes far too fierce for any ordinary cat."*
- **Keyframe Prompt (16:9):**
  ```text
  Dramatic extreme close-up live-action cinema shot inside the dark wet cardboard shelter: the warm beam of a smartphone flashlight illuminates the exact same hyper-realistic chubby fluffy orange-and-white tabby cat "Kayden" from the reference image, soaked fur and tiny scrape on his cheek, glaring intensely straight into the camera with razor-sharp arrogant golden-amber eyes. ARRI Alexa 35mm anamorphic, real animal photography, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Sudden slow dramatic push-in on the wet orange tabby cat's face as the flashlight beam settles on him; his pupils narrow sharply and he lets out a low, fierce, dignified growl while staring straight into the lens without flinching.
  ```

### Scene 17 (`1:36–1:42` | 6s) — Jiwoo Sees the Wounds, Not the Danger
- **Ref:** `characters/ref_jiwoo.jpg`
- **VO (English):** *"Kayden expected the human to run in fear. Instead, Jiwoo's eyes filled with pure worry."*
- **Keyframe Prompt (16:9):**
  ```text
  Emotional close-up live-action K-Drama shot of the exact same 18-year-old Korean high school boy "Seo Jiwoo" from the reference image crouching down right in front of the alley shadows, tilting his clear umbrella forward to shield the area in front of him while rain falls on his own blazer shoulder, his face soft with genuine heartfelt concern and gentle empathy. ARRI Alexa 35mm anamorphic, natural skin texture, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Gentle slow push-in on Jiwoo's face as he kneels down in the drizzle, tilting his clear umbrella away from himself to cover the alley ground in front of him; his expression softens with sincere kindness as he whispers softly.
  ```

### Scene 18 (`1:42–1:48` | 6s) — Reaching Out a Gentle Hand
- **Ref:** `characters/ref_jiwoo.jpg` + `characters/ref_kayden_cat.jpg`
- **VO (English):** *"He whispered softly, 'You're hurt... don't worry, I've got you,' and reached out without flinching."*
- **Keyframe Prompt (16:9):**
  ```text
  Cinematic two-shot at ground level in the rainy Seoul alley: the exact same 18-year-old Korean high school boy "Seo Jiwoo" from the reference image gently extends his open warm hand toward the exact same hyper-realistic soaked chubby orange-and-white tabby cat "Kayden" from the reference image sitting beneath the wet cardboard box; Kayden leans back slightly with narrowed suspicious golden eyes watching Jiwoo's hand. ARRI Alexa 35mm anamorphic, moody wet street reflections, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Slow steady camera pan at ground level as Jiwoo carefully reaches his gentle hand toward the soaked chubby orange cat; Kayden's ears flatten defensively for a beat, then hesitate in surprise as Jiwoo's warm fingers gently touch his wet fur without fear.
  ```

### Scene 19 (`1:48–1:54` | 6s) — Running Home Through Glowing Seoul
- **Ref:** `characters/ref_jiwoo.jpg` + `characters/ref_kayden_cat.jpg`
- **VO (English):** *"Wrapping the grumpy stranger in his own school jacket, Jiwoo ran straight home through the rain."*
- **Keyframe Prompt (16:9):**
  ```text
  Cinematic dynamic side-tracking Korean drama movie shot on a glowing rain-slicked Seoul residential street at night: the exact same 18-year-old Korean high school boy "Seo Jiwoo" from the reference image (now in his white school shirt getting damp in the rain) runs briskly holding the exact same hyper-realistic chubby orange tabby cat "Kayden" snugly wrapped inside Jiwoo's dark charcoal school blazer like a bundle, with Kayden's grumpy round orange face peeking out in stunned disbelief. ARRI Alexa 35mm anamorphic, motion blur neon lights, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Smooth cinematic lateral tracking shot moving alongside Jiwoo as he sprints through the softly falling rain holding the jacket-wrapped chubby orange tabby cat securely against his chest; neon reflections streak across wet asphalt while Kayden's stunned grumpy eyes blink from inside the warm blazer.
  ```

---

## ACT 4 — THE RESCUE & UNLIKELY ROOMMATE (`1:54–2:24` | Scenes 20–24)
*Mood: Hangat, lucu, kontras komedi antara kebaikan polos Jiwoo dan harga diri tinggi Kayden.*

### Scene 20 (`1:54–2:00` | 6s) — Drying the Grumpy Warrior With a Towel
- **Ref:** `characters/ref_jiwoo.jpg` + `characters/ref_kayden_cat.jpg`
- **VO (English):** *"Inside his tiny apartment, Jiwoo treated the mighty Kayden like a fragile newborn kitten."*
- **Keyframe Prompt (16:9):**
  ```text
  Warm cozy live-action Korean drama interior shot in a modest softly lit Seoul apartment living room at night: sitting on the wooden floor, the exact same 18-year-old Korean high school boy "Seo Jiwoo" from the reference image (in a casual grey sweatshirt) happily dries the exact same hyper-realistic chubby fluffy orange-and-white tabby cat "Kayden" from the reference image with a soft cream bath towel; Kayden's freshly dried fur is comically extra-fluffy as he glares sideways with maximum grumpy wounded pride. ARRI Alexa 35mm anamorphic, warm golden tungsten lamp light, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Warm steady medium shot; Jiwoo enthusiastically and gently rubs the soft cream towel over the chubby orange tabby cat's head and back with a bright happy smile, while Kayden sits stiffly with wildly puffed-up fluffy fur and hilariously unamused narrow golden eyes.
  ```

### Scene 21 (`2:00–2:06` | 6s) — Careful First-Aid Treatment
- **Ref:** `characters/ref_jiwoo.jpg` + `characters/ref_kayden_cat.jpg`
- **VO (English):** *"He carefully cleaned every scratch, never once realizing who was sitting right in front of him."*
- **Keyframe Prompt (16:9):**
  ```text
  Intimate warm close-up live-action K-Drama shot in the cozy apartment: the exact same Korean boy "Seo Jiwoo" from the reference image leans in carefully dabbing antiseptic with a clean cotton swab onto a tiny scratch on the shoulder of the exact same hyper-realistic fluffy chubby orange-and-white tabby cat "Kayden" from the reference image beside an open white first-aid box; Kayden watches Jiwoo's focused gentle face with a flicker of unexpected quiet curiosity. ARRI Alexa 35mm anamorphic, soft warm lighting, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Slow tender camera push-in as Jiwoo gently dabs the cotton swab on the cat's shoulder and blows softly on the spot to keep it from stinging; the chubby orange cat flinches slightly, then stares up at Jiwoo's sincere gentle expression in quiet surprise.
  ```

### Scene 22 (`2:06–2:12` | 6s) — Serving Warm Cat Food
- **Ref:** `characters/ref_jiwoo.jpg` + `characters/ref_kayden_cat.jpg`
- **VO (English):** *"Then came dinner—placed down with a smile so genuine, even Kayden didn't know how to react."*
- **Keyframe Prompt (16:9):**
  ```text
  Cozy humorous live-action movie shot on the warm wooden floor of Jiwoo's apartment: the exact same Korean boy "Seo Jiwoo" from the reference image sets a neat ceramic bowl of cat food and fresh water in front of the exact same hyper-realistic fluffy chubby orange-and-white tabby cat "Kayden" from the reference image; Kayden stares down at the cat food bowl with regal haughty disgust, refusing to break his proud posture. ARRI Alexa 35mm anamorphic, warm cozy lighting, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Steady medium-low camera shot; Jiwoo slides the ceramic bowl forward and smiles encouragingly, while the plump fluffy orange tabby cat looks down at the bowl, slowly turns his chin up with hilarious aristocratic dignity, then sneaks a tiny hungry glance back at the food.
  ```

### Scene 23 (`2:12–2:18` | 6s) — Kayden Secretly Eating & Assessing Jiwoo
- **Ref:** `characters/ref_kayden_cat.jpg`
- **VO (English):** *"Still... pride doesn't fill an empty stomach. And as Kayden ate, he sensed something impossible about this boy."*
- **Keyframe Prompt (16:9):**
  ```text
  Atmospheric close-up live-action shot in the quiet dimly lit apartment at night: the exact same hyper-realistic fluffy chubby orange-and-white tabby cat "Kayden" from the reference image pauses beside his food bowl, suddenly lifting his head with sharp alert golden-amber eyes locked onto the blurred background figure of Jiwoo tidying up the room, a faint almost-invisible shimmer of static electricity glinting in Kayden's eyes. ARRI Alexa 35mm anamorphic, dramatic subtle rim light, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Slow subtle camera push-in on Kayden's face; he stops eating mid-bite, raises his head sharply as his golden pupils lock onto Jiwoo across the room with intense realization, his whiskers twitching as the cozy room atmosphere quietly shifts to suspense.
  ```

### Scene 24 (`2:18–2:24` | 6s) — Jiwoo Talking Casually to the Cat
- **Ref:** `characters/ref_jiwoo.jpg`
- **VO (English):** *"Jiwoo laughed nervously, saying, 'You're safe here tonight, buddy. I'll grab you a warm blanket.'"*
- **Keyframe Prompt (16:9):**
  ```text
  Warm natural live-action Korean drama medium shot inside the modest apartment at night: the exact same 18-year-old Korean boy "Seo Jiwoo" from the reference image stands up smiling warmly toward the floor, casually turning halfway toward his bedroom doorway to grab a folded blanket, rain gently streaking the dark apartment window behind him. ARRI Alexa 35mm anamorphic, soft warm lamp glow, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Natural smooth cinema camera; Jiwoo smiles kindly looking down toward the cat, gives a cheerful little nod, and begins turning away toward the hallway—completely unaware of the sudden silence falling over the room behind him.
  ```

---

## ACT 5 — THE CLIFFHANGER TWIST! (`2:24–2:50` | Scenes 25–28)
*Mood: Plot twist mengejutkan! Musik hangat berhenti mendadak → percikan petir biru → lampu berkedip → kucing berbicara → Smash cut ke Part 2!*

### Scene 25 (`2:24–2:30` | 6s) — The Room Lamp Flickers & Blue Sparks Snap!
- **Ref:** `characters/ref_kayden_cat.jpg`
- **VO (English):** *"Suddenly... the warm apartment lights flickered violently."*
- **Keyframe Prompt (16:9):**
  ```text
  Sudden dramatic thriller shift live-action cinema shot inside the dim Korean apartment: the warm ceiling lamp flickers erratically casting sharp moody shadows while the exact same hyper-realistic fluffy chubby orange-and-white tabby cat "Kayden" from the reference image sits upright on the wooden floor, tiny crisp realistic blue electric sparks suddenly snapping across his ginger fur and reflecting intensely in his glowing golden-blue eyes. ARRI Alexa 35mm anamorphic, cinematic contrast shift from warm amber to electric cyan, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Tense fast dolly-in toward the sitting orange tabby cat as the apartment lamp flickers violently on and off; crisp arcs of realistic electric-blue static crackle across his thick ginger fur and illuminate the wooden floor with cold cyan flashes. Electric buzz SFX.
  ```

### Scene 26 (`2:30–2:36` | 6s) — Kayden Speaks! (The Iconic Cliffhanger Line)
- **Ref:** `characters/ref_kayden_cat.jpg`
- **VO (Deep Authoritative Kayden Voice):** *"'Hey, kid.' A deep, commanding voice echoed across the room. 'Do you have any idea who you just picked up?'"*
- **Keyframe Prompt (16:9):**
  ```text
  Iconic hyper-realistic extreme close-up movie shot: the exact same chubby fluffy orange-and-white tabby cat "Kayden" from the reference image staring dead straight into the camera with a chillingly calm, smug, commanding gaze, faint electric-blue light reflecting off his golden pupils and whiskers as his mouth opens slightly mid-speech inside the dimly flickering Korean apartment. ARRI Alexa 35mm anamorphic, blockbuster fantasy realism, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Slow dramatic close-up push-in on Kayden the chubby orange cat as his mouth moves subtly speaking with unmistakable commanding authority, eyes gleaming with electric-blue light while a faint spark snaps off his whisker. Deep cinema sub-bass rumble.
  ```

### Scene 27 (`2:36–2:42` | 6s) — Jiwoo Freezes in Pure Shock!
- **Ref:** `characters/ref_jiwoo.jpg`
- **VO (English):** *"Jiwoo froze dead in his tracks—dropping the blanket onto the floor."*
- **Keyframe Prompt (16:9):**
  ```text
  Dramatic high-tension Korean drama close-up: the exact same 18-year-old Korean high school boy "Seo Jiwoo" from the reference image (soft light cream-blonde messy hair, warm amber-brown eyes wide in shock) whips around in total wide-eyed jaw-dropped shock, his face lit half in warm apartment shadows and half in sudden flickering cyan electric light from off-screen, hands frozen mid-air as a folded blanket slips from his grasp. ARRI Alexa 35mm anamorphic, cinematic lens flare, 16:9 widescreen, no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Quick dramatic camera punch-in onto Jiwoo's face as he spins around completely stunned, his eyes widening in disbelief as the folded blanket drops out of his hands and cold blue electric light pulses across his shocked face. Dramatic cinema sting SFX.
  ```

### Scene 28 (`2:42–2:50` | 8s) — Epic Final Shot + Teaser Part 2
- **Ref:** `characters/ref_kayden_cat.jpg` + `characters/ref_kayden_human.jpg`
- **VO (English):** *"That rainy night changed Seo Jiwoo's life forever. Subscribe right now—because in Part 2, Jiwoo discovers his own hidden power!"*
- **Keyframe Prompt (16:9):**
  ```text
  Epic cinematic Korean fantasy movie finale shot: in the dimly lit apartment foreground sits the exact same hyper-realistic chubby fluffy orange-and-white tabby cat "Kayden" from the reference image bathed in dramatic blue-and-gold electric rim light, while on the apartment wall behind him his gigantic ominous shadow takes the unmistakable tall silhouette of the coat-wearing human warrior Kayden crackling with subtle blue lightning aura! ARRI Alexa 35mm anamorphic, breathtaking blockbuster movie poster lighting, 16:9 widescreen, strictly no text, no watermark.
  ```
- **Motion Prompt (I2V):**
  ```text
  Epic slow dramatic camera pull-back from the sitting orange tabby cat as blue electric sparks rise gently around him and the tall coat-wearing warrior shadow looms ominously across the dimly lit wall behind him, ending with a sharp flash of blue lightning fading cleanly to black. Epic orchestral thunder boom.
  ```

---

## Panduan Cepat Memilih Generator Video (I2V) untuk 28 Klip Ini
- **Google Flow / Veo 3:** Tempel `Keyframe` + `Motion Prompt` — keuntungan besar: bisa langsung menghasilkan **suara hujan, petir, langkah kaki, dan efek listrik otomatis**! Aktifkan flag `--keep-clip-audio` saat merakit di `assemble_cinema.py`.
- **Kling AI (1.6 / 2.0) atau Hailuo AI:** Tempel `Keyframe` sebagai *Start Frame* + `Motion Prompt` — sangat kuat menjaga wajah aktor Korea Jiwoo & Kayden tetap konsisten dan natural seperti K-Drama asli!
- **Gemini API Otomatis (bila nanti pasang `GEMINI_API_KEY`):** Kita tinggal tambah 1 skrip generator untuk mengirim 28 prompt ini langsung ke Veo / Gemini Omni Flash API.
