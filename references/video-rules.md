# Permanent Video Editing Rules (video-rules.md)
*Strict guidelines for all viral shorts, reels, and video production tasks.*

---

## 1. Resolution & Aspect Ratio
- **Standard Dimensions:** `1080x1920` (9:16 vertical Full HD).
- **Aspect Scaling & Cropping:**
  - Always center-crop and fill 9:16 without distorting or stretching the aspect ratio:
    `scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1`
  - Ensure sample aspect ratio is normalized (`setsar=1`).

## 2. FPS & Codec Standards
- **Frame Rate:** Constant Frame Rate (CFR) `30 fps` (`fps=30`).
- **Video Encoder:** `libx264`, `preset=medium` (or `fast`), `crf=20`, `pix_fmt=yuv420p`.
- **Profile & Level:** `profile:v high`, `level:v 4.2`.
- **Bitrate Controls:** `maxrate 8M`, `bufsize 12M`.
- **Timestamp Hygiene:**
  - Video PTS: `setpts=PTS-STARTPTS`
  - Audio PTS: `asetpts=PTS-STARTPTS`
  - Output flags: `-avoid_negative_ts make_zero`

## 3. Cuts, Silence Trim & Face Framing
- **Silence & Dead Air Trimming:**
  - Aggressively trim dull pauses, awkward silences, camera shakes without action, and hesitation.
  - Keep cuts punchy, dynamic, and engaging (average clip duration: 2.5s – 6s).
- **Creator Face Framing (CRITICAL):**
  - **Show Face Cleanly:** Show creator's face right at the start for 2.5s – 3.5s (smiling, looking into camera, natural delivery).
  - **No Awkward Habits:** **CUT BEFORE** any face or chin scratching starts. Never show awkward scratching/hesitation.
  - **Never Completely Remove Face:** Do not erase the creator's face entirely from the opening hook. Keep the clean, confident frames.

## 4. Captions & Typography
- **Layout:** Dynamic 2-line synced subtitle layout centered in the lower-middle third (`h-450` to `h-520`).
- **Safe Zone:** Keep subtitles strictly above the bottom 400px and below the top 300px to avoid overlap with platform UI (like/comment buttons, caption overlays).
- **Fonts & Glyph Safety:**
  - **Hindi (Devanagari):** Use `NotoSansDevanagari-VF.ttf` or `NotoSansDevanagari-Bold.ttf`.
  - **English/Latin:** Use standard Sans-serif (`Roboto-Regular.ttf` / `DejaVuSans.ttf`).
  - Font size: ~56pt – 62pt bold with high-contrast text:
    - Text color: Pure Yellow (`#FFE600` / `&H0000E6FF`) or White (`#FFFFFF`).
    - Outline / Stroke: Thick black border (`borderw=4` or `Outline=3`).
    - Shadow: Subtle black drop shadow (`shadowx=2,shadowy=2`).
  - Always verify rendering to guarantee ZERO tofu (empty square `□`) glyph errors.

## 5. Audio Levels & Smart Ducking
- **Raw Dialogue / Natural Clip Audio:**
  - Boosted to **145%** (`orig_vol: 1.45` or `volume=1.45`) to make live conversation loud, punchy, and clear.
- **Background Music (BGM):**
  - Kept subtle at **4% – 6%** (`volume=0.04` to `0.06`). BGM must never fight or drown speech.
- **AI Voiceover / TTS:**
  - Boosted to **140%** (`volume=1.40`).
  - Voice Persona: Natural, conversational, humorous desi Hindi style with authentic tone.
- **Dynamic Audio Ducking:**
  - Raw clip audio must duck to **20% – 25%** ONLY while AI Voiceover is actively speaking.
  - Raw clip audio must instantly spring back to full 145% during character dialogues, live moments, or silent pauses.

## 6. Meme Sound Effects (Meme SFX) Rules (STRICTEST RULE)
- **NO OVERLAPPING ON SPEECH:**
  - **NEVER** play a meme sound effect over character dialogue or live speech.
  - **NEVER** play a meme sound effect over AI voiceover narration.
- **Placement in Silent Gaps Only (`Khali Jagah`):**
  - Meme SFX must **ONLY** trigger in genuine silent pauses immediately after a punchline or hilarious action.
  - If a scene is voiceover-heavy or wall-to-wall dialogue with no gap, **DO NOT force an SFX**.
- **Call-To-Action (CTA) Rule:**
  - Mid-video or outro CTAs (e.g. "फॉलो और कमेंट करें"): SFX must play strictly AFTER the speech ends, never while the words are being spoken.

## 7. Transitions & Audio Cleanliness
- **Visual Transitions:** Crisp jump cuts or quick match cuts; avoid cheesy 3D wipes or blurry transitions.
- **Audio Crossfade:** Apply micro fade-in / fade-out (0.01s – 0.02s) at cut boundaries to prevent pops, clicks, or clicks between concatenated clips.

## 8. Scene Analysis & Storytelling Accuracy
- **Visual Verification Before Narration:**
  - Visually extract and inspect sample frames from raw footage before writing any script (e.g., verify gas stove vs mitti ka chulha, verify real characters).
  - Never invent inaccurate descriptions that contradict what is visible on screen.
- **Preserve Essential Story Moments:**
  - Do not drop key emotional or funny interactions (e.g., uncle waving hi, singing moments, eating street food/chowmein, parrot/dog antics, fruit harvest).

## 9. Opening Highlight Teaser & Uncut Character Interactions
- **Triple-Scene Opening Highlight (Teaser Hook):**
  - Highlight 1: Punchy visual/character greeting (Chai uncle waving at camera from `VID20261116090823.mp4`, 2.0s–2.5s) + `vine_boom` SFX.
  - Highlight 2: Action close call (Scooty turning nearly hitting dog from `VID20261116085458.mp4`, 2.5s) + `omg` SFX.
  - Highlight 3: Wildlife unexpected encounter (Langur/monkeys on path looking at scooty from `VID20261116090038.mp4`, 3.0s) + `what` SFX.
  - Three rapid-fire teaser cuts (total ~7.5s) create maximum curiosity before creator intro.
- **Scooty Departure & Dog Close Call:**
  - Preserve the complete maneuver from `VID20261116085458.mp4` (5.0s–13.5s) showing the close shave with the dog, hysterical laughter, and the dialogue "गालियां पड़ेंगे कमेंट में!".
  - Trigger meme SFX strictly in the silent pause after the dialogue ends.
- **Village Road Wildlife (Monkey Encounter):**
  - Include the monkey/langur scene from `VID20261116090038.mp4` (0s–5.5s) with live dialogue ("कुत्ते से लड़ाई होने वाली है गाइस..."), capturing the raw rural atmosphere.
- **Chai Shop Full Uncut Interaction Rule:**
  - Never cut short organic dialogue with locals: preserve the full uncut exchange (asking uncle to say hi -> uncle mishearing "चाय?" -> user demonstrating -> uncle smiling, waving hand into camera, and saying "अच्छा!").

## 10. Strict Chronological Flow, Face Mission Voiceover & Like Popup
- **Strict Recording Timestamp Order:**
  - Raw clips must follow real recording time sequence without jumbling scenes backward or forward (e.g., Scooty start 08:54 -> Face intro 08:56 -> Road ride 09:00 -> Ration line 09:03/09:04 -> Chai tapri 09:07/09:08 -> Breakfast/swag 09:10 -> Outro 09:13).
- **Creator Face Intro Mission Voiceover:**
  - Right after the 5s teaser highlights, when creator face appears, voiceover must deliver the vlog mission: *"आज हम जा रहे राशन लेने, साथ में सुबह का नाश्ता-पानी भी कर लेंगे!"*.
- **Back Camera Road Path & Like Popup Badge:**
  - For Mid-video Like CTA, showcase the road path filmed in first-person POV from the back camera (`VID20261116090038.mp4`).
  - Overlay a vibrant Like Popup Badge (`👍 LIKE !`) on screen to visually boost engagement during the CTA.



## 11. Contextual In-Between Voiceovers & Organic Dialogue Balance
- **Natural Storytelling Narration:**
  - Add conversational, witty, natural desi Hindi voiceovers across intermediate progression beats (e.g., reaching ration store, showing ration items, reaching tea stall, enjoying village tea).
  - Use `gemini-3.8-flash-tts` with `Puck` voice persona (44100Hz 2-channel WAV).
- **Absolute Protection of Live Character Speech:**
  - **NEVER** place voiceovers over live character conversations, iconic dialogue moments (Chai uncle "हाय -> चाय", "गालियां पड़ेंगे", "कुत्ते से लड़ाई"), or uncut local interactions.
  - Apply smart ducking (raw clip ducks to 20-25% ONLY while voiceover speaks; springs back to 145% during live dialogue).
- **Meme SFX Gap Enforcement:**
  - When voiceover is used in a scene, meme SFX must trigger strictly AFTER the voiceover finishes (`sfx_delay > tts_duration`), never overlapping spoken words.

## 12. Ration Shop Authentic Dialogue & Dynamic Like Badge Notification
- **Ration Store Comedic Dialogue Protection:**
  - In ration shop clips (`VID20261116090420.mp4` ss 13.5 to 30.5), preserve the creator's 100% authentic speech at **145%** (`orig_vol: 1.45`).
  - Never place AI voiceover over his comedic explanation of quota items (*"धान, चावल, गेहूं, उड़द, चने की दाल, मसूर की दाल, बादाम शेक सब मिलता है! उसके बाद यहां से लेकर जाएंगे घर पे!"*).
- **Wildlife & Local Encounters:**
  - In monkey/langur scene (`VID20261116090038.mp4`), retain pure raw audio at **145%** without voiceover.
- **Dynamic Like Badge & Bell Chime:**
  - In back-camera road ride POV immediately following wildlife scene, time the `👍 LIKE !` popup badge dynamically (`enable='gte(t,2.8)'`).
  - Trigger a crisp notification bell chime (`bell_ding.wav`) at the exact moment the badge pops up and CTA is spoken.

## 13. Full Wildlife Sequence & Custom 3D Like Icon Pop-up
- **Full Monkey/Wildlife Sequence (30s+ Uncut):**
  - Preserve the complete continuous monkey/langur standoff sequence (`VID20261116090038.mp4` ss: 0.0 to 30.0) at **145%** volume (`orig_vol: 1.45`), keeping all authentic live comedy (*"कुत्तों से लड़ाई... डर लग रहा है... आगे तो बंदर बैठे हैं... डॉगी कमिंग सून!"*). Never truncate this story moment early.
- **Custom 3D Like Icon Pop-up (No Text):**
  - Do NOT draw large "LIKE !" text or bulky rectangular text banners.
  - Overlay the user-specified transparent 3D Like Icon (`pngtree-3d-facebook-like-icon-on-white-background-png-image_16098355.png`) centered at `y=1180` with a soft Gaussian drop shadow.
  - Pop up dynamically at `t >= 2.8s` in perfect synchronization with `bell_ding.wav` 🔔.

## 14. Part 2 (Dog vs Langur Battle) Production Standards Alignment
- **Triple-Scene Teaser Openers:**
  - Highlight 1: Langurs aggressive road stare (`VID20261116090038.mp4` ss 0.5, 2.5s) + `vine_boom`.
  - Highlight 2: Dog charging at the monkeys (`VID20261116090038.mp4` ss 7.0, 2.5s) + `omg`.
  - Highlight 3: Creator panic "जाऊंगा तो भून देंगे!" (`VID20261116090038.mp4` ss 22.8, 2.5s) + `what`.
- **Clean Face Intro Hook:**
  - 4.2s clean smiling face hook from `VID20261116085600.mp4` cut strictly before chin scratch, with dedicated mission voiceover (`p2_face_mission.wav`).
- **100% Live Audio Uncut for Standoff Drama:**
  - Zero synthetic TTS covering live characters. Pure boosted live audio at **145%** across all dialogue moments (*"कुत्तों से लड़ाई"*, *"डर लग रहा है"*, *"जाऊंगा तो भून देंगे"*, *"नामर्द डॉगी"*).
- **Dynamic 3D Like Icon Pop-up & Bell Chime:**
  - Back-camera road ride POV with dynamic transparent 3D Like Icon (`USER_LIKE_ICON`) popping up at `t >= 2.8s`, simultaneous with `bell_ding.wav` 🔔 notification chime.
- **Meme SFX Gap Timing:**
  - All meme SFX strictly placed in empty pauses after punchlines, never overlapping speech.

## 15. Vlog Episodic Progression (Advancing Story Beyond Part 1)
- **Strict Episodic Boundary:**
  - Part 1 finishes at the tea stall and morning swag (`VID20261116091331.mp4`).
  - Part 2 must strictly cover the subsequent chapter starting after `09:13:31`:
    - Entering the dense forest/orchard for rare Kaitha fruit hunt (`09:25:14` – `09:30:21`).
    - 100% Uncut Real Speech: *"100 गुम्मा मारे फिर भी नहीं आया"*, *"हाथ बोल गए हिलाते-हिलाते"*, *"वाह गिरा बे गिरा!"*.
    - Reaching the sugarcane field, cutting, peeling, and eating fresh sugarcane (`09:41:45` – `09:44:55`).
- **Zero Narrative Duplication:**
  - Never re-use major story arcs or scenes in Part 2 that were already concluded in Part 1.

## 16. Dual Killer Highlights & Absolute SFX Speech Isolation
- **Dual Killer Opening Teasers:**
  - Exactly 2 high-energy teaser clips:
    - Highlight 1: "100 गुम्मा मारे फिर भी नहीं आया! 🪨" (`VID20261116093021.mp4` ss 44.0, dur: 2.5s) + `vine_boom`.
    - Highlight 2: Kaitha Ground Slam (`VID20261116093021.mp4` ss 251.0, dur: 2.5s) + `omg`.
  - Zero boring or static clips in the opening teasers.
- **Zero SFX Over Dialogue or Voiceover:**
  - SFX must NEVER overlap spoken dialogue or AI voiceover ("awaj daab jati h").
  - Scenes with continuous speech must have `sfx: None`.

## 17. Ground Fruit Slamming & Sugarcane Faint Speech Replacement
- **Exact Ground Slam Timestamp (249s):**
  - In `VID20261116093021.mp4`, the authentic physical ground smash occurs at `ss: 249.0` to `255.5` with dialogue *"पूरा पटक दिया फिर भी नहीं फूटा!"* at 145% audio volume.
- **Sugarcane Faint Speech Voiceover Replacement:**
  - In `VID20261116094145.mp4`, the creator's faint outdoor dialogue is replaced with high-energy AI voiceover (`p2_sugarcane_entry.wav`) at 140% volume, while background audio is ducked to 25%.
- **Transition Audio Pop Elimination:**
  - Master audio concatenated with clean continuous AAC re-encoding (`-c:v copy -c:a aac -b:a 192k`) and segment microfades (0.02s) to ensure zero clicks/pops at scene cuts.

## 18. Expletive Censor Beeping, Nature Trek Opening & Village Hospitality
- **Automated Censor Beep for Expletives:**
  - Any raw expletive / gaali (e.g. in `VID20261116092751.mp4` around 23.8s) must be muted and masked with a standard 1000Hz sine wave tone (`sine=frequency=1000:duration=0.6`) at 120% volume.
  - Never allow raw foul language to reach final broadcast master while preserving the surrounding comedic dialogue intact.
- **Story Start After Highlights:**
  - Following the dual highlights, start the story with `VID20261116092514.mp4` at `ss: 20.0s` showing the boys walking and talking about the nature/jungle tour.
- **Victory Fruit Display:**
  - Include `VID20261116093642.mp4` showing the 2 earned Kaitha fruits with victory voiceover (`p2_victory_2kaitha.wav`).
- **Village Sugarcane Hospitality:**
  - Represent village hospitality authentically:
    1. Show the boys approaching the field (`VID20261116094145.mp4`) with hospitality narration (`p2_sugarcane_hospitality.wav`).
    2. Show the village farmers working and warmly calling them over to guide and gift sweet sugarcane (`VID20261116094212.mp4`) with creator's real voice at 145%.
    3. Show harvesting, peeling, and chewing fresh sugarcane (`VID20261116094455.mp4`) with authentic sound.

## 19. Highlight 2 Victory Reveal & 5-Second Mark Mission Narration
- **Highlight 2 Teaser (2.5s to 5.0s):**
  - Highlight 2 must show the 2 Kaitha fruits found (`VID20261116093642.mp4` ss 1.0, dur: 2.5s) with `omg` SFX as the ultimate payoff teaser hook.
- **5-Second Mark Mission Statement & Punchy 8s Cut:**
  - At exactly 5.0s (following the two 2.5s highlights), Scene 1 (`VID20261116092514.mp4` ss 20.0s) must feature the mission voiceover (`p2_story_start_mission.wav`: *"आज हम लोग जा रहे हैं जंगल में देसी कैथा की तलाश में!"*) trimmed strictly to 3.3s so the clip cuts right at the 8-second mark (`8.3s`) without any trailing dead air or empty walking ("8 sec ke baad khali h wahi se trim krdo").

## 20. Strict Single Master Video Export Rule
- **Exactly 1 Video Output File Per Episode:**
  - Never generate or duplicate multiple files for the same part (e.g. do NOT create both `_KUTTE_SE_MAHAYUDH.mp4` and `_JUNGLE_KAITHA_HUNT.mp4`).
  - Always export and provide exactly ONE single master video file to the user and gallery: "aur hamesha 1 video deni h, do nahi".

## 21. Audio Noise Reduction, Anti-Clipping Limiter & Clean TTS
- **Outdoor Raw Audio Denoising:**
  - Boosted raw outdoor footage must always pass through a bandpass and FFT denoiser:
    `highpass=f=80,lowpass=f=11000,afftdn=nr=12:nf=-30`
    This cuts low-frequency wind rumble (<80Hz) and high-frequency camera mic hiss (>11kHz) while preserving vocal clarity.
- **Master Audio Peak Limiter (Zero Digital Clipping):**
  - All multi-track mixes (raw audio + TTS + SFX + BGM) must pass through a lookahead peak limiter with auto-level disabled:
    `alimiter=limit=0.90:level=false:attack=5:release=50`
    This strictly caps audio peaks below -0.9 dBFS, totally eliminating harsh digital clipping, buzzing, fuzz, and crackle.
- **Clean Gemini TTS RIFF Decoding:**
  - Gemini TTS audio responses are RIFF WAVE formatted; never decode with `-f s16le` (which corrupts the first 44 bytes into a loud static burst). Always let FFmpeg parse the RIFF header natively.
- **Pleasant Censor Tone Volume:**
  - 1000Hz censor beep must be mixed at `volume=0.65` (never 1.20) to prevent piercing high-frequency screeching.

## 22. Sugarcane Sequence: Breaking Stalks & Full Uncut Eating Dialogue
- **Sugarcane Breaking Scene:**
  - In the village sugarcane chapter, always include the physical breaking/harvesting of sugarcane from the ground (`VID20261116094345.mp4` ss 5.0, dur 8.5s) featuring authentic witty banter (*"परमिशन ले ली है भाई पीएम से... ये वाला पेड़ा छोड़ दीजिए... हमें दे यार!"*).
- **Sugarcane Eating & Praise Dialogue Uncut:**
  - Never prematurely cut the sugarcane eating clip (`VID20261116094455.mp4`). Keep the full dialogue through 13.8s: *"गाँव का गन्ना है भाई, शहर का नहीं जो दवाई मिलाई जाएगी... जो एक बार चूसेगा, चूसते ही रह जाएगा!"* at 145% boosted volume.

## 23. Mandatory Voiceover for Silent Scenes & Dead Air Elimination
- **Automatic Voiceover in Silent Scenes (Zero Mute Footage):**
  - Whenever a scene or footage section lacks natural dialogue/speech ("jaha clip m voice na ho waha voice over daal diya karo"), NEVER leave it silent or with only background ambience.
  - Automatically script and insert a witty, conversational, or funny AI voiceover (or meme sound effect hook) to keep narrative momentum and viewer retention at maximum.
- **Strict 45-Second Dead Air Trim:**
  - In `VID20261116093021.mp4` (ss 249.0), cut strictly at 2.7s duration (ending exactly at the 45-second mark) as soon as *"पैसे से पैसा बनाता वो लोग, हम लोग कैथे से कैथा बना रहे हैं"* finishes, trimming away the trailing empty pause ("45 sec ke baad khali h kat krdo").
- **1 Min 12 Sec Funny Voiceover:**
  - In the sugarcane transition (`VID20261116094212.mp4` ss 6.8, dur 5.0s), always include the funny voiceover `p2_sugarcane_funny.wav` (*"फ्री का मीठा गन्ना देखकर गोलू भाई के मुँह में पानी आ गया, बोले—चल भाई, आज दबाके गन्ना चूसेंगे!"*).

## 24. Continuous 1:10 to 1:28 Sugarcane Funny Voiceover Arc
- **Seamless 1:10 - 1:28 Narrative Voiceover Coverage:**
  - From 1 min 10 sec to 1 min 28 sec, maintain continuous funny AI voiceover across entering the field, breaking stalks, and peeling sugarcane with teeth:
    1. `p2_sugarcane_funny_1.wav` (Scene 10B): *"फ्री के गन्ने का ऑफर मिलते ही हमारे कदम ऐसे भागे, जैसे बचपन में चोरी की बेर खाने भागे थे!"*
    2. `p2_sugarcane_funny_2.wav` (Scene 11): *"और खेत में घुसते ही गोलू भाई बोले—परमिशन सीधे पीएम से ले ली है भाई, आज जो सबसे मोटा गन्ना है वही तोड़ेंगे!"*
    3. `p2_sugarcane_funny_3.wav` (Scene 12A): *"और फिर शुरू हुआ देसी जुगाड़—दांतों से छिलका उतारा और ताज़ा रस का असली मज़ा!"*
  - At exactly 1:28 (Scene 12B), the funny voiceover finishes and the creator's live speech takes over at 145%: *"गाँव का गन्ना है भाई, शहर का नहीं जो दवाई मिलाई जाएगी... जो एक बार चूसेगा, चूसते ही रह जाएगा!"*

## 25. Faint Speech Volume Boosting & Clean Noise Gating Rule
- **Universal Low-Voice Boost (CRITICAL):**
  - Whenever natural speech in any footage clip is low, quiet, muffled, or faint (`mean_volume < -20.0 dBFS` or user notes low voice, e.g. Scene 2 `VID20261116092751.mp4` ss 15.0s dur 11.0s at ~8s mark):
    - **Boost Raw Dialogue Volume:** Raise `orig_vol` from standard `1.45` up to **2.0x – 2.3x** (`orig_vol: 2.20` or `volume=2.20`) to match the loud energy of action scenes.
    - **Active High-Intensity Noise Gating:** Automatically ramp up FFT noise suppression to `afftdn=nr=15:nf=-30` (paired with `highpass=f=80,lowpass=f=11000`) so boosting the gain does NOT amplify mic hiss, camera hum, or outdoor wind rumble.
    - **Peak Limiter Safeguard:** Always mix through `alimiter=limit=0.90:level=false:attack=5:release=50` to safeguard against sudden transient spikes (stone hits, laughter), ensuring clean, crisp vocals with **ZERO digital clipping**.

## 26. 34-Second Victory Entry Meme SFX Placement Rule
- **Happy Entry Sound Effect at ~34s Mark:**
  - In Scene 4 (`VID20261116093021.mp4` ss 102.5s, dur 7.5s, master 27.8s – 35.3s) where the fruit crashes down and the creator enters happily beaming with victory ("34 sec pr jo main khush hoke aata hu"):
  - Insert celebratory meme sound effect `wow` (or `hehe_boy`) at `sfx_delay: 6.0s` (triggering at master ~33.8s - 34.0s) strictly in the silent gap before the next spoken phrase.
  - Duration of `wow.wav` (1.50s) perfectly fills the end of Scene 4 without overriding or drowning live speech.

## 27. Part 3 "शाम का सफर" Production & Narrative Continuation Rule
- **Narrative Continuity from Part 2:**
  - Part 3 continues immediately after the morning Kaitha hunt and sugarcane sequence (teased in Part 2 as *"पार्ट 3 में देखो शाम का सफर! 🔥"*).
  - Highlights: Opening double-teaser with iconic *"बड़े-बड़े टेंडर लेते हैं"* punchline (`VID20261116221112.mp4`) + scooter evening breeze ride (`VID20261116174817.mp4`).
  - Chapters: Mama Ji's house departure (`p4_mama_safari`), home arrival courtyard, pet parrot "Mitthu Beta... Bolo Radhe Radhe!" (`VID20261116151206.mp4` with `orig_vol: 2.20` boost and `hehe_boy` SFX in silent gap), street food Chowmein Burger & hot roll review at 145%, mid-video 3D Like popup, Sunny & Anuj reunion, scenic evening scooter ride, and the full uncut *"बड़े-बड़े टेंडर लेते हैं"* comedy climax with `wow` SFX.
  - Exactly 1 master output file: `VLOG_PART3_SHAM_KA_SAFAR.mp4`.

## 28. Comprehensive Evening-to-Night Master Vlog (Anuj Bhai, Chowmein Narrative & Feast Climax)
- **Character Name Standardization (CRITICAL):**
  - Always refer to the brother/friend as **"अनुज भाई" (Anuj Bhai)**, NEVER "नन्दू भाई" (Nandu Bhai). "nandu bhai ki jaga anuj bhai bolna h".
  - This applies to all subtitles, lower-third overlays, and AI voiceover scripts.
- **Camera Lens Wipe Cutout Rule:**
  - In `VID20261116171906.mp4`, the creator wipes the camera lens with his shirt/cloth between `0.0s` and `4.5s`.
  - **MANDATORY TRIM:** Start clip playback strictly at `ss: 4.8s` where the frame is clean, clear, and the dialogue begins: *"आ गया भाई रोल खाके, मजा आ गया... सन्नी भैया आ चुके हैं हमारे!"*. Never show the camera wipe.
- **Full Chowmein & Street Food Story Arc:**
  - **Chowmein Explanation:** Preserve the creator's full live dialogue from `VID20261116165324.mp4` (11.5s): *"गाइस, अभी चोमीन पैक करवाए हैं। अभी एग रोल बनवाएंगे स्पेशल। यहां थोड़ा उल्टा नियम है। बर्गर में यहां चोमीन पड़ती है, रोल में कुछ नहीं..."* at 145% volume.
  - **Carrying Packed Chowmein:** Follow with `VID20261116165353.mp4` (5.5s) showing the packed polybag (*"हैलो भाई, चोमीन मैं लेकर आया हूँ, अलग से पैक करा के, अभी एग रोल बनवाएंगे!"*).
  - **Live Tawa Roll Preparation:** Show the live cooking at the stall (`VID20261116165547.mp4` / `165855`): auntie/cook frying roti on tawa and preparing fresh hot rolls.
  - **Tasting & Review:** Show eating the hot rolls (`VID20261116170535.mp4`): *"रोल कैसा है भैया? एकदम बढ़िया!"*.
- **Night Feast Cooking & Dining Climax:**
  - **Cooking Preparation Arc:** Show cooking in the pressure cooker on the gas stove:
    1. Sizzling mustard oil, dry red chili & bay leaves (`VID20261116220011.mp4`).
    2. Sautéing onions & the secret masala explanation (`VID20261116220930.mp4`).
    3. Putting fresh meat pieces into the cooker (`VID20261116221438.mp4`).
    4. Whistling cooker and Anuj Bhai kneading dough for rotis (`VID20261116224239.mp4`).
  - **Comedy Tender Climax:** Full uncut delivery of Sunny's dialogue (`VID20261116221112.mp4`): *"बड़े-बड़े टेंडर लेते हैं भाई, जहाँ लोग पीछे हटते हैं, वहाँ हम आगे खड़े होते हैं!"* with `wow` meme SFX in empty gap.
  - **Dinner Dining Plate:** Full uncut feast moment (`VID20261116232244.mp4`): plate of rice, rotis, salad, and rich gravy with final call-to-action to like and subscribe.
- **Zero Meme SFX Over Speech:**
  - Meme SFX must NEVER overlap spoken dialogue or AI voiceover narration.

## 29. Single Parrot Talking Highlight Hook, Speech-Safe SFX & Vocal Clarity Architecture
- **Single Opening Highlight (Parrot Talking Hook):**
  - Opening teaser hook must strictly feature the talking pet parrot moment (`VID20261116151206.mp4` ss: 0.0, dur: 2.8s: *"मिट्ठू बेटा... बोलो राधे-राधे! 🦜"*): "suru m higlight bus parrot bolne wala rakho".
  - Do NOT play meme sound effects over opening highlight speech (`sfx: None`). Let the spoken dialogue and parrot response sound 100% natural and clean.
- **Absolute Speech Isolation for Meme SFX:**
  - Never trigger sound effects at `0.0s` or while character dialogue / AI voiceover is actively speaking ("jo bol rha h uske upar aagya meme sound effect").
  - If a scene contains dialogue throughout, SFX must be omitted (`sfx: None`) or placed strictly in verified silent pauses after words finish.
- **Streamlined Chicken Chapter (Making & Eating Only):**
  - Do not include dragging prep clips (oil/chili waiting, dough kneading). Keep the chicken narrative punchy and delicious ("chicken wale m banate hua khate hus dekhna h bus"):
    1. Active cooking & bhunai in pressure cooker (`VID20261116221438.mp4`).
    2. Sunny's iconic comedy climax: *"बड़े-बड़े टेंडर लेते हैं भाई!"* (`VID20261116221112.mp4`) with `wow` SFX at 5.5s after speech finishes.
    3. Eating feast plate with rice, rotis, and rich gravy (`VID20261116232244.mp4`).
- **Comprehensive Voiceover Fill & Dynamic Audio Ducking:**
  - Add conversational, witty AI voiceovers across intermediate progression beats to fill narrative flow ("voice over dalo jaga jaga full fill kro").
  - **Dynamic Audio Ducking (CRITICAL):**
    - Raw clip audio must duck to `0.20` (20%) **ONLY** while AI voiceover is speaking (`between(t, 0, tts_dur)`).
    - As soon as the voiceover completes, raw clip volume must **instantly spring back to 145%** (`orig_vol: 1.45`), ensuring the creator's live speech is loud, clear, and never suppressed.
- **Studio-Grade Vocal Clarity DSP Chain:**
  - Apply professional speech EQ and dynamic control to eliminate muffled, boxy, or watery audio:
    - Highpass filter: `highpass=f=100` (cuts outdoor rumble, wind pops, camera handling thumps).
    - Low-mid boxiness cut: `equalizer=f=350:t=q:w=1.2:g=-3.0` (removes hollow, muffled room tone).
    - Vocal presence boost: `equalizer=f=3200:t=q:w=1.2:g=4.0` (makes spoken words crisp and articulate).
    - High-end air: `equalizer=f=7000:t=q:w=1.5:g=2.5` (restores treble sparkle).
    - Light FFT denoising: `afftdn=nr=7:nf=-25` (transparent background cleanup without flanging).
    - Dynamic compressor: `compand=attacks=0.02:decays=0.2:points=-60/-60|-30/-15|0/-1` (smooths speech dynamics).
    - Lookahead peak limiter: `alimiter=limit=0.90:level=false:attack=5:release=50` (guarantees zero digital clipping).
## 30. High-Retention Fast-Paced Pacing, Dialogue-Tail Cuts & Outro CTA Standard
- **Dialogue-Tail Cuts (Zero Empty Hangover):**
  - Always cut the scene immediately after character dialogue ends ("seen m meri baat khatm hone pr kat kra kro koashi kro jaldi jaldi seen change ho boring na lage").
  - Never allow trailing dead air, motionless pauses, or empty camera time after words finish. Fast scene changes boost viral retention and keep viewers engaged.
- **Strict Chronological Scene Progression (No Duplicate Re-entries):**
  - Never show a location re-entry or duplicate walk (e.g. courtyard walk followed by standing outside door).
  - Sequence must flow logically: Departure -> Road arrival outside -> Single home entrance & greeting -> Indoor moments (pet parrot) -> Evening market food -> Friends meet & night feast.
- **Mid-Vlog Voiceover & Uncut Creator Explanation:**
  - Transition voiceover after meeting family: *"मम्मी-पापा से मिलने के बाद, शाम को हम निकल पड़े बाज़ार कुछ चटपटा देसी नाश्ता करने!"*
  - Creator's full food/chowmein explanation must play 100% uncut without overlapping voiceover ("phir m boluga wo pura bolnedo").
- **Funny, Engaging Voiceover Delivery:**
  - Voiceovers must have humorous, lively, energetic Desi conversational punch ("voice over funny way m dalo interested lage logo ko").
- **Mandatory Outro CTA:**
  - Every vlog ending must feature the exact closing CTA: *"अगर वीडियो पसंद आई हो तो ऐसे ही और देसी व्लॉग्स देखने के लिए लाइक और सब्सक्राइब ज़रूर करें, और वीडियो कैसी लगी कमेंट में ज़रूर बताएं!"*
## 31. Complete Parrot Vocalization, Mother Resting Spotlight, Horn Noise Suppression & Chicken Arc
- **Complete Parrot Dialogue (No Pre-Speech Cuts):**
  - In parrot scenes, character calls ("मिट्ठू बेटा... बोलो राधे-राधे!") at 0-2.5s, but the pet parrot vocalizes back between 3.5s and 6.0s.
  - Scene duration MUST be at least 6.2s to fully show and hear the talking parrot on camera ("parot bolte hua dekhna h, aapne cut kar diya").
- **Mother Resting Emotional Beat:**
  - After arriving home and greeting, always show the mother resting in the room with warm voiceover: *"घर के अंदर जाके देखा तो मम्मी आराम कर रही थीं... सफर की थकान के बाद माँ का चेहरा देखकर सारा सुकून मिल गया!"* ("main seen mummy ko ni dekhaya dekho mummy ko aram kr rhi aise bol kr voice over dal kr").
- **Traffic Horn Noise Suppression:**
  - For outdoor and road clips, suppress piercing bike/car horns using  with  ("bacakgorund gadi ke horn noice aarhe h clean ni kra kro pls").
- **Complete Chicken Cooking Narrative Arc:**
  - Do NOT jump directly into Sunny's tender comedy line ("chickan banate time suru m kat krdiya chota mota se aaya h, us se pehele bhi tha wo kat krdiya").
  - Always show the cooking beginning first (mustard oil, whole spices, cooker sizzle in 220011), THEN Sunny's tender punchline (221112), THEN adding fresh meat/chicken bhunai (221438), and finally the grand dining feast plate (232244).
## 32. Natural 1.0x Voiceover Pace, Zero Post-VO Noise Leak & Mother Sleeping Spotlight
- **Natural 1.0x Voiceover Tempo (NO Chipmunk / Fast Rush):**
  - AI voiceovers must strictly speak at 1.0x natural human conversational tempo ("voice over fast ho gya").
  - Never apply heavy  acceleration (e.g. 1.25x-1.45x) that distorts voice naturalness or makes it sound rushed/robotic.
- **Zero Post-VO Noise Leak Architecture:**
  - For purely narrated / B-roll scenes where characters do NOT speak (e.g. car departure, mother sleeping, roll stall cooking, chicken oil), raw audio volume must remain at quiet ambient level ( to ) throughout the entire scene ("voice over ke baad leek ho rha h").
  - Never allow raw audio to surge to 1.45 after voiceover ends on B-roll clips, which causes ambient hiss/rumble to abruptly burst in.
  - Only scenes with active character speech may rise to 1.45 ().
- **Noise Floor Protection (Clean Audio Without Hiss):**
  - Use  with  so background noise floor is never artificially amplified by dynamic expansion.
- **Mother Sleeping Scene Standard:**
  - Feature the dedicated bedroom clip showing the mother sleeping peacefully in bed ( ss: 24.0, dur: 6.5s) with gentle, warm 1.0x voiceover: *"घर पहुँच कर देखा तो मम्मी आराम से सो रही हैं... माँ को देखकर दिल को सुकून मिल गया।"* ("aur mummy so rhi h ek clip m wo dalo add kro").

## 33. Seamless Transition Architecture & Distortion-Free Studio Voice Standard
- **Continuous Master BGM Timeline (Zero Restart Pops / Glitches):**
  - Background music (BGM) must NEVER be mixed into individual video segments with restarting timestamps.
  - Slicing and restarting BGM at every scene cut causes the track to snap back to 0:00 every few seconds, sounding like an audible noise pop, thump, or music glitch at every scene change ("seen chang hone pr").
  - BGM must be applied as a single, uninterrupted, continuous audio layer across the entire master video from start to finish, with a smooth fade-out at the video outro.
- **Lossless PCM Dialog Concatenation (Zero AAC Boundary Discontinuities):**
  - Render segment dialogue, TTS, and SFX as lossless 44.1kHz 16-bit PCM WAV tracks with 5ms micro-fades (`afade=t=in:ss=0:d=0.005,afade=t=out:st=target_dur-0.005:d=0.005`).
  - Concatenate dialogue tracks directly as uncompressed PCM WAV before mixing with the continuous BGM layer. This completely eliminates AAC priming delay gaps (1024 samples = 23ms) and sample-level transient clicks at scene boundaries.
- **Distortion-Free TTS Voice Level (Zero Overdrive Clipping):**
  - Gemini TTS voice files already reach full-scale 0.0 dBFS. Multiplying by 1.40x pushed audio to +2.9 dBFS into harsh digital clipping overdrive, causing limiter crunch and raspy distortion on speech ("voice sa noise").
  - Set `tts_vol = 0.90` (or peak-normalize to -1.0 dBFS) so AI narration never clips, maintaining clean, natural studio warmth.
  - Apply gentle de-essing (`equalizer=f=6500:t=q:w=1.5:g=-2.5`) to soften sibilant consonants.
- **Clean Raw Vocal DSP (No Noise Floor Pumping):**
  - Never apply upward compression to ambient noise floors (avoid `-40/-35` boosts). Keep quiet audio 1:1 flat below -50dB: `compand=attacks=0.03:decays=0.15:points=-80/-80|-50/-50|-30/-24|-10/-8|0/-1.5`.
  - Remove harsh treble boosts (`3200Hz`, `7000Hz`). Use low-pass filter at 7500Hz and stationary noise reduction (`afftdn=nr=10:nf=-35`) so room hiss/wind is clean and silent.

## 34. YouTube Ultra-HQ Export, Contrast Adaptive Sharpening & Visual Adjustment Standard
- **Anti-Compression Master Bitrate (Zero Pixel Tearing on YouTube Upload):**
  - When exporting for YouTube Shorts / Reels, never use low bitrates like 8 Mbps or CRF 20 ("upload krne pr fatti h video").
  - YouTube aggressively recompresses uploaded files; if the input master is already compressed at 8 Mbps, YouTube's transcoder degrades it into blocky pixel soup.
  - Always export using `-crf 15`, `-maxrate 26M`, `-bufsize 40M` at 30fps CFR BT.709 High Profile Level 4.2. This produces a 20–25 Mbps broadcast-grade master stream that forces YouTube to allocate its premium VP9/AV01 high-bitrate encoding tier.
- **Contrast Adaptive Sharpening (AMD FidelityFX `cas`):**
  - Apply `cas=strength=0.45` to every scene. Unlike crude unsharp filters that create ringing and halos around high-contrast edges, CAS dynamically adapts sharpening based on local gradient, pulling out crisp facial expressions, food textures, and fine details.
- **Cinematic Visual Grade & Color Adjustment:**
  - Apply `eq=contrast=1.06:brightness=0.01:saturation=1.12` with Lanczos scaling (`scale=1080:1920:flags=lanczos:force_original_aspect_ratio=increase,crop=1080:1920`).
  - This lifts dull smartphone flat colors into vibrant, rich, appetizing tones (rich curry red, golden fried rolls, lush village foliage, clean skin tones) with deep punchy contrast.

## 35. Vlog Part 4 ('शाम का सुहाना सफर और देसी चिकन पार्टी') Narrative Architecture & Anti-Duplication Standard
- **Zero Redundant Narrative Overlap:**
  - Part 4 strictly advances the chronological timeline: Evening golden hour scooty ride through village fields -> Gas stove & pressure cooker setup -> Mustard oil, dry red chili & bay leaf tadka -> Fresh garlic, ginger & green chili sauté -> Golden sliced onion bhunai -> Sunny's secret spice formula & salt with live speech -> Mid-video 3D like popup & bell chime -> Comedy climax ('बड़े-बड़े टेंडर लेते हैं भाई!' with `wow` SFX at 5.5s) -> Chicken addition & sizzling bhunai -> Boiling gravy & Anuj bhai kneading soft roti dough -> Plated dining feast with hot rotis, rice & rich gravy -> Mandatory outro CTA.
  - Never repeat scenes already shown in Part 3 (such as Mama's house exit, courtyard entrance, parrot, or market egg roll stall).
- **Naming Rule Absolute Enforcement:**
  - Strictly use 'अनुज भाई' (Anuj Bhai) and 'सन्नी भैया' (Sunny Bhaiya). All traces of 'नन्दू' are permanently removed.
- **Master Export Verification:**
  - Exported to `/storage/emulated/0/DCIM/Camera/VLOG_PART4_VILLAGE_EVENING_MASTI.mp4`.
  - Duration: 85.10s, Bitrate: 28.35 Mbps, EBU R128 Loudness: -16.5 LUFS, Resolution: 1080x1920 30fps CFR BT.709.

## 36. Zero SFX Speech Overlap, Granular Step-by-Step Cooking Arc & Live Voice Boost Standard
- **Absolute Rule: Zero SFX Over Spoken Words:**
  - Never allow any meme sound effect (SFX) to hit while character dialogue or AI voiceover is speaking ('voice ke beat m meme souund effcet kyu dal dete ho ek jaga m bol rha waha dal diya baat puri hone do ya khali jaga dalo').
  - All speech and punchlines must play completely to the end.
  - SFX is strictly permitted **ONLY** in verified empty pauses (`khali jagah`), e.g. after speech ends with at least 0.2s padding, and set at gentle ambient volume (`sfx_vol: 0.25 - 0.30`).
  - In key comedic punchlines (such as Sunny's Tender dialogue), SFX must NOT obscure speech.
- **Granular Step-by-Step Recipe Continuity:**
  - Cooking scenes must never skip intermediate steps ('recipi m bahut chiz missing m seen clio sab dal step by step dalte hua ek ek chiz bari bari').
  - Mandatory 12-step sequence:
    1. सरसों का तेल व गैस चूल्हा (Mustard oil in cooker on gas stove)
    2. तेजपत्ता व साबुत लाल मिर्च तड़का (Bay leaves & dry red chili)
    3. लहसुन, अदरक व हरी मिर्च (Fresh garlic, ginger & green chili)
    4. बारीक कटी प्याज की भुनाई (Sliced onions sautéed till golden)
    5. कटे टमाटर व पिसे मसाले (Chopped tomatoes, turmeric, coriander, chili, chicken masala)
    6. सीक्रेट मसाला व नमक भुनाई (Salt & spice paste roasting)
    7. ताज़ा चिकन पीसेस कुकर में डालना (Fresh chicken pieces added to cooker)
    8. तेज़ आंच पर चिकन भुनाई (High-flame chicken sizzle & bhunai)
    9. सन्नी भैया का टेंडर डायलॉग (Sunny Tender comedic punchline)
    10. पानी डालना व कुकर की सीटी (Water added, simmering gravy, pressure cooker whistle)
    11. अनुज भाई का आटा गूंथना (Anuj Bhai kneading roti dough in steel thali)
    12. तैयार चिकन तरी, परोसना व दावत (Ready chicken curry opened, hot rotis, plated feast & taste review)
- **Live Voice Amplification & Presence DSP:**
  - Where the creator's voice is soft/quiet, boost raw audio with `orig_vol: 2.2 - 2.5` ('jaha meri awaj dhere h tez kro').
  - Apply presence EQ `equalizer=f=3000:t=q:w=1.2:g=4.0` and upward speech compander `compand=attacks=0.03:decays=0.15:points=-75/-75|-45/-22|-20/-9|0/-1.5` so soft speech is brought forward to crisp, clear, audible levels without digital clipping.

## 37. Complete Raw Audio Muting on Voiceover, Cooked Food Hook & Natural Comic Narration Standard
- **100% Clip Muting on AI Voiceover (`volume=0.0`):**
  - Whenever AI voiceover speaks over a video clip, the raw clip audio must be **COMPLETELY MUTED** (`volume=0.0`) ('meri awaj bhi aarhi voice bhi chl rha h voice over clip mute ho jai').
  - Never allow low ambient volume (such as 0.18 or 0.10) to let background murmurs, whispers, or off-camera creator talk bleed through under the voiceover.
  - The voiceover must sit cleanly and crisply on top of the continuous background music (BGM) bed only.
  - On scenes with active live speech (where characters speak on camera), there is NO voiceover, and live speech is boosted to `orig_vol: 2.4 - 2.5`.
- **Cooked Food Visual Opening Hook ('bana hua chicken dekho highlight m'):**
  - For cooking/recipe vlogs, the opening 2.5s highlight hook MUST feature the finished, mouth-watering, delicious cooked dish (e.g. cooked chicken curry and plated food from `VID20261116232244.mp4`).
  - Pair with a punchy 'WOW!' meme SFX (`sfx_vol: 0.40`) at 0.2s to immediately hook viewer appetite and retention.
- **Natural, Witty, Brotherly Desi Hindi Narration (No Boring Manuals):**
  - Voiceovers must never sound like a boring recipe list ('ab dalege ise ye wo aise boring na lge').
  - Script must be lively, funny, story-driven Desi Hindi with brotherly banter, witty metaphors ('दिमाग में सिर्फ एक ही मिशन—आज रात की तगड़ी मुर्गा पार्टी!', 'मसाले की रजाई ओढ़ा दी', 'पड़ोसियों के पेट में चूहे कूदने लगे', 'पहलवान की तरह आटा गूंथना').
- **Comedic Meme Timing ('meme m wao sound effect dalo'):**
  - Sunny's iconic comedy punchline (*'बड़े-बड़े टेंडर लेते हैं भाई!'*) plays completely without interruption (0.25s to 6.65s), followed by the 'WOW!' meme SFX in the verified empty pause at 6.7s.

## 38. Strict Chronological Cooking Order & Parrot-to-Market Narrative Arc
- **Zero Sequence Inversion in Cooking ('aise seriyal waise lagao yr clip dekh kr'):**
  - Cooking scenes MUST follow the exact real-world chronological preparation order without ever jumping back and forth:
    1. Mustard oil & khada masala in cooker ()
    2. Garlic, ginger & green chili sizzling tadka ()
    3. Sautéing sliced onions till pink/golden ()
    4. Tomatoes & spices (haldi, dhaniya, chicken masala) ( ss 20.0)
    5. Sunny's live masala formula dialogue ( ss 2.0)
    6. **Sunny Tender Comedy Dialogue & Masala Stirring ( ss 0.0):** MUST ALWAYS BE PLACED BEFORE CHICKEN IS DROPPED ('1 min 24 sec pr jo clip h masal bhune wali wo aage hone chaiye thi tho apne beach m lqga di'). In real life, Sunny is stirring the plain masala paste at 22:11:12 before chicken is added. Never place it after chicken bhunai!
    7. Mid-video 3D Like CTA ( ss 28.0)
    8. Fresh raw chicken pieces dropped into cooker ( ss 0.0)
    9. High-flame sizzling chicken bhunai ( ss 45.0)
    10. Adding water & cooker whistle blowing steam ( ss 0.0)
    11. Anuj Bhai kneading soft roti dough in steel thali ( ss 15.0)
    12. Cooker opened, rich red curry & grand plated feast ( ss 0.0)
    13. Grand dining feast, live taste review & mandatory closing outro CTA ( ss 15.0)
- **Parrot Vocalization Opening & Market Chicken Delivery Bridge:**
  - Start the vlog with the pet parrot Mitthu speaking on camera (, 6.2s: 'मिट्ठू बेटा... बोलो राधे-राधे!') ('susu tota bolte h wo dekhao').
  - Connect into the cooking arc with evening cruising footage (, 10.2s) and dedicated VO (): *'तभी सन्नी भैया का कॉल आता है... वो मार्केट से ताज़ा चिकन लेकर आ चुके हैं! और अब शुरू करते हैं देसी चिकन बनाना... क्योंकि भाई, पेट का सवाल है!'* ('phir bolo sunny bhaiya ka call aata market se late h chickin aur suru krte h chikan banna pet ka h sawal h bhai').


## 39. Pro Upload Master Workflow Standard (2026 YouTube Shorts Algorithm Guide)
- **Core Algorithm Principle (Algorithm Matching vs Amateur Upload):**
  - Never treat Shorts uploading as an amateur dump ('open app -> upload -> add audio -> publish') ('How to upload YouTube shorts like a pro in 2026').
  - The 2026 YouTube Shorts algorithm tests every new Short with an initial **Seed Audience of 50 to 100 viewers**.
  - If your metadata (title, category, tags, cover) is wrong or misleading, irrelevant users swipe away in the first 2 seconds. A high Swipe-Away rate freezes impressions permanently at 0 or 50 views.
  - The viral threshold is **>70-80% Viewed (Swiped Away <20-30%)** and **Average Percentage Viewed (APV) >100%** (looping).
- **Pro Upload 11-Step Master SOP (YouTube App + Studio Workflow):**
  1. **Upload Entry Point:** Tap `+` icon in YouTube App -> Select **"Upload a Video"** (NEVER "Create a Short", even for <60s videos). This ensures high-bitrate ingestion and full metadata controls.
  2. **In-App Cover/Thumbnail Frame Selector (The Pencil Icon):**
     - ALWAYS click the Pencil icon on the top-left video preview in the YouTube mobile app.
     - Manually scrub the frame slider to lock onto the highest-curiosity visual hook (expressive face, appetizing food, dramatic suspense). Never let YouTube auto-pick a random blurry or closed-eye frame.
  3. **Title Crafting Standard:**
     - **Hook First:** Place the curiosity trigger or emotional shock in the first 30 characters.
     - **Character Limit:** Keep total title length between 45 and 65 characters (under 70 max) so it is never truncated on mobile screens.
     - **Emoji Rule:** Include exactly 1 or 2 high-contrast contextual emojis (e.g., 🤤🍗 or 😱 or 🤯) to capture visual attention.
     - **Three Hashtag Rule:** Append exactly 3 hashtags: `#Shorts`, `#viral`, and 1 niche-specific hashtag (e.g., `#minivlog`, `#food`, `#comedy`). Never spam 10+ hashtags in the title.
  4. **Initial Visibility Rule (Mandatory 30-60 Minute Unlisted Holding Period):**
     - **NEVER UPLOAD DIRECTLY AS PUBLIC.**
     - Always upload with Visibility set to **"Unlisted"**.
     - Leave the video in Unlisted status for at least **30 to 60 minutes**.
     - *Why:* This allows YouTube's servers to complete VP9/AV01 HD transcoding, audio loudness processing, Content ID/Copyright scans, and AI NLP category indexing. If published immediately, early seed viewers get served a blocky 360p stream without proper topic classification, spiking swipe-aways.
  5. **Audience & Age Restriction Settings:**
     - Always set **"No, it's not made for kids."** (Setting "Made for kids" disables comments, notifications, and personalized recommendations, killing algorithmic push).
     - Under Age Restriction (Advanced), select **"No, don't restrict my video to viewers over 18 only."**
  6. **Location Tagging Standard:**
     - **DO NOT** add specific city/local location tags on general viral Shorts/vlogs.
     - Local tags restrict algorithmic seed testing to hyper-local geofenced pools rather than national/global Hindi audiences.
  7. **Related Video Linkage (The 2026 Watch-Time Multiplier):**
     - Open YouTube Studio -> Edit Video -> Set **"Related video"**.
     - Link the highest-performing related video or previous part (e.g. Part 3 links to Part 2; Part 2 links to Part 1; or link to the full-length vlog/playlist).
     - This creates a continuous traffic loop and raises session watch time.
  8. **Remix Permissions:**
     - Keep **"Allow video and audio remixing"** set to **ON**. This allows viewers and creators to use your audio/clips, driving viral network effects.
  9. **Category Selection:**
     - Set the exact matching category in YouTube Studio: `People & Blogs` (22) for Daily Vlogs/Desi Life, or `Howto & Style` (26) for Cooking/Food. Never leave cooking under Tech or comedy under Gaming.
  10. **Tags Strategy:**
      - Set 15 to 20 focused tags: Video Title keywords, Channel Name (`artraw vibe`, `umesh rawat`), and 4-5 high-volume search queries. Never stuff 50+ irrelevant tags.
  11. **Go-Public & Launch Protocol:**
      - Once HD processing and checks are complete (green checkmark), switch Visibility from Unlisted to **Public** (or schedule for peak active hours: 7:00-8:30 AM morning or 5:30-7:00 PM evening).
      - Immediately after publishing, post a **Pinned Comment** with an engaging question and links to related videos to trigger initial viewer comments.

## 40. VidIQ Boosted Channel SEO Optimization Standard (Score 95+/100)
- **VidIQ Checklist Compliance for Every Video on Artraw Vibe:**
  - **Title SEO Score:** 45-65 characters, high curiosity gap, zero clickbait bait-and-switch, 1-2 emojis, 3 strategic hashtags.
  - **High-Density Search & Suggested Tags:** 15-20 tags combining channel brand (`artraw vibe`, `umesh rawat`), target search queries, competitor watch queries, and high-CTR topic terms.
  - **Rich Structured Description (500+ Chars):**
    - 2-sentence curiosity narrative hook.
    - Direct hyperlinks to Top 3-4 channel videos / binge-watching bridge.
    - Hyperlinks to official playlists (`PLHZphYQUJVEI` for Daily Vlogs, `PLOqiCzdpyCHw` for Cooking).
    - Engagement question prompting comments.
    - Subscribe Call-To-Action.
    - Relevant hashtags at the bottom.
  - **Cross-Video Traffic Bridges:** Older popular videos must feature links in their descriptions to the newest uploads, funneling evergreen views into fresh uploads.


## 41. YouTube Evergreen Search SEO, Keyword Mindset & Algorithmic Retention Architecture (2026 Master Standard)
- **Core Search SEO Philosophy (Evergreen Asset vs Temporary Spike):**
  - Notification and Browse spikes fade after 24–48 hours, but high-ranking YouTube Search videos function as **perpetual digital assets**, generating continuous daily views, subscribers, and revenue for months and years ('What is YouTube SEO? Complete 2026 Guide by Creator Guide / Yogi Yogendra').
  - Especially vital for new/growing channels: when you lack millions of subscribers for instant notification traffic, Search SEO captures high-intent viewers actively looking for answers.
- **The 5-Pillar Search SEO Engineering Workflow:**
  1. **Pillar 1: User-Intent Keyword Research (YouTube Auto-Suggest Engine):**
     - Never guess keywords blindly. Put yourself in the viewer's shoes.
     - Open YouTube in **Incognito Mode** and type the core topic phrase.
     - Extract the top 3 auto-suggestions provided by YouTube's real-time query engine.
     - Adopt a **Trilingual Keyword Matrix**: Target English, pure Hindi (Devanagari), and Hinglish (e.g. *Recipe* + *बनाने की विधि* + *Kaise banaye*).
  2. **Pillar 2: Hybrid Dual-Engine Title Architecture:**
     - Structure titles in two balanced halves using a pipe `|` or hyphen `-`:
       `[High-Volume Search Keyword] | [Curiosity / Emotional Hook Emoji] #Shorts`
     - Front-load the exact search keyword in the first 30 characters for the search indexer, while keeping the second half curiosity-driven for human clickability.
     - Total length must stay between 45 and 65 characters to avoid mobile ellipsis truncation.
  3. **Pillar 3: First 2-3 Lines Description Snippet Rule:**
     - The first 150–200 characters of the description appear as the search snippet in Google and YouTube mobile search results.
     - Naturally weave the primary and secondary search keywords into 2 complete, engaging sentences.
     - **Zero Keyword Stuffing:** Never dump 50 comma-separated keywords into the description; YouTube's spam algorithms flag this as 'Misleading Metadata' and suppress distribution.
     - Include structured timestamps/chapters for long videos, and 3-4 highly relevant hashtags at the bottom.
  4. **Pillar 4: Thumbnail as Conversion Engine (7–8%+ CTR Benchmark):**
     - SEO gets your video *ranked*; the thumbnail gets it *clicked*.
     - A #1 ranking video with a 2% CTR will be demoted by YouTube within days. A video with **7% to 8%+ CTR** signals to the algorithm that it is the "best matching answer" and gets locked permanently at the top.
     - Maintain bold, uncluttered text (max 3-4 words), bright contrast, and emotive facial reactions.
  5. **Pillar 5: Audience Retention & The 'Bounce' Trap (60–70%+ AVD):**
     - If SEO and thumbnail drive clicks, but viewers leave in the first 10 seconds (bounce), the algorithm flags the content as misleading/low-value and removes it from search results.
     - Deliver on the title promise immediately in the first 3–5 seconds without long intros.
     - Structure pacing with micro-hooks to maintain 60–70%+ retention.
- **Searchable Evergreen Topic Qualification:**
  - Before writing a script or producing a video, verify that real people are actively searching for that topic. No amount of SEO can rank a video on a topic with zero search volume.


## 42. Perfect Title, Description & Tags Packaging Standard (DecodingYT Framework)
- **The Hierarchy of Algorithmic Virality:**
  - Content Retention (AVD / APV) > Human Packaging CTR (Thumbnail + Title) > Description Search Indexing > Tags (<1% impact) ('How to Write PERFECT Title, Description, Tags for More Views' by DecodingYT).
  - Keywords alone will never make a video go viral. If human packaging (CTR) and content (Retention) are weak, search indexing will drop the video within days.
- **Title Crafting Engineering (Human Psychology > Search Bots):**
  - **The Under-60 Characters Constraint:** 75–80%+ of YouTube views happen on mobile, where titles truncate after ~60 characters. All master titles must remain under 60 characters so the full hook is readable at a glance.
  - **The Front-Loading Rule:** If a title exceeds 60 characters, front-load the most critical value phrase or curiosity trigger in the first 30–40 characters.
  - **Write for Humans, NOT Algorithms:** Never do keyword stuffing in the title (e.g. avoid `Title Description Tags Kaise Lagaye | How To Write SEO Titles 2026`). Write for emotional click desire (`How to Write PERFECT Title, Description, Tags for More Views`).
  - **Title-Thumbnail Harmony & Non-Repetition:** Never repeat the exact text from the thumbnail in the title. The thumbnail grabs attention (visual hook / question); the title delivers the context, payoff, and credibility.
  - **Power Word Implementation:** Incorporate exactly 1 or 2 strategic Power Words from the 4 buckets (Urgency: *STOP, NOW*; Authority: *PRO, PERFECT, ULTIMATE*; Curiosity: *SECRET, HIDDEN, TRUTH*; Emotional: *CRAZY, SHOCKING*). Use selective ALL CAPS on single power words for visual anchors.
- **Description Engineering (The True Home of SEO):**
  - The Description is where YouTube's AI crawlers and search indexers extract topic context.
  - **4-Section Description Template:**
    1. *Section 1 (First 2 Lines Snippet):* Concise 1–2 sentence summary with primary keyword for search engine snippets.
    2. *Section 2 (Narrative Context Block):* 3–4 conversational sentences weaving 5–6 long-tail semantic keywords naturally. Zero comma-separated spam lists (violates YouTube Deceptive Metadata policies).
    3. *Section 3 (Timestamps & Chapters):* Mandatory timestamps for long videos. YouTube AI directly surfaces chapters in conversational search.
    4. *Section 4 (Ecosystem Bridges & Hashtags):* Hyperlinks to top related vlogs, binge-watch playlists (`PLHZphYQUJVEI`, `PLOqiCzdpyCHw`), and a maximum of 3–4 hyper-relevant hashtags.
- **The 30-Second Tag Protocol:**
  - Since YouTube uses Multimodal AI and Automatic Speech Recognition (ASR) to read audio and video frames directly, tags account for <1% of discovery.
  - Do not waste more than 30 seconds on tags: copy core keywords from the description or use RapidTags, and move immediately to content and packaging.

## 43. Channel-Wide Multi-Session Synchronization & Broken Funnel Elimination Standard
- **Zero Broken Traffic Bridges on Re-Uploads:**
  - Whenever a video is re-uploaded (such as Part 3 being re-released as `LIfaRrGc1-E` and the older stalled instance `LEJtacgQk08` set to private), an automated channel audit MUST be executed immediately to update all inbound traffic bridges.
  - The channel's top viral videos (such as `cZnHAfe4Qwk` with 11.5K+ views) must have description headers and pinned comments updated to the live video instance.
  - Sequential series episodes (Part 1, Part 2) must bridge directly to the new live video.
  - All public playlists (`PLHZphYQUJVEI`, `PLOqiCzdpyCHw`) must purge the private instance and place the live video in proper sequence.
- **Deceptive Query Elimination:**
  - Descriptions must strictly follow the 4-Section Template with conversational sentences and natural keyword weaving. Never include raw auto-suggest query blocks (`🎯 Related Searches`) or comma-separated keyword spam.
- **Termux Google API IPv4 Networking Rule:**
  - Python scripts utilizing `google-api-python-client` / `httplib2` in Termux must patch `socket.getaddrinfo` to return only IPv4 (`socket.AF_INET`) addresses to prevent `[Errno 110] Connection timed out` caused by incomplete IPv6 mobile routes.


## 44. Gemini AI Studio Hindi TTS & Re-Timed Visual Short Rebuild Standard (Ramayan-Krishna 2026)
- **TTS Model Selection (Device-Proven):**
  - `gemini-3.8-flash-tts` → HTTP 503 / hangs indefinitely on this device. NEVER use for VO batches.
  - `gemini-3.8-flash-lite-tts` → responds but produces broken length (e.g. 24s audio for a 3.9s line — repeats/hallucinates). AVOID.
  - `gemini-2.5-flash-preview-tts` → STABLE, clean Hindi pacing, correct durations. THIS IS THE RELIABLE DEFAULT for Hindi VO.
  - Voice **Puck** = warm, mischievous, natural — ideal for playful mythological/comedy narration.
  - Voice direction goes INSIDE the `contents` prompt as a "You are a ... storyteller. <style>" persona + "Say this exactly in Hindi:", NOT in `systemInstruction` (TTS models reject systemInstruction with HTTP 400).
  - TTS returns raw PCM `audio/L16;rate=24000` inside `inlineData` — MUST wrap into a proper RIFF WAV (mono, 16-bit, 24000 Hz) before use.
- **Termux Networking for Audio APIs:**
  - Python `urllib.request.urlopen` HANGS on audio/binary Gemini responses on this device — use `curl -s --max-time 80 -o resp.json -w '%{http_code}'` subprocess instead.
  - Google TTS quota is aggressive (429 after ~8-10 lines on the primary key). Keep a fallback key (`GEMINI_API_KEY_2`) and rotate keys. Add 12s backoff + 4 retries per scene.
- **VO Track Assembly:**
  - Trim leading/trailing silence from each generated WAV with: `silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.02,areverse,silenceremove=... ,areverse,apad=pad_dur=0.05`.
  - Scene duration = vo_duration + 0.28s (60ms lead + 220ms tail). Concatenate VO at sample-accurate offsets with per-scene silence padding to exact frame boundaries.
  - Peak-normalize VO to ~-2.5 dBFS, de-ess `equalizer=f=6500:t=q:w=1.5:g=-2.0`, highpass 70 Hz, pan to stereo.
- **Visual Re-Timing Math (critical bug to avoid):**
  - When VO is longer than the source scene: slow video down (min 0.82x) then clone-hold the last frame. When VO is shorter: trim the source tail.
  - The final segment duration AFTER slowing is `play / speed + hold`, NEVER `play + hold`. Using the wrong formula makes the video shorter than the VO track and desyncs the whole reel.
  - Build segments with `-ss <in> -t <play> -i SRC`, then `-vf fps=30,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,cas=strength=0.45,eq=contrast=1.06:brightness=0.01:saturation=1.12,setpts=(PTS-STARTPTS)/<speed>,fps=30,tpad=stop_mode=clone:stop_duration=<hold>`.
- **BGM Fallback Standard:**
  - `lyria-3-pro-preview` is quota-locked (429) — do not depend on it. Use the local library at `MoneyPrinterTurbo/resource/songs/` (29 tracks, 180s each).
  - Let Gemini actually LISTEN to 8s excerpts of candidates (base64 inline audio + "You are a music supervisor..." prompt) and pick by mood fit. For Krishna/Ramayan comedy, `output001.mp3` (playful sitar/tabla) won over flute/drone options.
  - BGM vol 0.055, fade in 0.8s / out 2.0s, `alimiter=limit=0.90:level=false:attack=5:release=50`, then `loudnorm=I=-14:TP=-1.2:LRA=11`.
- **Mandatory Verification on Rebuilt Shorts:**
  - Always transcribe the FINAL mixed audio (extract -ac 1 -ar 16000, send 3 chunks to `gemini-3.1-flash-lite`) and compare against the script word-for-word before shipping.
  - Verify `loudnorm=print_format=summary` shows Input Integrated ≈ -14 LUFS / True Peak ≈ -1 dBTP.
  - Deliverables: 1080x1920 MP4 (CRF 15, maxrate 26M, bufsize 40M, BT.709, faststart) + Devanagari SRT + `post.md` (<60 char title, 3-5 hashtags) + copy to `/storage/emulated/0/Movies/Edits/`.

## 45. Multi-Key TTS Fallback, Lyrical VO Direction & Gap-Safe SFX Standard (Ramayan-Krishna v2)
- **Key Fallback Ladder (exhaustively tested 2026-11-23):**
  - `gemini-2.5-flash-preview-tts` (GEMINI_API_KEY) → reliable but quota dies after ~8-10 lines.
  - `GEMINI_API_KEY_2` → fallback for next ~5 lines, then 429.
  - `gemini-3.1-flash-tts-preview` (key2) → works when 2.5 is exhausted; reads SLOW (11-15s per line) — apply `atempo=1.30` to normalize. Transcript verified correct (no repetition).
  - Sarvam `bulbul:v3` → speaker list: aditya, ritu, ashutosh, priya, neha, rahul, pooja, rohan, simran, kavya, amit, dev, ishita, shreya, ratan, varun, manan, sumit, roopa, kabir, aayan, shubh, advait, anand, tanya, tarun. NOTE: `bulbul:v2` speakers (anushka etc.) are deprecated. Both SARVAM keys returned 402 `No credits available`.
  - HuggingFace `hf_GPNpZC...` (facebook/mms-tts-hin) → `curl EXIT 6` DNS/network abort from device.
  - Cloudflare `cfat_...` → account list works (`e28711aa...`), Workers AI inference returns 401/404 (token lacks AI permission).
  - KIE `KIE_API_KEY` → models list works (261 models incl. `elevenlabs/text-to-speech-multilingual-v2`), but `/api/v1/generate` needs `callBackUrl` + `customMode` + `instrumental` and returns `model error` for TTS models — generic Suno-style endpoint doesn't support ElevenLabs TTS. OpenRouter/Requesty/NVIDIA/Groq have no TTS models.
  - **Bottom line:** Gemini TTS (2.5 → 3.1 preview) + `atempo` is the only working free path on this device.
- **Lyrical/Emotive VO Prompt Formula:** "You are a master Indian storyteller with a warm musical deeply expressive voice. Perform like lyrical katha with genuine emotion, rising falling cadence, smiles and pauses in the voice. Do NOT read flatly. Act with your voice." + per-scene acting direction (e.g. dramatic sadhu → bright giggling Krishna → affectionate laughter). This yields natural feeling without robotic flatness.
- **Speed Normalization:** After mixing TTS models with different paces, run `atempo=<k>` (use 1.30 for slow 3.1-preview reads) followed by `areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.01,areverse,apad=pad_dur=0.05` on every VO file. This keeps VO punchy and trims trailing silence.
- **Gap-Safe SFX Placement (hard rule reaffirmed):** Build a dedicated mono SFX WAV of the full timeline. Place only short (~0.20s) trimmed blips (`afade` 15ms in / 60ms out) at each inter-scene boundary, offset `start = boundary - 0.18` so they sit in the ~0.28s silent gap between VO lines. Mix SFX at volume 0.42 under VO+BGM. NEVER place SFX over speech — verified by transcribing the final mix in 3 chunks; speech must match script exactly.
- **SFX library mapping:** `pop-back.mp3` = "change icon aane/jaane" pop, `zhhh.mp3` = whoosh/transition, `impact-boom.mp3` = big beat (used once at climactic moment). All at `/data/data/com.termux/files/home/.opencode/skills/short-editing/assets/sfx/`.

## 46. Sequel Build Without Source Video — PIL Flat-Vector Fallback & Speed Normalization (Mahabharat-Ram Part 2)
- **When no source video exists for a sequel:** Do NOT stall. Build visuals programmatically with PIL at 1080x1920 using the established palette (solid gradients, bold outlines, simple character primitives with face states `smile`/`wink`/`shock`, feather/crown/bow/flute props, Devanagari captions via `/system/fonts/NotoSansDevanagari-VF.ttf`). Verify no frame is blank with `ImageStat.Stat(im).stddev` (healthy values >20 per channel). Animate stills with `zoompan` slow alternate zoom in/out (1.0↔1.06), then apply the mandatory `cas=0.45` + `eq=contrast=1.06:brightness=0.01:saturation=1.12` grade.
- **Image generation may be hard-blocked:** `experimental_image_generate` can fail with "Insufficient balance" (pay-as-you-go credits), and Gemini image models (`gemini-2.5-flash-image`, `gemini-3.1-flash-image-preview`) can both return 429 on both keys. Treat PIL flat-vector as the accepted fallback, not a blocker. ffmpeg has NO SVG decoder on this device (`svg_pipe` demuxer exists but decoding fails) — draw directly in PIL instead of SVG.
- **Speed normalization is mandatory even for newly generated VO:** `gemini-3.1-flash-tts-preview` reads ~8 chars/sec; raw lines of 7–10s must be sped up with `atempo=1.30` (matching Part 1) or the reel feels slow and boring. Keep `.orig` backups, process into `vo/`, then rebuild. Target ~63s for a 10-scene sequel instead of 85s raw.
- **TTS quota reality:** 2.5 TTS delivers only ~2 lines before 429; 3.1 preview carries the rest with intermittent 429s requiring 6-attempt key rotation. If one line stays blocked after all retries (e.g. `10_finale`), DROP that scene and renumber rather than stitching unrelated audio — a clean 10-scene cut beats a forced filler line.
- **JSON authoring gotcha:** Never use Python single-quoted strings inside `scenes.json` — `json.load` fails on them. Use double quotes and escape inner quotes, or omit inner quotes entirely from Hindi VO text.
- **Verification note:** Transcription of the pre-tempo mix validates content (atempo changes speed, not words). Final specs after tempo rebuild: 1080x1920 / 30fps CFR / H.264 / -14.4 LUFS / -1.0 dBTP.

## 47. YouTube Thumbnail Strategy, Clean Prompting & Multi-Provider FLUX Tool Integration (`thumbnail_gen.py`)
- **4-Section Blueprint Architecture:**
  1. **Thumbnail Concept & Layout (16:9 Ratio):**
     - Foreground (Subject): Main focus (e.g. close-up of dish, expressive human face, dramatic object) with clear positioning (left, center, or right).
     - Background: Clean, slightly blurred (bokeh) background creating depth without clutter (max 3 visual elements total).
     - Color & Lighting: High-contrast color combinations (e.g., warm golden/orange food tones against dark moody background) with rim lighting to pop.
  2. **Text Hook (Max 3–4 Words):**
     - 3 punchy curiosity-driven options (Hinglish/English) complementing the title without repeating it.
     - Font styling specs: Bold, sans-serif, high-contrast (e.g. yellow/white with black drop shadow/outer glow).
  3. **AI Image Generation Prompt (Midjourney / Flux / Ideogram):**
     - Rich visual prompt with camera angle, lens type (e.g. 35mm, macro), lighting (studio rim light, dramatic shadows), textures, 1280x720 / 16:9 resolution keywords.
     - **Strict Clean Prompt Rule (Zero Embedded Text):** Do NOT include text inside the AI image generation prompt. Base visual images must be clean; text hooks will be overlaid cleanly in post-processing (Remotion / FFmpeg / Canvas).
  4. **CTR Optimization Tip:**
     - 1 quick, actionable tip for mobile screens (70%+ viewer base) ensuring high contrast and immediate readability.
- **Tool Integration & Automated Execution (`thumbnail_gen.py`):**
  - Script path: `/data/data/com.termux/files/home/thumbnail_gen.py`.
  - Fallback ladder: NVIDIA NIM FLUX (`FLUX.1-dev`) → Cloudflare Workers AI (`@cf/black-forest-labs/flux-1-schnell`) → Pollinations FLUX (`flux` 1280x720).
  - Trigger: When user approves concept or says "Generate this", extract the AI Image Generation Prompt and pass it directly to `thumbnail_gen.py "<prompt>" [output_path]`.
  - Post-generation delivery: Output the exact 3–4 word Text Hook and suggest exact screen placement (e.g., Top-Left in bold yellow/white with black drop shadow).


## 48. Shorts Traffic Acceleration & Inbound Funnel Protocol
- **Immediate Response to Slow Seed-Audience Starts (<50 Views in 12–24h):**
  1. **Title Re-Anchoring:**
     - Replace unappetizing or vague words (e.g., 'अजीब') with high-curiosity, positive emotional anchors (e.g., '1 नंबर देसी बाज़ार की मस्ती और चिकन दावत! 🤤🍗 #Shorts').
     - Strictly maintain title length under 60 characters to avoid mobile ellipsis truncation.
  2. **Cross-Video Inbound Traffic Funnels:**
     - Audit the channel's top-performing videos (1K+ views) and verify comment links.
     - Eliminate any broken references to private/deleted videos (such as `OfqtXtVFheI` or `LEJtacgQk08`).
     - Post top-level channel bridge comments on all top traffic drivers pointing directly to the newest episode to funnel existing audience momentum.
  3. **Strict 3-Hashtag Rule:**
     - Limit description hashtags strictly to `#Shorts`, `#viral`, and 1 niche-specific tag (`#MiniVlog` or `#VillageLife`). Over 3 tags risks spam classification in the 2026 Shorts algorithm.
  4. **Studio Related Video Linkage:**
     - Always set the preceding episode (Part 2) to link to the new episode (Part 3) as its native 'Related Video' in YouTube Studio.


## 43. Anniversary Motion Graphics Face Framing & Direct PIL Devanagari Lyrics Standard
- **Zero Head/Face Cutoff Protocol ('face ni dekh rha h kisis kisi m'):**
  - In smartphone portrait photos (aspect ratio ~0.45 / 9:20), subjects' heads and faces are positioned in the top 15% to 45% of the image frame.
  - Applying generic center-cropping (`ImageOps.fit` with `centering=(0.5, 0.5)`) severely crops the top 20–30% of portrait photos, cutting off foreheads, hair, eyes, and faces.
  - **Smart Face-Aware Scaling:**
    - For portrait photos (`p_ratio < target_ratio`), scale width to match card width: `scale = target_w / p_w`, `new_h = int(p_h * scale)`.
    - Anchor the vertical crop to the top: `top_offset = int((new_h - target_h) * 0.06)`, preserving the entire head, smile, and facial expression.
    - For landscape photos (`p_ratio >= target_ratio`), scale height to card height and center horizontally.
    - Never use horizontal split boxes that force vertical portraits into narrow letterboxes; use dual portrait cards (450x680) or vertical triptychs.
- **Direct PIL Devanagari Lyrics Rendering Standard ('niche ki lyrics kharab a rahi hai samajh nahi a raha'):**
  - **The Libass Flaw on Android Termux:** Standard ffmpeg libass subtitle filters on Android lack proper HarfBuzz/raqm complex text shaping, causing Devanagari Hindi ligatures and matras (e.g. `क़सम`, `तुम्हें`, `होगी`, `अलविदा`) to render disconnected, misplaced, or garbled.
  - **Direct In-Engine PIL Rendering:**
    - Always render synchronized lyrics and top badges directly onto video frames in Python PIL using `libraqm` text shaping (`raqm: True`) with `NotoSansDevanagari-VF.ttf`.
    - Encase lyrics in a luxury floating frosted glass pill (`fill=(18, 22, 35, 235)`, `outline=(212, 175, 55)`, `radius=48`) at `cy=1750`.
    - Text styled with warm Aztec Gold `(255, 235, 120)` and drop shadow `(0, 0, 0, 240)` at 46pt.
    - This eliminates libass subtitle filter dependency and guarantees 100% crisp, legible, beautiful Devanagari typography.

## 49. Zero-Box Floating Typography & Hero Face Framing Standard
- **Zero Rectangular Boxes or Ribbons:**
  - NEVER draw opaque or semi-transparent rectangular boxes, bands, or dividers behind text on thumbnails.
  - All text must be rendered as floating 3D typography using multi-pass black drop shadows (offset 5–13px) and 7–8px crisp outer strokes directly over the image.
- **Dedicated Face Headroom (Zero Face/Hair Overlap):**
  - When placing creator's face on a vertical 1080x1920 thumbnail, shift the hero portrait down by 200–220px to establish dedicated top headline space.
  - Headlines must sit cleanly in the top headroom (y=60 to 200px) without touching or covering forehead, hair, or eyes.
- **Shocking Emotional Triggers:**
  - Use high-curiosity dramatic hooks (e.g., `रात में ये क्या बन गया?! 😱🍗` + `चूल्हे पर 1 Kg देसी दावत! 🤤🔥`) that provoke disbelief, FOMO, or intense sensory craving.

## 50. Per-Photo Calibrated Face Offsets & Live Motion Video Subject Trimming Standard (Anniversary 2026)
- **Individual Photo Face Position Calibration:**
  - A uniform top-crop offset (e.g. fixed 5%) fails on photos where subjects are not located at the extreme top edge.
  - Mandatory individual photo calibration table (`PHOTO_TOP_FACTORS`):
    - Upper-third portraits (Selfies, standing full-length): Factor = 0.05 to 0.10.
    - Mid-frame portraits (Car seated, casual candid portraits like Photo 9): Factor = 0.28.
    - Lower-half portraits (Sitting down with high background/toy shelf like Photo 8, or couch with clothes hanging above like Photo 11): Factor = 0.42 to 0.65.
  - This calibration guarantees that in square, polaroid, and vertical split cards, 100% of the face, eyes, hair, and smile are visible with zero chin or forehead cutoff.
- **Live Motion Video Trim & Windowing:**
  - Raw phone video clips (`video_20261121_132411.mp4`) often contain camera sweeps to empty scenery, trees, or subjects walking past the lens.
  - NEVER feed the full uncurated video duration into motion graphic windows.
  - Strictly trim the clip to the range where subjects are actively centered and walking towards the camera (e.g. 0.8s to 6.2s).
  - Play this trimmed sequence in smooth cinematic slow-motion (~0.75x) to fill the scene duration (e.g. 8.0s), ensuring the couple is smiling and walking hand-in-hand throughout the entire scene without showing empty bushes or scenery.
- **Vector Heart Glyph Rendering (Zero Tofu Boxes):**
  - Font files like `DancingScript-Regular.ttf` and `NotoSansDevanagari-VF.ttf` lack the unicode heart glyph (`♥` U+2665), rendering an ugly tofu box (`▯`).
  - Never embed raw unicode `♥` into text strings drawn with specialized fonts. Use `•` or `-` for separators, and draw elegant jewelry-grade vector hearts on pill borders using mathematical parametric curves:
    `x = 16 * sin(t)^3`, `y = -(13*cos(t) - 5*cos(2t) - 2*cos(3t) - cos(4t))`.

## 39. Auto Media Pre-Processing & 24 Nov Vlog Production Standard
- **Sound Effects & BGM Auto Conversion:**
  - Before audio muxing, any  audio asset inside  MUST be converted to high-quality  in the same directory, verified non-empty, and source  deleted.
- **3-Scene Rapid Hook Structure:**
  - Scene 1: High-energy surprise visual (e.g. Parrots feeding on lap) + Whoosh SFX.
  - Scene 2: Secondary character narrative teaser (e.g. Sunny & Anuj departure) + Riser SFX.
  - Scene 3: Action ignition / departure hook (e.g. Motorcycle key ignition) + Pop SFX.
- **Ultra-HQ Visual Polish:**
  - Mandatory color grading: .
  - Mandatory edge sharpening: .
  - Bitrate headroom:  30fps CFR to guarantee crisp resolution on social media uploads.


## 51. Universal Portrait Rotation & Zero-Bleed Audio Architecture Standard (24 Nov Vlog)
- **The FFmpeg Autorotate Pitfall on Smartphone Clips:**
  - Modern smartphone portrait clips (e.g. recorded on OnePlus Nord 6, Samsung, iPhone) typically store container metadata `rotation: -90` or `90`.
  - When FFmpeg opens an input file, its default video decoder automatically enables `autorotate`, decoding the stream into upright `1080x1920`.
  - Applying a blanket `transpose=1` or `transpose=2` based solely on container stream metadata causes **double-rotation**, flipping an already upright video into sideways orientation!
  - **Universal Solution:** Always dynamically probe actual decoded dimensions (`dec_w, dec_h`) via a 1-frame extraction.
    - If `dec_w > dec_h` (unflagged landscape clips like `VID20261118141057.mp4`), apply `transpose=2` (90° counter-clockwise) to bring it upright to 1080x1920 portrait.
    - If `dec_w <= dec_h` (already upright 1080x1920), do NOT apply any transpose filter.
- **100% Zero-Bleed Voiceover Audio Architecture:**
  - Whenever an AI voiceover is present on a clip (`has_tts=True`), raw clip audio (`[0:a]`) must be **100% EXCLUDED from FFmpeg inputs** (never passed through `vocal_dsp`, `compand`, or `amix`).
  - Build the scene audio purely from `anullsrc=r=44100:cl=stereo` (silence generator for exact target duration) + `[tts]` + `[sfx]` (if any).
  - This completely eliminates camera microphone hiss, wind rumble, room echo, or faint background whispers from leaking under the voiceover.
- **Selective Speech-Only Live Audio:**
  - Raw clip audio is ONLY retained on explicit live speech scenes (e.g., Scene 08 Ayodhya send-off), where dialogue is clear and boosted with `volume=2.20`–`2.40`, `highpass=f=100`, `lowpass=f=7500`, and `afftdn=nr=12:nf=-32`.


## 52. BGM Tutorial Speech Pre-Filtering & Pre-Roll Camera Wipe Elimination Standard (24 Nov Vlog)
- **Downloaded BGM Asset Pre-Filtering (Zero Spoken Introductions):**
  - Background music tracks downloaded from social media reels/tutorials often contain promotional speech or voiceover in the first 3–5 seconds (e.g. *"Comment BGM for this audio... Here is the track"*).
  - Mixing raw downloaded BGM from `0.0s` causes loud voice collision with opening hook voiceovers, sounding like two conflicting voices speaking simultaneously.
  - **Hard Constraint:** Always inspect and trim downloaded BGM audio assets. Cut out promotional/tutorial spoken introductions (e.g. `ss: 4.15` to `28.0s`), export a clean standalone master (`Ayush_Bhandari_Vlog_BGM_Clean.mp3`), and loop ONLY the pure instrumental music bed.
- **Pre-Roll Camera Wipe & Lens Setup Elimination:**
  - Raw phone vlog recordings frequently begin with the creator setting up the camera, adjusting the tripod, or wiping/cleaning the lens with their finger or shirt (e.g. `VID20261117062233.mp4` 0s–6s).
  - NEVER place camera wiping, finger-covering-lens, or lens setup footage into final vlog scenes.
  - Trim raw clips to start strictly after the lens is clear, stable, and unobstructed (e.g. start from `ss: 9.0s` onwards), ensuring the creator is framed cleanly from the first frame.


## 53. Authentic Story Arc & Contextual Narration Synchronization Standard (24 Nov Vlog)
- **Real-World Storyline Alignment (Zero Fictional Filler):**
  - When the creator provides the exact chronological narrative of the vlog (e.g. morning phone call from brother requesting fridge medication before travelling to Lucknow -> car departure -> returning home for chai and opening parrot cages -> afternoon Pulsar ride to buy Chhole Bhature -> sharing a bite with the parrot watching from the cage -> evening market ride with father to buy fresh mutton -> dinner and sleep):
  - Strictly structure every scene, title, caption, and voiceover to follow this exact sequential reality.
  - Never fabricate or guess meal identities (e.g. labeling Chhole Bhature as generic "Desi Thali" or chicken).
  - Explicitly narrate genuine personal moments: brother's travel medicine, sharing chai and bhatura with the pet parrot, and father-son market trips.
- **Dynamic Multi-Key TTS Quota Resiliency:**
  - When batch-generating conversational voiceover audio via `gemini-2.5-flash-preview-tts` (Puck voice), single-key free tier limits (RPM/TPM) can trigger `429 Rate Limit`.
  - Automatically rotate across available environment keys (`GEMINI_API_KEY_1`, `GEMINI_API_KEY_2`, `GOOGLE_AI_KEY`, `GEMINI_API_KEY`) with exponential backoff, ensuring uninterrupted zero-cost voiceover generation.


## 54. Voiceover Truncation Prevention, Zero Multi-Voice Collision & Authentic Narrative Detail Standard (24 Nov Vlog)
- **Dynamic TTS Duration Synchronization (Zero Voiceover Cutoff):**
  - **Fatal Pitfall:** Hardcoding fixed scene durations (e.g. `dur = 4.8s`) when the corresponding TTS voiceover audio file is longer (e.g. `tts_dur = 5.57s`) causes FFmpeg `-t {dur}` to cut off the speaker mid-sentence or mid-word ("voice over beech beech me kat raha hai").
  - **Hard Rule:** Every scene with TTS MUST compute its final duration dynamically:
    `target_dur = max(sc_dur, tts_dur + 0.65)`
  - Provide a minimum of 0.60s–0.80s breathing tail after the last spoken word, guaranteeing 100% complete sentences and smooth pacing transitions.
- **Zero Multi-Voice SFX Collision (Purging Tutorial Speech from SFX Packs):**
  - Sound effect compilation tracks downloaded from Instagram/YouTube often begin with creator spoken intros (e.g. *"10 sound effects jo har bada creator use karta hai..."*).
  - Slicing from `ss: 0.0s` without speech verification extracts human vocal speech instead of a sound effect, resulting in two distinct voices speaking simultaneously ("double awaj" / noise).
  - **Mandatory Check:** Never place sound effects containing human voices over dialogue or voiceover scenes. Only use clean, verified synthetic or acoustic SFX (clean whoosh, bell ding, funny cork pop).
- **Accurate Scene Narrative Details:**
  - **Car Boarding Scene:** In `VID20261117064530.mp4`, the creator boards his maternal uncle (Mama) and both brothers (Sunny and Anuj) into the white car for their journey to Lucknow.
  - **Bike Reversing Challenge:** In `VID20261118140105.mp4` / afternoon trip, include the authentic relatable moment where backing the bike out of the tight spot was tricky ("bike back karte samay fati pad gayi, jaise-taise nikala phir gaya").


## 55. Permanent Highlight / Hook Retention & Audio Cleansing Standard (24 Nov Vlog)
- **Visual Hook Preservation (Tota / Parrot Eating Highlight):**
  - **Permanent Directive:** The parrot eating / lap feast scene (`VID20261117090033.mp4`) is the **mandatory opening visual highlight/hook** of the vlog.
  - NEVER remove or replace this visual hook when user complains about audio defects (such as noise or double voices). When the user asks to fix audio/double voice at the start, fix the AUDIO ONLY—do NOT remove the opening visual hook.
- **Hook Audio Purity:**
  - The opening hook voiceover (`nov24_hook1.wav`, 7.96s) must be dynamically allocated full duration: `target_dur = max(7.5, 7.96 + 0.75) = 8.71s`.
  - Zero spoken tutorial SFX (pure clean transition or pure BGM bed only).
  - Raw clip mic audio 100% excluded via `anullsrc`.


## 56. Exact Morning Chai-Milk Narrative & Meme Laugh SFX Gap Standard (24 Nov Vlog)
- **Authentic Morning Story Arc (Doodh Fetching & Bike Stuck Reality):**
  - After seeing off Mama, Sunny Bhaiya, and Anuj Bhai at the car, the creator returned home to make tea, only to discover there was **no milk at home** (*"pata chala doodh nahi hai"*).
  - The creator rushed out to pick up the bike to fetch milk, but while reversing, the bike got hilariously stuck in the narrow passage (*"back karte samay bike phans gayi, aap log dekh hi sakte hain"*).
  - **Meme SFX Placement Rule:** Place the laughing sound effect (`funny_laugh.wav`) strictly in the silent gap immediately after the line *"aap log dekh hi sakte hain..."*, NEVER overlapping active voiceover.
  - After getting the milk with great effort (*"jaise-taise nikal kar doodh laya"*), Mummy prepared hot chai (*"Mummy ne chai bana kar di"*), followed by opening the parrots from their cage (*"dono tote ko khola"*).
  - The rest of the vlog continues as established (afternoon Chhole Bhature feast, feeding the parrot a bite, evening market trip with father for mutton, dinner, sleep).


## 57. Word-to-Word Dynamic Highlight Subtitles & Elimination of Clunky Banner Boxes
- **Elimination of Giant Background Banner Boxes:**
  - **Fatal Design Flaw:** Never draw big dark rectangular boxes, pill banners, or heavy background strokes behind subtitles (e.g., 980x160 dark box with yellow border). They look clumsy, obscure video content, and look amateurish (*"caption ka bg stock bekar lag raha hai bada bhi"*).
  - Subtitles must float cleanly over the video with a transparent background.
- **Word-to-Word Synchronized Highlight Standard (Karaoke / Reels Style):**
  - **Hard Rule:** Subtitles must dynamically highlight **word-by-word** in sync with the voiceover (*"voice over pr text caption word to word highlight ho aisa chahiye"*).
  - **ASS Subtitle Specs:**
    - Font: `Noto Sans Devanagari` (Bold), Fontsize 56.
    - Active word highlighted in bright Golden Yellow (`&H00D7FF&`).
    - Inactive words in crisp White (`&H00FFFFFF&`).
    - Outline: Deep Black (`&H00000000`), thickness 3.5px.
    - Shadow: Soft black shadow 1.5px.
    - Alignment: 2 (bottom-center), MarginV: 320 (lower third, above platform UI).
    - Chunking: 3 to 5 words per subtitle card to maintain optimal readability on vertical phone screens.


## 58. Explicit Footage Assignment Standard: Bike Stuck Reversing Scene (24 Nov Vlog)
- **Exact Footage for Bike Stuck Moment:**
  - **Explicit File Requirement:** Clip `/storage/emulated/0/DCIM/MyAlbums/24 nov vlog/VID20261117084210.mp4` (duration: 7.54s) is the **exact camera footage** showing the bike stuck while reversing (*"isme bike fasi h ye dekhana h back krte same baki fas gyi aplog dekh he sakte h"*).
  - Use `VID20261117084210.mp4` (ss: 0.0s, dur: 7.45s) for Scene 7.
  - Pair with voiceover *"लेकिन बैक करते समय बाइक ऐसे फंस गई कि क्या बताऊं... आप लोग देख ही सकते हैं!"* and trigger `funny_laugh.wav` at `5.05s` strictly inside the silent gap after speech finishes.
- **Afternoon Bike Ride:**
  - Use `VID20261118140105.mp4` (ss: 0.5s, dur: 7.75s) for the afternoon ride to fetch Chhole Bhature (*"फिर दोपहर के समय लगी ज़ोरों की भूख... तो पल्सर उठाई और सीधा पहुंच गया गरमा-गरम छोले-भटूरे लेने!"*).


## 59. Authentic Mutton Feast Visual Footage Standard (24 Nov Vlog Outro)
- **Elimination of Unrelated Footage for Food Feasts:**
  - **Fatal Defect:** Placing unrelated footage (e.g. daytime parrot cage `VID20261118140450.mp4`) when the script and voiceover narrate eating a meal ("घर आकर मटन की दावत उड़ाई और खा-पीकर मस्त सो गया!") completely breaks immersion and confuses viewers.
  - **Hard Rule:** Food feast scenes MUST display actual footage of the meal being served or consumed.
- **Dedicated Mutton Feast Footage Asset:**
  - Use `/storage/emulated/0/DCIM/MyAlbums/new vlog ji/VID20261116232244.mp4` (ss: 1.0s, dur: 8.00s):
    - Features a stunning close-up of the desi mutton curry thali (tender meat pieces, rich gravy, steamed rice, fresh rotis, sliced onions, and lemon), transitioning to the creator enjoying the dinner feast with cooker and bowls on the table.
    - Matches narration perfectly and ends the vlog with genuine lifestyle satisfaction.


## 60. Dedicated Background Music Source Standard (/storage/emulated/0/Music/BG_Music)
- **Permanent BGM Directory Constraint:**
  - **Hard Rule:** All background music for vlogs, reels, and shorts MUST be sourced strictly from `/storage/emulated/0/Music/BG_Music` ("bg music isme se use kro vibe ke hisab se krna aage bhi bolna na pade").
  - Never download unvetted social media reels audio or random clips when this library is available.
- **Vibe Matching Taxonomy:**
  - **Fun / Casual / Desi Lifestyle Vlog:** The Fly Guy Five tracks (`Having Fun`, `Extra Fries`, `Hide and Sneak`), Jules Gaia tracks (`Break Fast`, `Just Playing`, `Two Steps Back`), or `The Street Performer`.
  - **Upbeat / Cool / Swag:** `Jazz In Paris`, `Jules Gaia - B Positive`, `ES_Come_2gether`.
  - **Chill / Relaxed / Evening:** `Late Night Snack`, `Timeless Instrumental`, `Dugway - Hushed`.
- **Audio Cleanliness & Mixing:**
  - Check BGM for pure instrumental intro (zero speech).
  - Loop seamlessly if vlog length exceeds track duration.
  - Keep volume bed at 4%–6% (`volume=0.045` to `0.055`) with highpass 80Hz, lowpass 12000Hz, ensuring vocal voiceover clarity.


## 61. Upload-Time Music & Pure Voiceover Split Standard
- **Zero BGM When User Adds Music on Upload:** If the user states they will add a song while uploading ("upload krte time gana daluga"), export pure, crisp voiceover audio WITHOUT any background music bed.
- **Exact VO vs Reel Duration Split:** Respect exact voiceover vs total video duration targets (e.g., 20s VO finishing cleanly before a 28s visual outro).


## 62. Strict Non-Overlapping Single-Line Word-by-Word ASS Captions
- **Zero Overlap Between Chunks:** Every subtitle chunk MUST end strictly at or before the next chunk begins (`ch_end = min(ch[-1].end + 0.12, next_chunk_start)`). Never allow two ASS dialogue events to overlap in time, which causes vertical stacking/jumping.
- **Single-Line Length Cap:** Cap each chunk to 2–3 short words (`<= 18` characters) with `WrapStyle: 2` so captions never wrap onto 2 lines or shift vertically.


## 63. Natural Human YouTube Metadata & Anti-Keyword Stuffing Standard
- **Strict Anti-AI Keyword Stuffing Rule:**
  - Never dump robotic keyword lists or generic bulk phrases (e.g. `vlog video kaise banaye`, `lifestyle vloggers india`, `entertainment movie funny short video`, `parrot short video funny`, `funny parrot videos talking hindi`).
  - YouTube's spam algorithms penalize unnatural keyword stuffing and treat it as low-quality bot behavior, throttling impressions.
- **Natural Human Metadata Constraints:**
  - **Title:** Under 60 characters, natural Hindi/Hinglish written like a real creator (e.g. *मिट्ठू तोता की मस्ती और देसी मटन दावत! 😂🦜 #Shorts*).
  - **Description:** 2 to 4 simple, warm human sentences telling the viewer what happens in the video. Zero giant walls of text, zero keyword blocks.
  - **Hashtags:** Maximum 3 to 4 hashtags (e.g. `#Shorts #MiniVlog #VillageLife`).
  - **Tags:** Strictly 5 to 8 hyper-relevant tags maximum (e.g. `['mini vlog', 'village life', 'desi vlog', 'mithu tota', 'daily vlog']`).
  - Everything must feel organic, clean, and 100% human.


## 64. Silence Clearing & Waveform-Aligned Lyric Word Highlight
- **Waveform-True Word Onsets (No Pre-Highlight in Silence):**
  - Whisper STT often stretches short words across preceding silence pauses (e.g. stretching 'पर' across 1.7s of silence before it is spoken).
  - Subtitle generation MUST verify audio RMS energy so active word highlight starts strictly when the vocal sound begins, NEVER prematurely during dead air.
- **Screen Clearing During Pauses (>0.3s):**
  - When there is a dramatic pause or silence gap between sentences, all subtitles MUST disappear completely from the screen (`ch[-1].end` terminates cleanly).
  - A blank, clean screen during dramatic pauses allows the viewer to focus on the creator's intense visual delivery without lingering text distraction.
- **Absolute Exclusion of Non-Vlog Event / Wedding Media:**
  - Non-vlog assets (such as wedding stage photos, event stills, or third-party invitation pictures) must NEVER be included in creator vlog or motivational reels.


## 65. Absolute Exclusion of Photo IMG-20261125-WA0004.jpg & Real-Time Word-by-Word Lyric Highlight
- **Permanent Exclusion of IMG-20261125-WA0004.jpg:**
  - `IMG-20261125-WA0004.jpg` (P13 mandap photo) MUST NEVER be used anywhere in the video (opening, mid, or finale).
  - Always filter out or purge this file completely from the photo list.
- **Real-Time Word-by-Word Lyric Highlight (Karaoke Sync):**
  - Lyrics must not just show static lines; each word within the active line must highlight dynamically in sync with the singer's vocals.
  - Active spoken word rendered in glowing vibrant gold (`#FFE600` / `#FFF3B0`) with soft halo shadow.
  - Preceding and subsequent words in the line rendered in soft, elegant ivory champagne (`#D8CEB9`).
  - Screen clears cleanly during vocal pauses (>0.35s).


## 66. Audio-True Vocal Timestamp Verification via STT & Interlude Silence Clearing
- **Mandatory Audio-True Alignment:**
  - Never use theoretical or approximate web LRC timestamps on custom audio slices.
  - Sliced audio MUST be analyzed with acoustic Whisper/RMS onset detection to find the exact millisecond each vocal phrase begins.
- **Interlude Subtitle Clearing:**
  - When the singer stops singing during musical bridges or interludes (>0.4s), subtitles MUST clear from the screen.
  - Active word highlight must trigger strictly when the vocal sound wave begins.

## 67. Aesthetic Motion Reels: Zero Clunky Text & Professional Cutout Standard
- **Zero Clunky Typography Rule:**
  - Never overlay oversized, tacky single-word banners (e.g. 'रूप', 'अंदाज़', 'स्वैग') or graphic badge stickers unless explicitly requested by the user.
  - In aesthetic vibe/dance/music reels, keep the visual clean, focused on the creator's face and natural cinematic movement.
- **High-Standard Matting & Anti-Noob Cutout Rule:**
  - Crude binary luminance or color thresholds that leave jagged pixels, background leaves, or unnatural halos are STRICTLY PROHIBITED.
  - If a pixel-perfect alpha matte cannot be produced, use cinematic motion techniques: dynamic camera punch-ins, zoom blurs, whip pans, directional light leaks, beat-synced negative/strobe flashes, and color grade flips on raw footage.

## 68. Post-Publish Upload-Default Audit & Live Auto-Suggest 7-Tag Rule
- **Post-Publish Metadata Audit Mandatory:**
  - Whenever a scheduled Short goes public, immediately inspect its live `snippet.description` and `snippet.tags` via YouTube API to ensure YouTube Studio Upload Defaults did NOT append vertical keyword spam (e.g., `Hindi tech and vlog`, `Explore page trending`, `Viral reels India`) or stale links to private videos.
- **Channel-Proven Sweet Spot (Data-Backed from 1K+ View Shorts):**
  - Strictly apply Section 63 across ALL future vlog uploads: **44–55 char** non-repetitive title, **2 natural human sentences + 3–4 hashtags** (zero giant blocks or link spam), and **6–7 real YouTube India Auto-Suggest tags** (`gl=IN&hl=hi`).
- **Creator Comment Velocity:**
  - Immediately after a scheduled Short turns `public`, reply to early comments, post 1 natural human question comment, and reply to unanswered comments on the channel's hottest recent Short to bridge active viewers.


## 69. YouTube Anti-Blur High-Bitrate Export, Color/Sharpness Grading & Zero-Stutter Standard
- **Root Cause of Upload Blur & Video Stuttering ("upload hone ke baad clear ni aati YT pr blur... atak bhi rahi h"):**
  1. Capping final H.264 exports at `8M` (`~8 Mbps`) with double `crf 16` re-encoding destroys fine details once YouTube/Instagram re-transcodes the file.
  2. Allowing `target_dur` to exceed `raw_clip_duration - ss` forces `tpad=stop_mode=clone`, freezing frames mid-vlog (`freezedetect > 0`), while `high`-profile B-frame `concat -c copy` + unquantized durations cause cut-boundary hitches.
- **Mandatory Anti-Blur Master Export Settings:**
  - **Lossless/Near-Lossless Intermediates (`seg_mp4`):** Encode intermediate cuts at `-crf 8 -preset ultrafast -bf 0` with frame-quantized duration (`target_dur = round(dur * 30) / 30.0`), zero B-frame PTS jitter before concatenation.
  - **Pro Visual Grade & Clarity Chain:** Always use Lanczos scaling (`flags=lanczos`), vibrant punchy color grading (`eq=contrast=1.08:brightness=0.015:saturation=1.18:gamma=1.02`), and dual-stage clarity sharpening (`unsharp=5:5:0.70:5:5:0.0,cas=strength=0.50`) so textures stay sharp even after YouTube compression.
  - **High-Bitrate Final Mux:** Export master with `-preset fast` (or `medium`), `-crf 12`, `-maxrate 25M`, `-bufsize 38M`, `-pix_fmt yuv420p` (~18–24 Mbps crisp master). Never throttle master exports down to `8M`.
- **Mandatory Zero-Stutter Raw Clip Bounds Check:**
  - Every scene MUST satisfy `raw_clip_duration - ss >= target_dur + 0.15`. Never rely on `tpad` freeze frames; use longer clips or clean multi-clip cuts instead.
  - Always verify `ffmpeg -vf freezedetect=n=0.002:d=0.15` reports **0 freezes** on finished renders.


## 70. Mandatory Like-Comment-Share Overlay & Multi-Cut Visual-Synced Hook Standard
- **Always-On Engagement CTA Overlay ("like wala icon bhi... like comment share ye har video m apply krna h batana na pade"):**
  - Every vlog MUST display an engaging, non-obstructive **3D Like Icon** (`/storage/emulated/0/Download/pngtree-3d-facebook-like-icon-on-white-background-png-image_16098355.png` cleanly matted) paired with crisp **"LIKE • COMMENT • SHARE"** callout text (plus subtle Subscribe cue) during both mid-video engagement moments (when asking viewers to comment/rate) and the outro CTA.
  - Position cleanly in the upper-lower third (`y ~ 1340–1440`), strictly ABOVE the word-by-word karaoke subtitles (`MarginV=320`) and BELOW the creator's face, using sleek shadowed typography (never clunky dark boxes) with smooth fade-in/out.
- **Multi-Cut Visual-Synced Opening Hook ("hook m seen bhi dekho yr"):**
  - Whenever an opening hook voiceover previews multiple twists/locations (e.g., *"ड्रैकुला जैसा मेंढक... सांप-बिच्छू वाला जंगल... जीजा जी के घर दावत"* or *"सुबह की चाय... बाज़ार... खेत में नीलगाय"*), the hook video MUST cut rapidly (`2.0s–3.5s` each) to show the **exact visual clip** for each mentioned beat in sync with the narration—NEVER stay on a single static clip for a multi-event hook.


## 71. Creator On-Camera Presence & Personality Balance Standard
- **Never Hide the Creator ("mujhe bhi dekha yr thoda bahut clip m aise add kro"):**
  - Never build a long stretch (30s–50s+) consisting solely of rear-camera scenery, food pots, or other people without showing the creator himself on camera.
  - Naturally weave clean front-camera / mirror / action clips of the creator (smiling, talking, riding, reacting, serving, or framing scenes) across the **Hook, Journey/Market, Mid-Story Reactions, Climax Intro, and Outro** (keeping Rule 3 face-framing hygiene: zero awkward face scratching or mouth-covering).


## 72. Two-Stage Engagement Pop-Up Standard (Mid-Like Only vs Outro Like-Comment-Share + Question)
- **Strict Separation of Mid-Video vs Outro Engagement Pop-Ups (Apply Automatically in Every Video):**
  1. **Mid-Video Pop-Up (ONLY Like Icon + "LIKE"):**
     - Display ONLY the 3D Like Icon + `"LIKE"` text (`like_only_badge.png`, zero Comment/Share text in mid-video).
     - Narrate explicitly: *"अगर वीडियो पसंद आ रही हो, तो एक लाइक ज़रूर करें!"*
     - Trigger a clean acoustic pop sound **synchronously AT THE EXACT MOMENT the icon pops up** (`0.05s` pre-speech silent pocket before `tts_delay=0.45s`, ensuring zero overlap with speech per Rule 6).
  2. **Outro Pop-Up (3D Like Icon + "LIKE • COMMENT • SHARE" + Interactive Vlog Question):**
     - Display the 3D Like Icon + `"LIKE • COMMENT • SHARE"` (`like_cta_badge.png`) with the synchronous pop sound at badge appearance (`0.05s` pre-speech pocket before `tts_delay=0.45s`).
     - Voiceover MUST ask a **specific, fun question directly related to events/characters in the vlog** so viewers are naturally motivated to comment, followed by Like, Comment, Share & Subscribe CTA.
- **Authentic Scene Details Always Verified:**
  - Never mislabel homemade tea as a roadside tea stall (`tapri`) when a family member/friend is serving tea at home (e.g., Sachin Bhai serving home-made chai in `VID20261120084536.mp4`).
  - Preserve arrival greeting moments (`sabko namaste kiya`) and heartwarming child introductions (`aur ye dekho kaun mila`) cleanly around the middle arrival mark.

## 69. Natural Human Story-Driven Description SEO & Live Link Integrity
- **Balance Between Cleanliness and Search Context:**
  - Never over-strip Shorts descriptions down to bare 75-character stubs with zero context, AND never dump 12-line robotic keyword lists or wrong Upload Defaults (`Hindi tech and vlog`, `Explore page trending`).
  - Write **2–4 natural, human Hindi/Hinglish sentences** weaving real live YouTube India Auto-Suggest keywords (`village haircut vlog`, `desi mini vlog`, `gaon ka mini vlog`, `funny parrot video`, `mutton curry recipe village style`, `video background change kaise kare`), followed by 1–3 live public cross-video/playlist links and **max 4 hashtags**.
- **Strict Live-Link & Topic-Match Integrity:**
  - Before any channel SEO push, verify that title, description, and tags describe the EXACT same story (via audio/frame inspection) and zero links point to private/archived videos (`LIfaRrGc1-E`, `mBHM-oetNmc`, `LEJtacgQk08` checks).

## 70. Mandatory Account-Wide Trilingual SEO Standard (Hindi + Romanized Hinglish + English)
- **Never Rely on One Script Alone (Always Use All 3 Together):**
  - Every new or updated video's **Title (<= 60 chars)**, **Human Description**, **Hashtags (3–4)**, and **Tags (6–13 Auto-Suggest)** MUST combine **Hindi (देवनागरी)** + **Hinglish (English letters / Roman Hindi)** + **English** naturally (e.g., `Desi Haircut लेने गए थे, पर Game घूम गया! 😱✂️ #Shorts`, `village haircut vlog`, `gaon ka mini vlog`, `गाँव का मिनी व्लॉग`).
  - **100% Human Tone Only:** Weave keywords smoothly into warm, conversational sentences telling the real video story — NEVER dump robotic 12-line English lists or irrelevant Upload Defaults.
- **Account-Level Synchronization:**
  - Keep `brandingSettings.channel.keywords`, channel description, `country='IN'`, `unsubscribedTrailer` (highest like-rate subscriber hook), and all 4 official playlist titles/descriptions aligned trilingually with zero private/dead video links.
- **Preservation Guarantee:**
  - Never alter user-approved thumbnails (`thumbnail change ni krna h`) or break the core hook of already-ranking 1K+ view titles when upgrading metadata.


## 73. Scheduled Upload Standard, Creator-Owned Thumbnails & Audit-First Rule
- **Creator-Owned Thumbnail Guarantee ("thumnail bana diya hu m / thumbnail m khud laga duga"):**
  - Whenever the user states they made or will attach their own custom thumbnail, NEVER auto-generate a cover or call `yt.thumbnails().set(...)` during upload — upload clean video + full SEO metadata only and leave thumbnail untouched for the creator.
- **Standard Scheduled Vlog Upload Blueprint (Never Ask Again):**
  - Default Evening Peak Schedule (IST): Today / Tomorrow **6:00 PM IST** (`12:30:00Z`), `privacyStatus='private'`, `selfDeclaredMadeForKids=False`, `categoryId='22'`, `defaultLanguage='hi'`, `defaultAudioLanguage='hi'`.
  - Always include **Trilingual SEO** (Hindi देवनागरी + Hinglish Romanized + English): Title `<= 58` chars matching packaging hook, conversational 100% human story description with live public cross-video/playlist bridges (never linking private videos), 3–4 trilingual hashtags, 10–12 live YouTube India Auto-Suggest tags (never tech/explore spam), and auto-insert into playlist `PLHZphYQUJVEI` at position 0.
- **Audit-Before-Bulk-Edit Rule:**
  - When asked to audit the entire channel and get approval (*"pehle audit karo, phir best changes dikhao aur meri approval ke baad pure channel par implement karo"*), show the structured audit findings and proposed per-video/channel refinements first and wait for explicit approval before editing existing public videos.


## 74. 0–3s Visual Action Lock & Shorts Length Retention Rule (<45s Sweet Spot)
- **Why 1m40s–1m53s Vlogs Stalled at 23–93 Views While 13–32s Shorts Hit 522–1,052+ Views:**
  - Data verified directly on `@artrawvibe` (Nov 19–Dec 1): `<35s` Shorts (`c5XpUCWaFNE` 32s = `1,052` v / `27` likes, `Qw1We75GWuQ` 13s = `810` v, `WI8g6MEFSRM` 23s = `522` v) consistently clear YouTube's Phase-1 Shorts swipe/completion threshold, whereas `1m40s–1m53s` vlogs with calm starts (`28_nov` mirror selfie at `0.5s`, `29_nov_1` gray wall at `2.5s`, `29_nov_2` calm chai `0.5s` before `4.5s` Nilgai) get swiped away in Phase 1 (`23–54` views).
- **Mandatory Next-Edit Fixes:**
  1. **Zero Dead/Blank Frames in Seconds 0.0–3.5:** Every frame inside the first `3.5s` MUST display crisp, high-motion peak action/creature/conflict (NEVER blank cement walls, obscured mirror selfies, or slow tea-pouring intros before the shock clip).
  2. **Hard Max Vlog Duration (`<= 45.0s` / `30–45s` Sweet Spot):** Cut ALL vertical vlogs tightly to **under 45 seconds (`<= 45.0s` hard ceiling; ideal `30–45s`)** (`2.0–3.5s` max per scene, high-energy pattern interrupts every 3s) for Shorts Feed velocity, OR publish slower multi-minute village stories as **16:9 Long-Form** videos (`cZnHAfe4Qwk` 6m32s = `11,529` views).
  3. **Stop Privating Streams/Duplicates Mid-Cycle & Pin Creator Question Immediately:** Keep at least `commentCount >= 1` (pinned interactive debate question + clean bridges from top `1K+` Shorts) right when a video turns `public`.


## 75. Devanagari Word-by-Word Captions, TTS Pacing & Lossless Loudness Fix
- **Devanagari libass Lock (Tofu/Matra Break Prevention):**
  - Style line MUST keep `Spacing=0` — any value `>= 1` splits matras/half-forms (`दिन` → broken `दि न`) and looks like a render bug.
  - Use `Fontname=Noto Sans Devanagari` + `fontsdir=/system/fonts`, `Fontsize=72`, `Bold=-1`, `BorderStyle=1`, `Outline=3.6`, `Shadow=1.8`, `Alignment=2`, `MarginV=420` (stays above Instagram/TikTok bottom UI).
  - Max **3 words / 20 chars** per chunk; gold active word `{\c&H0000E6FF&}` (=#FFE600) + white rest; never draw caption boxes behind text.
  - Preview-test one frame with `-f lavfi -i color=...` before full render — 2s check saves a 4-min re-render.
- **Gemini TTS Natural-Pace Recipe (Hindi Shayari/VO):**
  - Model `gemini-2.5-flash-preview-tts`, voice `Charon` (deep/calm male) or `Puck` (warm).
  - Prompt MUST contain "normal conversational pace — like a real person talking to a friend, not reading a script"; words like "slow/heavy/painful" make it 2–3x longer with long tail silence.
  - Generate **per line**, then `silenceremove` both ends (`start_threshold=-45dB:start_silence=0.02` + `areverse` twice), concat with `0.22s` gaps, `0.35s` lead-in → deterministic ~20s timeline for captions.
  - Large base64 payloads: write JSON to file and use `curl -d @payload.json` (avoids `OSError: Argument list too long`).
- **Loudness Correction Without Re-Encoding Video:**
  - After render, measure `loudnorm=print_format=summary`; if integrated is within ±3 LU of `-14 LUFS`, fix with audio-only pass: `-af "volume=X.XdB,alimiter=limit=0.90" -c:v copy` — zero generational quality loss, finishes in seconds.
  - Add only the delta needed (`-16.1 → -14.0` = `+2.1dB`); keep True Peak ≤ `-2.0 dBTP`.
- **60fps → 0.5x Smooth Slow Motion:** `setpts=2.0*(PTS-STARTPTS),fps=30` on a 60fps source (each output frame samples a real distinct source frame → zero judder); never use `minterpolate` for this case (slower, artifacts).


## 76. Strict Maximum Vlog Duration Hard Cap (`<= 45.0s` Rule)
- **Absolute 45-Second Ceiling ("abse sari vlog 45 se upar ni jaiga iske andar he banana h"):**
  - Every future vertical vlog/mini-vlog MUST finish strictly at or under **45.0 seconds** (`duration <= 45.0s`; ideal target **35s–44s**). NEVER render or export a vlog above `45.0s`.
  - **Pre-Build Timeline Budget:** Before generating TTS voiceovers or slicing clips, sum all planned scene + hook + mid-Like + outro durations to verify `total_duration <= 45.0s`.
  - **Pre-Export Verification Gate:** Run `ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 <final.mp4>` on every rendered vlog and reject/tighten any cut exceeding `45.0s` before final delivery or upload.
  - **Pacing Strategy Under 45s:** Keep hook `3.0s–4.5s` (zero dead frames), body scenes `2.0s–4.0s` each with only the strongest funny/action moments, mid-video Like-only popup (`1.5s–2.0s`), and a crisp question+CTA outro (`4.0s–5.0s`) without dropping creator on-camera presence (Rule 71).


## 77. Aayush Sapra Viral Shorts Editing Blueprint (`1.1s–2.2s` Micro-Cuts, Motion Zooms, Transitions & Color Grade)
- **Measured Directly Frame-by-Frame on Aayush Sapra's 2.8M (`fi8C6Vb1iS8`) & 1.6M (`2h1YmBOJj6s`) Viral Shorts:**
  1. **Micro-Cut Cadence (`1.0s – 2.2s` Visual Rhythm):** Never hold a static framing for >2.5s. Aim for **18–32 visual events (cuts or camera punch-ins)** inside a `40–44s` Short.
  2. **0.0s–3.5s Snap-Zoom + Multi-Beat Hook:**
     - Open `0.0s–0.9s` with an immediate **Fast Snap-Zoom (`1.00x -> 1.32x`)** onto the hook subject/action, then snap-cut at `1.0s–1.8s` to the next peak visual / creator face reaction with **zero dead air**.
  3. **Motion Filters Inside Every Clip (Anti-Static Rule):**
     - Alternate continuously between **Smooth Creep Zoom-In (`1.00 -> 1.12`)**, **Snap Punch-In (`1.24x`–`1.30x` on emphasis beats)**, **Creep Zoom-Out (`1.12 -> 1.00`)**, and **Dramatic B&W Desaturation Flash (`hue=s=0,eq=contrast=1.22`)** on funny/panic/ironic reaction beats.
  4. **Crisp Transitions (`0.16s–0.20s`):**
     - Use fast directional **Whip/Slide/Zoom `xfade` (`slideleft`, `slideright`, `zoomin`, `smoothleft`)** or micro **White-Flash (`0.08s`)** between chapter shifts instead of slow/muddy fades, paired with gap-safe subtle transition SFX (`user_whoosh1` / `user_pop` / `pop_clean`, never masking speech).
  5. **Aayush-Style Vibrant Color Grade:**
     - Punchy sunlit clarity grade: `eq=contrast=1.10:brightness=0.02:saturation=1.22:gamma=1.02`, subtle warm highlights (`colorbalance=rs=0.02:gs=0.01:bs=-0.02`), and dual-stage sharpening (`unsharp=5:5:0.75:5:5:0.0,cas=strength=0.55`).
  6. **Engagement Architecture (User-Specified `<= 45s` Structure):**
     - **0–5s Hook:** Rapid 3-beat visual highlight + snap-zoom + curiosity hook.
     - **Mid-Video (`~18s–24s`):** **`like_only` 3D Like Badge + Pop Sound + Interactive Debate Question** (*"ऐसा सवाल ताकि लोग बीच में कमेंट करें"*) to spike mid-video comments & likes.
     - **Last (`~37s–44s`):** **`like_cta_badge` (`LIKE • COMMENT • SHARE`) + Pop Sound + *"वीडियो पसंद आया हो तो लाइक, कमेंट और शेयर ज़रूर करें!"*** + fast payoff/subscribe.


## 78. Instant-Play Shorts Container Hygiene (`start_time=0.000000`, `bf=0`, `1.0s` Closed GOP)
- **Root Cause of Shorts Swipe Stall ("short feed m vlog aya but chala ni... thodi der baad chla"):**
  - Exporting final muxed MP4s with default B-frames (`has_b_frames=2`) + `-avoid_negative_ts make_zero` + unaligned GOP (`-g` unset) caused `video.start_time = 0.066667s` (missing frames at `t=0.000s` & `0.033s`), `audio.start_time = 0.043447s`, irregular 3–5s keyframe gaps, and `25.6 Mbps` heavy initial chunks — causing mobile Shorts players to hesitate/buffer on swipe-in, especially on longer (`>60s`) videos.
- **Mandatory Final-Mux Encoding Standard (Zero Autoplay Stall):**
  - Always pass `-bf 0 -g 30 -keyint_min 30 -sc_threshold 0` with `setpts=PTS-STARTPTS` and `asetpts=PTS-STARTPTS` (and omit `-avoid_negative_ts make_zero` on the mux output).
  - Use `-crf 14 -maxrate 16M -bufsize 24M -pix_fmt yuv420p -movflags +faststart` (`~14–16 Mbps` crisp 1080p30 SDR master without bloated first DASH chunks).
  - Verify with `ffprobe` on every final MP4: `format.start_time == 0.000000`, `video.start_time == 0.000000`, `audio.start_time == 0.000000`, `has_b_frames == 0`, and keyframes strictly at `0.0, 1.0, 2.0, 3.0...`.


## 79. Master Asset Library, Multi-Creator Style Fusion & Delhi Nangloi Slang Voice Standard
- **Master Organized Asset Library (`/data/data/com.termux/files/home/creator_studio_assets/`):**
  - `01_bg_music/` (`upbeat_vlog/`, `comedy_quirky/`, `tension_dramatic/`, `chill_emotional/`)
  - `02_meme_sfx/` (`core_named/`, `hindi_viral_pack/`, `meme_2026_pack/`)
  - `03_normal_sfx/` (camera shutters, camera flashes, UI pops/clicks, bells, Creator/DecodingYT SFX)
  - `04_transition_sfx/` (frame-change whooshes, Sam Kolder swooshes, risers, impacts, whip-pan SFX)
  - `05_icons/` (3D Like, `LIKE NOW!`, `LIKE • COMMENT • SHARE`, `SUBSCRIBE` red bell, pointer arrows, `COMMENT NOW!`, warning badge)
  - `06_emojis/` (high-res Apple-style RGBA reaction emojis: 😂, 😱, 💀, 🔥, 🤣, 😭, 😤, 🤯, 👀, 💯, ❤️, 👍, 🤡, 🤨, etc.)
  - `07_color_presets/` (`presets.json`: `aayush_vibrant`, `purav_comedy_crisp`, `sourav_warm_family`, `triggered_reaction_pop`, `horror_bw_flash`, `night_feast_rich`)
  - `08_voice_profile/voice.md` (synced to `~/.claude/youtube/voice.md` and `video-agent/voice.md`)
- **Multi-Creator Editing Standard (Aayush Sapra + Purav Jha + Triggered Insaan + Sourav Joshi):**
  - Fuse `1.0s–2.2s` micro-cuts, `snap_zoom` hooks, whip-pan horizontal motion-blur transitions (`Purav Jha` style), tight upper-third face framing + emoji/meme pops (`Triggered Insaan` style), warm family highlights (`Sourav Joshi` style), and subtle **frame-change transition SFX** (`04_transition_sfx/`) in micro-pockets (`0.0s–0.22s` before speech or at cut boundaries without drowning vocals).
- **Authentic Delhi / Nangloi Comedy & Storytelling Voice (`voice.md`):**
  - Creator is from **Delhi (Nangloi side)** with village roots (`Milkipur`). Scripts, hooks, and voiceovers MUST sound like an energetic, witty Delhi/Nangloi boy talking to friends (*"सिस्टम हिल गया"*, *"तगड़ा कांड हो गया"*, *"पूरी भसड़ मच गई"*, *"एकदम कतई ज़हर"*, *"सीधा गेम घूम गया"*) — NEVER formal bookish Hindi or generic AI intros.
- **Pre-Publish Tool Gate:** Run `~/.agents/skills/yt-package/title.py` and `~/.agents/skills/yt-script/hookscore.py` alongside live YouTube India Auto-Suggest (`gl=IN&hl=hi`) before uploading.


## 76. Shayari / Emotional Reel Audio — Voice Only, No Background Music
- **Creator Correction (2026-12-01):** On the sad shayari reel the creator said *"sab sahi h bus background music hata do"* → BGM is NOT wanted under poetry/shayari content.
- **Rule:** For shayari, dard/emotional quotes, and poetry reels, deliver **voiceover only** (clean VO at ≈ -14 LUFS, True Peak ≤ -2 dBTP). Do NOT add piano/ambient BGM unless explicitly asked.
- **Keep Audio Editable Until Approval:** Always keep the standalone VO stem (`vo_final.wav`) so music can be pulled without re-rendering video:
  `ffmpeg -i master.mp4 -i vo_final.wav -map 0:v:0 -map 1:a:0 -c:v copy -c:a aac -b:a 192k -t <dur> out.mp4` → video bit-identical (verify with `-map 0:v -c copy -f md5 -`).
- **Silent Tail Check:** With BGM removed, confirm the post-VO tail; if it exceeds ~6s of pure silence, flag it to the creator (retention risk) and offer a trimmed length instead of silently exporting.


## 77. Zero Talking / Lip-Movement Clips in Voiceover Shayari & Emotional Reels
- **Strict Non-Talking Visual Rule ("bolte hue clip mat dalo yr jisme bol rha wo waise clip ni add kro dusri add kro"):**
  - In voiceover-driven Sad Shayari, Poetry, or Emotional Storytelling reels where AI/narrator voice speaks off-screen, **NEVER** select video segments where the creator's mouth is actively moving or speaking live vlog dialogue to the camera. Seeing unrelated lip flapping while a shayari voiceover plays breaks emotional immersion.
  - **Approved Visual Alternatives:**
    1. Frame-verified **mouth-closed** silent portraits (wistful sideways glances, slow calm eye contact, downcast reflective expressions, subtle half-smiles with lips closed).
    2. Quiet non-verbal human actions (walking silently, drinking slowly from a glass/cup, looking thoughtfully up at the evening sky).
    3. Poetic atmospheric B-roll (two cups of chai on a rustic wooden bench, lonely empty village paths, misty ponds, twilight fields).
  - Always inspect multi-timestamp frames across every chosen clip window (`0.5s` step checks) to guarantee zero lip movement before rendering.


## 78. Strict 100% Creator-On-Screen Mandate for Personal Shayari / Voiceover Reels
- **ZERO Non-Creator Filler B-Roll ("faltu seen bhi dal chai wala usme m nhu hu last m bhi m nhi hu"):**
  - In personal Sad Shayari, Motivational, or Attitude voiceover reels, **EVERY SINGLE CUT from `0.00s` through the final frame (`outro`) MUST feature the creator himself on screen**.
  - **Strictly Prohibited:** Object shots (cups of tea/food without creator), empty roads/paths, scenery-only B-roll, animals, or other people/strangers.
  - **Combined With Section 77:** All shots in Shayari/VO reels must be **BOTH** `100% Creator On-Screen` **AND** `100% Mouth-Closed / Non-Talking` (sideways calm gazes, mirror sitting shots, drinking silently from glass, slow quiet walks, soft reflective looks), using smooth `0.70x–0.85x` slow motion where needed to stretch short clean sealed-lip spans.


## 79. Pure Original Raw Clip Sourcing & No-Flash-Cut Smooth Emotional Pacing
- **NEVER Source From Edited Exports (`lv_0_*` / Rendered MP4s) ("raw clip uthani thi vlog edit hui usme se nhi"):**
  - Always slice source footage exclusively from original unedited raw camera clips (`VID2026...` in `DCIM/Camera` or `MyAlbums`).
  - Pre-edited CapCut/LightCut/rendered files (`lv_0_*`, `REEL_*`, `VLOG_*`) often carry baked transitions, flash frames, or hidden captions and MUST NEVER be used as source footage.
- **Zero Abrupt Flash-Cuts in Sad / Emotional Reels ("kuch clip aise bhi h ek dam aarhi h hat ja rhi sahi se kat ni kiya h"):**
  - Never insert choppy 1.0s–1.4s micro-cuts that flash on screen and vanish abruptly during emotional/shayari storytelling.
  - Keep every cut lingering smoothly between **2.5s and 5.0s** (`~7–9 cuts` over a 28–30s reel), sourcing long continuous mouth-closed spans from raw camera files so pacing feels unhurried, poetic, and natural.


## 75. 0–2s Bright Zoomed Frame + On-Screen Hook Text & 20–35s Viral Ceiling Rule
- **Analytics-Proven Retention Standard (Live `youtubeAnalytics v2` Findings):**
  - Comparing `@artrawvibe` winners vs `100`-view test stops:
    - `c5XpUCWaFNE` (`32s`, `1,053` views, `27` likes, `6` subs): `122.4%` at `1%` (`118.4%` at `10%` — instant replayable hook!) and `49.3%` overall average view percentage.
    - `Qw1We75GWuQ` (`13s`, `810` views): `76.3%` Shorts retention.
    - `AeOmZiH_qs0` (`45s`): Jumped `3x–6x` over `nQ0z51gTaQQ` (`24` v) & `ZU-vsm-z16o` (`53` v) reaching **`139` views & `3.6%` like rate (`5/139`)** overnight, proving shorter cuts unlock Phase-1 Shorts Seed Test.
- **Mandatory Visual Hook Upgrade for All Future Shorts (Breaking Past `150–1,000` Views to `10K–1M+`):**
  1. **Large, Bright, Tightly Cropped Subject in Frame 0.0–2.0s:** Never open on a dim dusk wide-angle shot where the animal/object is tiny (`<15%` frame height, like `short40_0.8.jpg`). Crop/punch-zoom `1.8x–2.5x` onto the subject + boost brightness/contrast so mute Shorts scrollers instantly recognize the shock action in `<0.5s`.
  2. **2–4 Word Bold On-Screen Hook Overlay in First 2.5s:** Add big high-contrast yellow/white Hindi+Hinglish floating text at top-center (`y ~ 260–340`, e.g., `"खेत में नीलगाय! 😱"`) during `0.0–2.5s` so silent scrollers stop swiping (`Stayed to watch >= 70%`).
  3. **Target `20–35s` Sweet Spot + Natural Loop:** Compress mini-vlog Shorts to **20–35 seconds** with zero slow bridges and an end sentence looping cleanly back into the opening visual (`>65–85%` retention needed for Wave-2 `10K–1M` push).

- **Commenter Identity Verification Rule (Never Assume Same Name = Vlog Character):**
  - Never assume a YouTube commenter's display name (e.g., `@SachinKumar-lt4xk`) is the same friend/family member featured in the video. Always keep replies to viewers warm and general (*"धन्यवाद भाई! ❤️🔥"*) unless the user explicitly confirms their identity.


## 80. Automatic Pre-Publish SEO Gate (No User Reminder Needed)
- **User Directive (2026-12-02):** *"set krlo jo jo h inko use kro ... aur set krlo aage se use krna h bina bole nujhe batana na pade"*
- **Active Linked SEO Skills (`~/.agents/skills/`):**
  - `yt-seo` (Query Test, First-2-Lines search snippet, `<= 15` disambiguation tags)
  - `yt-package` (`title.py` linter: `<= 58` chars desktop / `<= 40` char mobile hook check)
  - `yt-chapters` (`chapters.py` for long-form `>= 60s` videos)
  - `money-seo` (YouTube Platform-Native SEO + GEO alignment, linked from `~/.claude/skills/money-seo`)
- **Mandatory Automated Checklist Before Every Upload / Schedule / Metadata Edit:**
  1. **Query Test (`yt-seo`):** Define 3 real search queries from live YouTube India Auto-Suggest (`gl=IN&hl=hi`) and verify ALL 3 appear in **both** the Title and the **first 2 lines** of the Description.
  2. **Title Lint (`yt-package/title.py`):** Title `<= 58` chars (never > 60), core hook survives `40`-char mobile cut, zero fake clickbait, matches `voice.md`.
  3. **Clean Human Story Description (`video-rules.md` + `money-seo`):**
     - First 2 lines (~150 chars above `...more`) pack exact Hindi + Hinglish + English search intent naturally — **always weave low-competition trilingual long-tail phrases matching the actual video** (e.g., Hindi `गांव के जीवन का मिनी व्लॉग`, `मिट्टी के चूल्हे पर खाना`; Hinglish `gaon ki zindagi vlog`, `village daily routine vlog`, `gaon ka khana vlog`, `desi village cooking`, `gaon ki subah routine`, `mitti ke chulhe par khana`; English long-tail `rural India village life vlog`, `real village life India daily vlog`, `village food from scratch India`, `traditional village household work`, `countryside vlog India`). Only use `gaon ka ghar tour` / `village home tour India` when the video actually shows a home tour.
     - **STRICTLY BANNED:** Never include `🔎 Search Keywords:` comma-separated keyword dumps, never name-stuff unrelated competitor channels (`Sourav Joshi`, `Manoj Dey`, etc.), and never add `🎯 Related Searches` blocks.
  4. **Live Public Link Verification:** Before writing cross-video links into any description, query YouTube API `status.privacyStatus` for every linked video ID and **ONLY** link verified `public` videos + playlist `PLHZphYQUJVEI`.
  5. **10–12 Exact-Match Tags + Max 4 Hashtags:** Use 10–12 verified Auto-Suggest tags matching what is actually in the video (never add off-topic volume bait like `price in india` or `recipe` when the video is not a recipe). End with max 4 trilingual hashtags.
  6. **Creator-Owned Thumbnail & Schedule Protection:** Never overwrite custom thumbnails (`Rule 73`) and always preserve/verify `publishAt` when updating `snippet`.


## 81. Low-Sub Viral Village Shorts Blueprint (`viral-village-25s` — Measured 2026-12-03)
- **Measured Benchmarks via `yt-viral/swipe.py` + `steal` (`ffmpeg`/`ffprobe`/`showspectrumpic`):**
  - `UL4cyuczhe0` (`ajay village vlog`, `952` subs → **`946,793` views**, `107.94x` median): **`20.79s`**, **`26` cuts (`0.77s/cut`)**, **`-3.9 LUFS`**, Climax-First Seamless Loop (opens on snake climax `0.0s`, cycles morning in `15s`, ends back at snake `17.5–20.8s`), creator's own continuous fast voice, zero CTA/outro.
  - `q51q4LTKgYs` (`Little aviraj`, `8,580` subs / `1.05M` median → **`3,017,297` views**): **`27.41s`**, **`19` cuts (`1.37s/cut`)**, **`-5.9 LUFS`**, curiosity hook + reaction SFX on beats, zero CTA/outro.
  - `moVfCL8vUiE` (`Piyush Vlogs`, `18,600` subs → **`4,287,743` views**): **`19.97s`**, **`27` cuts (`0.71s/cut`)**, **`-6.3 LUFS`**, trending track + ultra-fast cuts, zero CTA/outro.
  - `WptrSzxloJA` (`Blogger Amit`, `209` subs → **`63,860` views**, `50.58x` median): **`28.05s`**, **`11` cuts**, creator's own voice + large high-contrast captions.
  - `XsnHft4IFJA` (`Suresh Rathod`, `13,600` subs → **`11,266,288` views**): **`52.83s`**, **`17` cuts**, opens on cooked mutton close-up (`0–3s`) before recipe prep.
- **Installed Style & Scanner Tools:**
  - Style spec: `video-agent/styles/viral-village-25s/STYLE.md` + `style.json`
  - Outlier scanner: `youtube_manager/viral_research_scanner.py` (`youtube_manager/reports/viral_swipe_report.md`)
  - Viral 25s renderer: `vlog_4shorts/viral_25s_engine.py`
- **Actionable Upgrades Applied & Pending User Confirmation on Legacy Conflicts:**
  1. **Target `20–28s` Climax-First Loop (`<= 32s` for mini vlogs; `45–53s` only for step-by-step mutton/chicken cooking)** with **`0.7s–1.3s` micro-cuts** (NEVER hold a static shot `> 2.0s` — e.g. 10s static gate clip causes swipe-away).
  2. **Mobile-Legible Captions (`Fontsize=90`, `Spacing=0`, `Outline=4.8`, `MarginV=380`)** + **`0.0s–2.4s` Bold Top-Center Hook Banner (`y=135`, pure Devanagari max 4 words)** instead of tiny `Fontsize=54`.
  3. **Single-Hook Curiosity Title (`<= 48` chars)** instead of 3 topics crammed into one title.
  4. **Crisp End-Climax Like Punchline Rule (User Directive 2026-12-03 — *"video pasnd ai tho 1 like tho banta h aisa kuch last m hona chshiye tha apne hisab se dalo"*):**
     - **NO mid-video `"LIKE NOW!"` popup** interrupting the middle of the story, and **NO slow 4.5s `"Like, Comment, Share"` goodbye card**.
     - Instead, keep a **brisk `1.6s–2.2s` natural punchline at the very end** over the final climax visual: *"वीडियो पसंद आई हो तो एक लाइक तो बनता है!"* + compact 3D Like badge overlay, flowing straight back into `0.0s` so viewers hit Like without killing the loop.
     - **TTS Pronunciation & Tail-Safe Trim Gate (2026-12-03):** Always write English words (`like`, `share`, `subscribe`) in English inside Hinglish Gemini TTS prompts (never `लाइक` which can garble/drop), trim with `-55dB` + `0.08s` tail pad (never `-45dB` which clips `"बनता है"`), and **inspect the `.wav` + Whisper transcript before rendering**.
     - **Phrase-to-Clip Frame Verification Gate (2026-12-03 — *"clip voice over ke hisab se ni h"*):** Before cutting any multi-visual scene, extract contact grids of all raw clips AND map **each exact Whisper phrase timestamp** (`start`–`end`) to the exact visually verified clip moment (`petrol bottle` on `"पेट्रोल डलवाया"`, `friends` on `"मित्रों से मिले"`, `crowded salon` on `"सैलून में भीड़"`, `shopping stall` on `"शॉपिंग"`, `friend shave` on `"डेंटिंग-पेंटिंग"`, `fresh look` on `"लाइक तो बनता है"`). Never guess clip contents or split a voiceover evenly without checking which phrase plays when.
     - **Approved Loudness & Voice Target for `viral-village-25s` Batches (Confirmed 2026-12-04 — *"sab krdo ap apne hisab se"*):** Upcoming `viral-village-25s` Shorts use **`-7.5 LUFS`** (`alimiter=limit=0.92`, True Peak <= `-1.0 dBTP`) + **Creator's Own Energetic Real Voice** (when clean raw recording exists; otherwise crisp tight narration with `<= 0.20s` silence gaps). Legacy `-14 LUFS` remains only for slow long-form tutorials.

## 82. Active Social Accounts & Meta System User Rules (Saved 2026-12-04)
- **ONLY 3 Automatable Accounts Exist — NEVER reference or target old second FB Page `Art_raw` (`115118501685866`):**
  1. **YouTube:** `Artraw Vibe` (`UC3_PsxKGKXR2GGkD2Hjknxw`) — full Data API v3 + Reporting API v1 (`youtube_manager/token.json`).
  2. **Facebook Page (ONLY 1 FB Page):** `Artraw Vibe` (`736724626198135`) — managed via Business Portfolio `Umesh Rawat` (`3589029317859774`) & permanent `SYSTEM_USER` `Artraw automation` (`122102143695566765`) stored safely in `meta_manager/.env` (`chmod 600`; **NEVER print or reveal token**). Full Reels/Video upload, scheduling (`scheduled_publish_time`), custom thumbnails, comments, and metadata access.
  3. **Instagram Business:** `@umesh.artraw` (`17841444729149200`) — direct Reels/media publishing (`cover_url`/`thumb_offset`, public HTTPS media URL required; **NO native future scheduling on IG Graph API**), comments read/reply, DMs read, and media/account insights.
- **Personal Facebook Profile:** Not automatable via Meta Graph API (platform-wide restriction; only FB Pages & IG Professional accounts work).
- **Pre-Schedule Duplicate Guard (FB/IG):** Before scheduling any short onto Facebook/Instagram, always check recent `/{page_id}/videos` and `/{ig_id}/media` so already-published reels (e.g., Dec 3 `2042994386381954` Doberman clip) are never accidentally duplicated.


## 83. Source-Footage Privacy Gate (Saved 2026-12-06 — self-caught during Nov-21 render)
- **Never publish a phone/screen shot without a full-resolution check.** 240px contact-sheet thumbnails hide OTPs/numbers; always extract the exact `ss` at `>= 540px` width before locking a visual.
- **Blocklist on screen:** phone numbers (`+91 …`), WhatsApp/Instagram "We've sent a code" messages, OTP digits, UPI IDs, chat contact names. If visible, pick another timestamp or clip — do not rely on blur/crop in the viral engine.
- **Verified Nov-21 case:** `VID20261121092434.mp4` @ `5.6s` / `12.2s` = WhatsApp verification message + friend's number; @ `9.5s` = `+91 9721750721` typed in Instagram's number field. Clean replacements: `@6.5s` (screen dark), `@10.2s` (laughing face), `VID20261121092231.mp4 @3.5s` (phone reflection only).


## Section 84: Mandatory AI Voiceover + Whisper Word-Level Gold Highlight (2026-12-06)
- **Never ship silent-caption-only vlogs.** If live creator speech is unavailable, add a natural, funny Desi/Delhi AI voiceover over the clean BGM bed before final export.
- **Captions must follow Whisper word timestamps, not average duration:** use Groq `whisper-large-v3` word timestamps, align each clean script word to actual speech, and dynamically highlight only the active word in bright gold (`#FFD700` / `&H00D7FF&`).
- Keep captions single-line, transparent (no box/ribbon), max 3 words per chunk, `Spacing=0` to protect Devanagari matras, MarginV `320-380`.
- After mixing, transcribe the final audio in 3 chunks and verify the wording matches the intended script before delivery.
- Privacy gate: no publishable phone numbers, OTP digits, WhatsApp verification messages, UPI IDs, or contact names on screen. Inspect phone-screen frames at full resolution and choose a safe timestamp/clip.

## Section 85: Zero-Overlap Caption Guarantee & Fresh Clip Selection (Saved 2026-12-08)
- **Strict Zero-Overlap ASS Dialogue Rule (`caption upar neche aarhe h` fix):** Never add tail padding (`+0.05s`) onto the last Dialogue event of a chunk without clamping `End <= next_Dialogue.Start` on exact ASS centiseconds (`0.01s`). Overlapping chunk boundaries by even `10ms` triggers `libass` collision stacking (two caption lines appearing `upar-neche` on screen).
- **Anti-Recycling & Best-Only Raw Clip Rule (`clip bhi badlo ... purani clip jada ni use kro`):** Always explore fresh, previously unused `VID2026*.mp4` raw clips across ALL storage folders (`new vlog ji`, `29 nov`, `28 nov`, `24 nov vlog`, `morning...`, `DCIM/Camera`) rather than repeatedly recycling the same 5–6 overused clips across reels. Reject any frame with camera shake/motion blur, talking lips, chin/hair scratching, or random bystanders taking focus.

## Section 86: Permanent Standalone Reels Template (User Confirmed 2026-12-09)
- **Strict Scope (Reels vs Vlogs):** Whenever asked to create a **Reel** (`"reel bana do"` / motivational / shayari / voiceover reel), ALWAYS follow these hard defaults (while **Vlogs / Long-form edits** keep BGM 4–6% + Meme SFX silent-gap rules unless overridden):
  1. **Total Reel Duration:** Always **`20–22 seconds`** (`20.0s – 22.0s`).
  2. **Voiceover Window:** **`15–16 seconds`** (`15.0s – 16.0s`) of spoken voiceover with single-line zero-overlap word-synced Devanagari captions.
  3. **Extended Visual Outro:** Clips continue smoothly through **`20–22 seconds`** (clean `5–6s` visual grind/hero/closer after voiceover ends at `~15.5–16.0s`).
  4. **Audio Purity:** **ONLY Voiceover + Captions** — **ZERO BGM, ZERO SFX, ZERO extra sound effects**.

## Section 87: Standalone 16:9 Educational Explainer — English Voiceover, Fast Natural Pacing & Synced Captions (Saved 2026-12-11)
- **Scope:** Apply to standalone **16:9 landscape educational/cartoon explainers** like the ~60s, 5-scene Quicksand Myth vs. Reality prompt package. Do **not** replace saved Hindi/Hinglish voiceover defaults for vlogs, Reels, Shorts, or other formats; replacing a permanently saved language/persona preference requires explicit user confirmation.
- **Voiceover Language & Delivery:** Natural human **English** voiceover; energetic curious host; conversational contractions; short punchy sentences; snappy hooks; light wit; zero filler; clear diction; expressive but not cartoonish; not robotic or monotone; **not boring**; no artificial chipmunk acceleration. Target **~155–175 WPM**; keep **natural 1.0x tempo**; use micro-pauses only for emphasis; no long pauses or trailing dead air.
- **Fast Retention Pacing:** Keep scene durations from the user; within each scene use quick visual reveals, contrast, questions, surprises, and cause→effect momentum; avoid slow boring exposition; end scenes on a hook or payoff.
- **Synced Captions:** **Word-by-word karaoke synchronization to actual final voiceover timestamps**; no pre-highlight in silence; **2–3 short words per chunk**; single line; zero overlap; clamp `end <= next.start`; clear during verified pauses; sentence-case clean bold sans; transparent background/no banner box; active-word scale/pop; contextual accent colors only. Use **RED `#F04444`** for myth/danger/trapping and **GREEN `#22C55E`** for correct/safe/float keywords when relevant.
- **Safe Layout (16:9):** Bottom-center captions; reserve **bottom 12%** for captions, **top 8%** for badges/end cards, **left/right 5%** safe margins; keep key faces, hands, arrows, labels, and actions inside central safe area; never cover face/action; don't bake final captions into generated base images.
- **Sound Design:** Voiceover remains clean and dominant; no SFX over spoken words; place pops, whooshes, stings, and accent SFX only in verified silent micro-pauses; ambient/music ducks under VO if used; BGM only if requested. Include scene-specific SFX suggestions but don't force extras.
- **Accuracy Checklist:** Verify exact script wording, word-level timing, no caption clipping/overlap, no spoken SFX collision, no invented facts. For quicksand, verify buoyancy vs gravity, partial sinking rather than complete disappearance, shear/high-grip created by violent thrashing, real hazards (sun/exposure, hunger, dehydration, isolation, injury, predators where relevant), and calm lean-back/slow-move escape rather than panic thrashing.

## Section 88: No-Flicker Motion Animation & Rendering Standard (Saved 2026-12-11)
- **Motion Construction:** Never animate with sawtooth `%` loops that reset opacity/size/position; never hard-switch expression, limb, camera, caption, or overlay states at a threshold. Drive every motion channel through Remotion `interpolate()` / `spring()`; use numeric `intensity`, `calmLevel`, `panicAmount`, `calmAmount`, `phase`, and `progress`; keep `useCurrentFrame()` frames stable—do not artificially scale/accelerate frame time. Use smooth `sin` / easing curves, no `CSS transition` or `animation` in Remotion. Scene cuts at declared boundaries are intentional; in-scene flicker is not.
- **Caption Motion:** Keep exact voiceover timing; smooth chunk entry + active-word scale; clamp `end <= next.start`; avoid overlap; no popping/pre-highlight in silence; restore punctuation; verify rendered captions + exported SRT + audio wording. 
- **Frame Quality:** Render **lossless PNG**, not per-frame JPEG, before H.264; 16:9, CFR 30fps, 1920×1080 unless user overrides; verify `format.start_time=0`, `video.start_time=0`, `audio.start_time=0`, `has_b_frames=0`, frame count `duration * fps`, BT.709 yuv420p, no blank frames. Consider `keyint=30`, `keyint_min=30`, `sc_threshold=0`, `bf=0`, `faststart`.
- **Renderer Recovery:** Use `concurrency=1` if Chromium capture glitches/crashes; disable GPU rasterization, `run-all-compositor-stages-before-draw`, `disable-checker-imaging`, `disable-new-content-rendering-timeout`, SwiftShader; render only missing/flagged ranges `--frames=a-b,c-d,...`, merge by `element-XXXX`, resume `frames=N-total`, don't discard completed frames; verify no stale/compositor tile frames.
- **Flicker Scan:** Run no-blank + `max(stddev)>5`, blackdetect, and `motion_metrics.py`; compare `meanDelta`, p95, p99, `maxDeltaExcludingSceneCuts`, `relativeSpikeCount`, `topJumps`, frame-to-frame jumps; exclude declared scene boundaries; re-render suspect frames in isolation + MD5 match; reproducible ≠ automatically intentional without neighbor-context scene-crossfade check. Do not claim `freezedetect` clean unless actual scan returns zero; FFmpeg `freezedetect=n=0.002` can flag subtle smooth motion; `n=0.01` only measures change under noise threshold.
- **Quicksand Fix Result:** sawtooth ripple + panic boolean jumps + speed modulation + JPEG shimmer + abrupt overlays removed; measured mean **4.512→1.088**, p95 **46.006→3.486**, p99 **50.915→4.985**, max non-cut **52.369→6.452**, spikes **84→6**, blank **0**. All verification + Gallery byte-copy + media scan passed.

## Section 89: Village Vlog Shorts — 3-Second Peak Action Hook, Zero Filler & Single-Story Focus (Saved 2026-12-12)
- **Scope:** Applies to **Village Vlog Shorts** (user directive: *"ye mere vlog ke liye naya niyam h yaad rakhna"*).
- **Mandatory Rules:**
  1. **First 3 Seconds (0–3s) = Most Interesting Action Hook:** Immediately open with the single most exciting/high-retention moment from the footage (e.g., catching fish) inside the first **3 seconds**. Do not bury the hook behind slow greetings or setup.
  2. **Cut All Filler Completely:** Ruthlessly remove unnecessary talking (`faltu baat-cheet`), travel/walking footage (`travel`), and pointless intro/build-up (`bina matlab ki bhumika`).
  3. **Single-Story Focus (Anti-Drop-Off):** Keep the entire Short laser-focused on **one single cohesive story** so viewers don't get confused or drop off mid-video.
- **Conflict Note (Pending Explicit User Confirmation — Do Not Silently Delete Older Rules):**
  - Older rules that may conflict when editing a single Village Vlog Short:
    - `Section 3`: Creator face shown right at the start (`2.5s–3.5s`).
    - `Section 9 / 14`: Multi-scene `5s–7.5s` teaser highlight openers.
    - `Learning Record 004` / `Section 10`: Keeping all side moments & travel strictly in chronological order (`"koi part miss na kro"`, `75s–99s` episodic cuts).
  - Until the user confirms overriding them globally, follow Section 89 for Village Vlog Shorts as requested and confirm before dropping any older rule permanently.
