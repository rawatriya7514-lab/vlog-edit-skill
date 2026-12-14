# Self-Improving Memory Log (LEARNINGS.md)
*Continuous learning log of user corrections, root-cause analyses, and permanent solutions.*

---

## Learning Record 001: Meme Sound Effect Overlapping Dialogue
- **Date:** 2026-11-18
- **User Correction:** "meme sound effect apne voice over ke beach meri clip voice ke beach m dali hui h sahi kro yr meme sound effect khali jaga m dalna" / "meme sound effect bilkul use ni kra silent seen bahut h rasan lene ja rhe iske baad meme sound effect hona tha"
- **Root Cause:** SFX timing logic placed meme sound effects at fixed timestamps or during narrator voiceovers, clashing with spoken words and garbling the audio.
- **Permanent Solution:**
  1. Inspect voiceover and dialogue speech boundaries before placing SFX.
  2. Restrict SFX placement strictly to silent gaps (`khali jagah`) immediately following punchlines.
  3. If there is no gap, skip the SFX entirely. Never overlap speech.

---

## Learning Record 002: Face Framing vs Face Scratching
- **Date:** 2026-11-18
- **User Correction:** "part 1 muh khuza rha hu jada der dekha diya suru m 5 sec pr aise aise chize na rakhe sahi seen rakhe" -> then "mera face bilkul hata diya thoda sa dekhana tha face surur m face khuzate hua ni dekhana tha but"
- **Root Cause:** Overcorrection: First, awkward chin/face scratching was shown for 5s; when asked to remove it, the editor removed the creator's face entirely from the opening clip.
- **Permanent Solution:**
  1. Extract frames from the start of the video.
  2. Keep 2.5s to 3.5s of the creator looking at the camera and smiling.
  3. Trim precisely at the exact frame before the hand raises to scratch the chin/face.
  4. Never delete the entire face hook; preserve the clean portion.

---

## Learning Record 003: Video Scene Context & Visual Analysis
- **Date:** 2026-11-18
- **User Correction:** "mutti ke chule pr ni ban rha h clip bhi anylase kra ko usme kya h kya ni"
- **Root Cause:** Scriptwriter assumed village cooking is always on a mud stove (`mitti ka chulha`) without visually inspecting the video frames, which actually showed a modern LPG gas stove.
- **Permanent Solution:**
  1. Extract sample frames with ffmpeg and inspect them before writing any voiceover or title.
  2. Accurately reflect visible equipment and environment (e.g. gas stove, Kaitha fruit, sugarcane, Mithu parrot).

---

## Learning Record 004: Missing Story Clips & Essential Moments
- **Date:** 2026-11-18
- **User Correction:** "abbi bhi bahut clip seen mising h chai wale ankal hath dekha kr hii krte h wo ni h na gane wala seen dala h sahi se kro yr... 4 part m mama ke yaha se apne ghr ka safar sunny bhaiya aur nandu bhai ke saht... short badi ho jai chalega koi part miss na kro"
- **Root Cause:** Trying to fit everything under 60s caused key character moments (chai uncle waving, Sunny singing, chowmein eating) to be trimmed away.
- **Permanent Solution:**
  1. Categorize all raw footage into character moments, action moments, and transitions.
  2. If raw footage has rich story elements, expand Shorts length up to 75s–99s or split into 5 distinct cohesive parts rather than omitting fun moments.

---

## Learning Record 005: Hindi Subtitle Font Rendering (Tofu Glyph Bug)
- **Date:** 2026-11-18
- **User Correction:** Hindi subtitles showing broken glyphs or empty square boxes (`□`).
- **Root Cause:** Single font fallback failing on mixed Devanagari Unicode conjuncts.
- **Permanent Solution:**
  1. Always use verified Devanagari font `NotoSansDevanagari-VF.ttf` / `NotoSansDevanagari-Bold.ttf`.
  2. Implement dual-font chunking or pre-tested font styling in FFmpeg drawtext/ass filters.

---

## Learning Record 006: Balanced Audio Mix & Smart Ducking
- **Date:** 2026-11-18
- **User Correction:** Voiceover overwhelmed raw clip dialogue, or BGM drowned out punchlines.
- **Root Cause:** Static volume levels applied uniformly across the entire track.
- **Permanent Solution:**
  1. Raw speech audio: `145%`
  2. AI Voiceover: `140%`
  3. BGM: `4% - 6%`
  4. Dynamic ducking: Drop raw clip audio to 20-25% ONLY while AI Voiceover is playing.

---

## Learning Record 007: Part 1 Specifics - Dual Highlight Teaser, Scooty Dog Turn & Uncut Chai Uncle
- **Date:** 2026-11-18
- **User Correction:** "khali part 1 sahi kro chai wale chai hath dekha kr hey krte h wo seen suru m rkho pura jitna sec ja bhi ho maine bola h sir hey krdejiye tho chai wale bhai sunn ni pata wo bolte h chai phir se bolte h ham hay krdijjoye tho wo hey krte h suru m jab nikalte h tho scotty pr kutte ko lgane wali hoti h scotty modte same wo bhi rakho meme sound effect bhi higylight m 2 seen rakho hey wali jo chai wale bahiya hii krte h camre m dekh kr /storage/emulated/0/DCIM/MyAlbums/new vlog ji/VID20261116090823.mp4 ye aur ye /storage/emulated/0/DCIM/MyAlbums/new vlog ji/VID20261116085458.mp4 isme 5 sec ke baad ye dono higlight m rakho"
- **Root Cause:** Previous cut placed only 1 snippet as highlight, missed the dog close call at 5s+ on scooty departure, and didn't include the full uncut chai uncle interaction with the camera wave (`VID20261116090823.mp4`).
- **Permanent Solution:**
  1. Highlight opener: Place two teasers back-to-back:
     - Teaser 1: Chai uncle camera wave (`VID20261116090823.mp4`).
     - Teaser 2: Scooty turning almost hitting dog (`VID20261116085458.mp4` after 5s) with punch SFX.
  2. Scooty Departure scene: Use `VID20261116085458.mp4` (5s to 13.5s) to retain the near-miss with the dog, laughing, and "गालियां पड़ेंगे कमेंट में!", placing meme SFX right in the empty pause.
  3. Chai Shop scene: Keep the full uncut 10.0s sequence (`VID20261116090812.mp4`) followed by the 2.5s wave (`VID20261116090823.mp4`), never cutting the natural dialogue.

---

## Learning Record 008: Strict Timestamp Chronology, Face Mission Voiceover & Like Popup Badge
- **Date:** 2026-11-18
- **User Correction:** "voice over ni dala yr isme aur 5 sec ke baad jab mera face aata h tho voice over dalo aaj ham ja rhe rasan lene saht m subha ka nasta pani bhi krlege aise 40 sec pr voice over aarha clip voice ke upar ye part pehle hona chahiye tha aage oeche krdiya time stemp ke hisab se kro orgnis video pasan aarhi h usne rasta dekha do back camra se kra hua like zaruru kre ek like icon popuo krwadena saht m sahi kro oart 1"
- **Root Cause:**
  1. Face intro lacked the specific morning mission voiceover.
  2. The road ride and Like CTA were placed late (~40s) after the ration shop scene, violating recording time order and placing voiceover over live clip speech.
  3. Mid-video Like CTA lacked the requested back-camera road POV and visual Like popup badge.
- **Permanent Solution:**
  1. Add dedicated TTS voiceover (`p1_face_mission.wav`) on creator face: *"आज हम जा रहे राशन लेने, साथ में सुबह का नाश्ता-पानी भी कर लेंगे!"*.
  2. Reorganize scenes in strict chronological order according to camera recording timestamps (08:54 -> 08:56 -> 09:00 -> 09:03 -> 09:04 -> 09:07 -> 09:08 -> 09:10 -> 09:13).
  3. Use `VID20261116090038.mp4` (back camera POV of road ride) for the Like CTA with a popup badge (`👍 LIKE !`).

---

## Learning Record 009: Triple Opening Highlights & Monkey/Langur Scene Integration
- **Date:** 2026-11-18
- **User Correction:** "monkey wala seen sahi se dekho wo bhi interted h wo bhi higlight m add krdo 3 highligh ho jaige sahi se dekhna monekey wala seen bhi video badi krdena cahhe"
- **Root Cause:** In `VID20261116090038.mp4`, monkeys/langurs are sitting and walking across the dirt path right in front of the scooty while creator talks live about the jungle tension ("कुत्ते से लड़ाई होने वाली है गाइस..."). This engaging wildlife moment was previously omitted from the opening highlights and main narrative.
- **Permanent Solution:**
  1. Add a 3rd opening teaser highlight (`VID20261116090038.mp4` ss=0.5s, dur=3.0s) showing the langur looking right into the camera with `what` SFX, making 3 opening teaser highlights in total.
  2. In the main chronological narrative, include the full monkey encounter clip (`VID20261116090038.mp4` ss=0.0s, dur=5.5s) right during the village scooty ride before the ration store scene.
  3. Expand total Short duration comfortably (~84s) without rushing or dropping any story elements.




---

## Learning Record 010: Contextual In-Between Voiceovers & Dialogue Preservation
- **Date:** 2026-11-18
- **User Correction:** "voice over bhi dalo beach m beach m jaga lage dalna chliye seen ke hisab se sahi se narural human hindi m"
- **Root Cause:** Earlier cut had voiceover only at intro and mid Like CTA, leaving narrative progression scenes without engaging storytelling commentary.
- **Permanent Solution:**
  1. Add 4 natural human Hindi voiceovers generated with Gemini TTS (`Puck` voice) for key storyline beats:
     - Ration store queue & bag placement (`p1_ration_store.wav`)
     - Quota items: Chane ki daal & badam shake (`p1_chana_badam.wav`)
     - Arrival at Madan tea tapri (`p1_chai_tapri.wav`)
     - Chai drinking swag (`p1_vishal_tea_swag.wav`)
  2. Maintain 100% uncut live audio for character interactions (Chai uncle wave & dialogue, Scooty dog turn dialogue, Monkey road dialogue).
  3. Ensure meme SFX is timed strictly in the silent pause after voiceover completes.

---

## Learning Record 011: Ration Shop Dialogue Preservation & Bell Chime on Like Popup
- **Date:** 2026-11-18
- **User Correction:** "45 sec pr clip wali voice rehnede jo batata h yaha dal milti aur bhi jo baatata h sab batame do monkey wala seen m bhi clip voice rehenedo aur uske baad ek road ki clip add krke like wala emoji icon likha ai pop up ho sound ke saht belln jaisa phir wahi se sara waise he jaisa h"
- **Root Cause:**
  1. Synthetic TTS covered the creator's real speech at ~45s where he listed daal and other quota items.
  2. The Like CTA used `funny_laugh` sound instead of a bell chime, and the popup badge was static.
- **Permanent Solution:**
  1. Preserved 100% raw audio (`orig_vol: 1.45`, no TTS) for ration clips (`VID20261116090420.mp4` ss: 13.5 and 22.5), allowing creator to explain the full humorous list of items in his authentic voice.
  2. Maintained raw speech for monkey scene (`VID20261116090038.mp4`).
  3. Generated `bell_ding.wav` and dynamic popup (`enable='gte(t,2.8)'`) for the Like badge on the road ride clip.

---

## Learning Record 012: Full Monkey Drama Inclusion & Custom 3D Like Badge Overlay
- **Date:** 2026-11-18
- **User Correction:** "like likha aya h wo bhi bade m hatao ye use kro /storage/emulated/0/Download/pngtree-3d-facebook-like-icon-on-white-background-png-image_16098355.png pop m" & "monkey wala seen pura dalo"
- **Root Cause:**
  1. The monkey scene was trimmed down to 5.5s, cutting off the creator's live suspense and dog comedy.
  2. The Like popup rendered large text "LIKE !" inside a red rectangle instead of using the user's preferred 3D graphic asset.
- **Permanent Solution:**
  1. Extended monkey scene to full 30.0s sequence (`VID20261116090038.mp4` ss: 0.0 to 30.0) with authentic live dialogue.
  2. Replaced the text badge with the user's 3D Like icon (`USER_LIKE_ICON`), rendering a clean, text-free 3D thumb pop-up.

---

## Learning Record 013: Applying Full Production Standards to Part 2
- **Date:** 2026-11-19
- **User Correction:** "part 2 sahi kro aise he"
- **Root Cause:** Part 2 was still using legacy draft parameters: single 2.0s teaser, synthetic TTS covering authentic animal standoff speech, missing creator face intro hook, broken text subtitles ("गन" typo), static Like CTA with laughing SFX instead of the 3D Like Icon with bell chime.
- **Permanent Solution:**
  1. Implemented Triple Opening Highlights with punchy SFX (`vine_boom`, `omg`, `what`).
  2. Added clean Creator Face Hook with mission voiceover (`p2_face_mission.wav`).
  3. Restored 100% uncut authentic live speech at 145% volume across all dialogue scenes (*"तो कुत्तों से लड़ाई"*, *"डर लग रहा है"*, *"आगे तो बंदर बैठे हैं जाऊंगा तो भून देंगे"*, *"नामर्द डॉगी"*).
  4. Integrated dynamic 3D Like Icon pop-up (`pngtree-3d-facebook-like-icon-on-white-background-png-image_16098355.png`) with `bell_ding.wav` notification chime on road ride POV.
  5. Strictly enforced meme SFX placement in silent gaps after speech.

---

## Learning Record 014: Episodic Progression - Advancing Part 2 Beyond Part 1
- **Date:** 2026-11-19
- **User Correction:** "ye sab tho part 1 m hi gya tha yr aage ka banana tha"
- **Root Cause:** Part 2 mistakenly re-edited the monkey/dog standoff, which had already been fully resolved and included in Part 1.
- **Permanent Solution:**
  1. Advanced Part 2 strictly to the next chronological adventure: the Jungle Kaitha Fruit Hunt & Fresh Sugarcane Harvest (`VID20261116092514.mp4` to `VID20261116094650.mp4`).
  2. Preserved 100% uncut real dialogue at 145% volume (*"100 गुम्मा मारे फिर भी नहीं गिरा"*, *"हाथ बोल गए हिलाते-हिलाते"*, *"वाह गिरा बे गिरा!"*, *"गन्ने की खेती"*).
  3. Integrated 3 Highlights opener, clean creator face hook, 3D Like Icon popup with bell chime, and outro CTA.

---

## Learning Record 015: Dual Killer Highlights & Absolute Meme SFX Speech Isolation
- **Date:** 2026-11-19
- **User Correction:** "1st higlitight bekar h kuch h bhi nhi usme baki bhi sahi kro voiceover aur dalo comcapt samjh kr hamari bhi rahe kahi kahi funny way m krna h 2 higlight rakho ache ache taki log ruke puri video dekhe ache se kro meme sound effect voice aur clip voice ke upar ni hona chaiye awaj daab jati h sahi se kro meri requerment dhiyan m rakhte hua"
- **Root Cause:**
  1. Highlight 1 (`VID20261116093021.mp4` ss 103.0) was visually obscure/blurry and lacked high-impact punch.
  2. Part 2 lacked dedicated context voiceover on the Kaitha tree discovery beat, making the fruit hunt concept feel abrupt.
  3. Meme SFX was triggered in scenes with continuous speech or dialogue, suppressing/drowning out ("awaj daab jati h") the creator's voice and TTS.
- **Permanent Solution:**
  1. Replaced weak teaser with exactly TWO killer highlights:
     - Highlight 1: "100 गुम्मा मारे फिर भी नहीं आया! 🪨" (Creator hilarious face dialogue shouting) + `vine_boom` (0.0s).
     - Highlight 2: "गाँव में गन्ने की असली खेती! 🎋" (Lush sugarcane field harvest) + `omg` (0.0s).
  2. Added rich context voiceovers (`p2_tree_discovery.wav`, `p2_jungle_entry.wav`, `p2_face_jungle_mission.wav`, `p3_sugarcane.wav`) while ducking raw audio to 25%.
  3. Preserved 100% uncut real funny dialogue at 145% volume across all comedy moments (*"100 गुम्मा मारे"*, *"हाथ बोल गए"*, *"वाह गिरा बे गिरा"*, *"गन्ने की खेती"*, *"गन्ना चूसना"*).
  4. Enforced absolute SFX speech isolation: set `sfx: None` across all speech scenes, eliminating any possibility of voice suppression.

---

## Learning Record 016: Ground Fruit Smash, Transition Noise Fix & Dead Air Elimination
- **Date:** 2026-11-19
- **User Correction:** "33 sec pr khali part h kuch ni h jisme aur missig bhi h kuch seen jsime sab dalo yr time stamp se faltu seen na rakho sahi sahi seen rakho funny way voice over seen dslo ek seen jamen pr ketha patak kr thodte h wo bhi nhi h sahi kro highlight m bhi kuch ni krb beakr h ganne ka khent h booring sa na voice over h sahi kro sab" & "seen change hone pr noice aarhi h ek do jaga" & "clip voice bhi rakho kahi kahi thoidi bshut inteelrted funny part m"
- **Root Cause:**
  1. Scene 5 had 5 seconds of silent camera shake after a short line, creating dead air at ~33s.
  2. The signature moment of throwing/smashing Kaitha on the ground (`ss: 231.0`) and the witty "Golu bhai city boy / Dilli Mumbai" banter (`ss: 125.0`) were omitted.
  3. Highlight 2 was a static sugarcane field shot without narration or action.
  4. Audio concatenation with `-c copy` caused AAC timestamp/priming clicks/pops at scene boundaries.
- **Permanent Solution:**
  1. Replaced dead-air shaking scene with two high-value comedic scenes: Golu bhai city praise (`ss: 125.0`) and Smashing Kaitha on the ground (`ss: 231.0`).
  2. Replaced the boring sugarcane highlight with the explosive ground smash (`ss: 231.0`) + `omg` SFX.
  3. Preserved authentic witty clip dialogue at 145% volume.
  4. Added segment-level audio microfade (`afade=t=in:ss=0:d=0.02,afade=t=out:st=dur-0.03:d=0.02`) and re-encoded master audio to continuous AAC (`-c:a aac -b:a 192k`), completely eliminating cut-boundary transition pops.

---

## Learning Record 018: Censor Beep for Expletive, Nature Trek Start & Village Sugarcane Hospitality
- **Date:** 2026-11-19
- **User Correction:**
  1. "localhost band kro khud se edit kro"
  2. "/storage/emulated/0/DCIM/MyAlbums/new vlog ji/VID20261116092751.mp4 iss clip 15 sec ke se dalna thodne wala seen aur jab sada nikalta h tho gali bhi h wo beeo krdena 23 sec pr h gali aobe hisab se dekh lena"
  3. "higlight ke baad yaha se suru krna h iss clip ke /storage/emulated/0/DCIM/MyAlbums/new vlog ji/VID20261116092514.mp4 20 sec se jo like krme wala beach m bolata h jate hua bhi dekbo alna"
  4. "/storage/emulated/0/DCIM/MyAlbums/new vlog ji/VID20261116093642.mp4 ye bhi dalo voice ke saht finali itni menat ke baad 2 kheta mila"
  5. "gane wala seen bhi sahi se repersent kro bina jane hamko bula kr ganne dete h pyar prem ko apreset krna h aata hua dekhna h gaow ke log dekhnaa h jo kaam kr rhe h aur gaana thote aur khate hua"
- **Root Cause:**
  1. Part 2 lacked the comedic rotten fruit discovery moment where the creator broke the first Kaitha only to find it spoiled, containing an unbleeped expletive.
  2. The adventure start was missing the genuine walking banter from `VID20261116092514.mp4` at 20s ("नेचर के टूर में जा रहे हैं वो भी आपको दिखाते हैं!").
  3. The victory moment of showing the two hard-earned fruits (`VID20261116093642.mp4`) was missing.
  4. The sugarcane sequence didn't highlight the heartwarming village culture: farmers working in the fields generously calling over complete strangers and gifting them fresh sweet sugarcane out of pure love.
- **Permanent Solution:**
  1. Localhost server cleanly terminated.
  2. Added Scene 1 starting directly at `VID20261116092514.mp4` ss 20.0s (dur: 6.0s) with live nature walking dialogue.
  3. Added Scene 2 with `VID20261116092751.mp4` ss 15.0s (dur: 11.0s), showing the breaking attempt, rotten fruit discovery, and an automated 1000Hz censor beep masking the expletive precisely at `t = 8.8s - 9.4s`.
  4. Added Victory Scene (`VID20261116093642.mp4`, 4.12s) with celebratory voiceover (`p2_victory_2kaitha.wav`: *"फाइनली इतनी मेहनत और 100 गुम्मे मारने के बाद दो ताज़ा कैथा मिल ही गया भाई!"*).
  5. Re-architected Sugarcane Sequence into 3 narrative beats:
     - Approaching the lush field (`VID20261116094145.mp4`, 7.0s) with hospitality voiceover (`p2_sugarcane_hospitality.wav`: *"जंगल से निकलते ही गाँव वालों ने हमें आवाज़ दी और खेत का मीठा गन्ना खिलाने के लिए बुलाया!"*).
     - Village hospitality & farmers working (`VID20261116094212.mp4`, 10.5s) with authentic live dialogue (*"गाँव का प्यार-प्रेम देख सकते हो आप... बिना जाने ही हमको बुलाकर गाइड दिया जा रहा है... गाँव का प्यार-प्रेम है!"*).
     - Breaking and chewing fresh sugarcane (`VID20261116094455.mp4`, 7.5s) with live crunch and masti.

---

## Learning Record 019: Highlight 2 Victory Reveal & 5-Second Mission Voiceover
- **Date:** 2026-11-19
- **User Correction:** "5 sec ke baad voice over bhi dalo aaj ham lo ja rhe ketha ki talsh m higligt m 2 ketha mila h wo dekho 2nd hoglight m"
- **Root Cause:**
  1. Highlight 2 was previously showing a ground slam, whereas the user specifically wants the 2nd opening teaser to show the reward of the entire vlog: finding the 2 rare Kaitha fruits (`VID20261116093642.mp4`).
  2. The start of the main story at 5.0s lacked the explicit mission statement voiceover explaining the goal of the expedition to the viewer.
- **Permanent Solution:**
  1. Updated Highlight 2 (from 2.5s to 5.0s) to `VID20261116093642.mp4` ss 1.0 (dur: 2.5s) showing the 2 Kaitha fruits + `omg` SFX.
  2. Added dedicated voiceover `p2_story_start_mission.wav` (*"आज हम लोग जा रहे हैं जंगल में देसी कैथा की तलाश में!"*) on Scene 1 (`VID20261116092514.mp4` ss: 20.0s, dur: 6.0s) starting right at the 5-second mark, with smart audio ducking.

---

## Learning Record 020: Audio Denoising, Peak Limiter Anti-Clipping & Single File Export Rule
- **Date:** 2026-11-19
- **User Correction:**
  1. "noice aarhi yr"
  2. "aur hanesh 1 video deni h do ni"
- **Root Cause:**
  1. Outdoor camera audio boosted to 145% amplified background wind rumble (<80Hz) and high-frequency camera mic hiss (>11kHz).
  2. Mixing boosted raw dialogue (145%) + TTS (140%) + SFX (115%) without a peak limiter led to severe digital clipping (>10,800 clipped samples in Scene 2), producing harsh crackle, static, and distortion noise.
  3. Decoding Gemini TTS WAV files with `-f s16le` treated RIFF header bytes as audio samples, creating a 13,000-unit static click at the start of each speech line.
  4. 1000Hz censor beep was at 1.20 volume, causing piercing high-frequency screech.
  5. The pipeline created duplicate export files (`_KUTTE_SE_MAHAYUDH.mp4` and `_JUNGLE_KAITHA_HUNT.mp4`), cluttering the user's gallery when they strictly require exactly 1 video.
- **Permanent Solution:**
  1. Added `highpass=f=80,lowpass=f=11000,afftdn=nr=12:nf=-30` to raw camera audio to eliminate wind noise and mic hiss while keeping human voices punchy.
  2. Added lookahead peak limiter `alimiter=limit=0.90:level=false:attack=5:release=50` to the master audio mix, ensuring 0 clipped samples and clean distortion-free sound.
  3. Cleanly re-encoded all TTS WAV files preserving native RIFF headers with gentle microfades, eliminating static clicks.
  4. Reduced censor beep volume to `0.65`.
  5. Strictly enforced single-file export (`VLOG_PART2_JUNGLE_KAITHA_HUNT.mp4`), deleted all duplicate files from storage, and updated Android Media Scanner.

---

## Learning Record 021: Mission Voiceover Scene Dead Air Trim at 8s Mark
- **Date:** 2026-11-19
- **User Correction:** "aaj ham ja rhe dasi ketha ki talas m susu m phir 8 sec ke baad khaki h wahi se trim krdo wo clip"
- **Root Cause:**
  - Scene 1 (`VID20261116092514.mp4` ss 20.0s) was previously set to 6.0s duration. Since Highlights 1 & 2 run for 5.0s, the mission voiceover finished at ~8.3s, leaving 2.7s of dead air / empty walking before Scene 2.
- **Permanent Solution:**
  - Paced `p2_story_start_mission.wav` to 3.2s and trimmed Scene 1 duration strictly to 3.3s.
  - The scene now cuts right at the 8-second mark (`8.3s` in master video), transitioning immediately into Scene 2 (breaking the Kaitha) with zero trailing dead air.

---

## Learning Record 022: Sugarcane Stalk Breaking Scene & Full Eating Dialogue Preservation
- **Date:** 2026-11-19
- **User Correction:** "ganna khane wala seen pura bi h last m kuch bolte bhi h aage wo pura rakho aur ganne thodte h jo wo seen bhi dalo"
- **Root Cause:**
  - The sugarcane eating clip (`VID20261116094455.mp4`) was truncated to 7.5s, cutting off the punchline dialogue: *"गाँव का गन्ना है भाई, शहर का नहीं जो दवाई मिलाई जाएगी... जो एक बार चूसेगा, चूसते ही रह जाएगा!"*
  - The physical action of breaking and snapping sugarcane stalks from the ground was missing between the farmer guidance and eating scenes.
- **Permanent Solution:**
  - Added sugarcane stalk breaking scene (`VID20261116094345.mp4` ss 5.0, dur 8.5s) with live dialogue (*"परमिशन ले ली है भाई पीएम से... ये वाला पेड़ा छोड़ दीजिए... हमें दे यार!"*).
  - Extended sugarcane eating scene (`VID20261116094455.mp4` ss 0.0, dur 13.8s) keeping 100% of the live dialogue uncut through the final compliment (*"जो एक बार चूसेगा, चूसते ही रह जाएगा!"*).

---

## Learning Record 023: 45s Dead Air Trim, 1:12 Funny Voiceover & Universal Silent Scene Rule
- **Date:** 2026-11-19
- **User Correction:** "1mim 12sec se voice dalo funny way m aur 45 sec ke baad khali h kat krdo baki sab thi jaha clip m voice na ho wahs ap voice over dal diya kro rules m bhi dalo ye"
- **Root Cause:**
  - At 45 seconds, Scene 6 had 3.8s of empty dragging footage after the ground smash dialogue ended.
  - In Scene 10, after the creator's live farmer-guidance dialogue ended around 1:12, the subsequent walking footage was silent and lacked narration.
- **Permanent Solution:**
  - Trimmed Scene 6 to 2.7s duration, cutting cleanly right at the 45-second mark as the speech ends.
  - Split Scene 10 into Scene 10A (5.8s live dialogue) and Scene 10B (5.0s with funny voiceover `p2_sugarcane_funny.wav`: *"फ्री का मीठा गन्ना देखकर गोलू भाई के मुँह में पानी आ गया, बोले—चल भाई, आज दबाके गन्ना चूसेंगे!"*).
  - Codified permanent rule: whenever a clip has no natural speech/dialogue, ALWAYS insert a funny/engaging voiceover or hook.

---

## Learning Record 024: Continuous 1:10 to 1:28 Sugarcane Funny Voiceover Arc
- **Date:** 2026-11-19
- **User Correction:** "1min 10 sec se 1 min 28 sec tak voiceover dalo funny way m"
- **Root Cause:**
  - Between 1:10 and 1:28, the sequence transitioned through entering the field, breaking stalks, and peeling sugarcane with teeth. While the physical actions were compelling, the viewer experienced audio gaps before the live speech punchline at 1:28.
- **Permanent Solution:**
  - Created a 3-part continuous comedic voiceover arc:
    1. Scene 10B (1:08–1:13): `p2_sugarcane_funny_1.wav` (*"फ्री के गन्ने का ऑफर मिलते ही हमारे कदम ऐसे भागे, जैसे बचपन में चोरी की बेर खाने भागे थे!"*).
    2. Scene 11 (1:13–1:21): `p2_sugarcane_funny_2.wav` (*"और खेत में घुसते ही गोलू भाई बोले—परमिशन सीधे पीएम से ले ली है भाई, आज जो सबसे मोटा गन्ना है वही तोड़ेंगे!"*).
    3. Scene 12A (1:21–1:28): `p2_sugarcane_funny_3.wav` (*"और फिर शुरू हुआ देसी जुगाड़—दांतों से छिलका उतारा और ताज़ा रस का असली मज़ा!"*).
  - Transitioned smoothly at exactly 1:28 into Scene 12B with the iconic live dialogue at 145% volume: *"गाँव का गन्ना है भाई, शहर का नहीं जो दवाई मिलाई जाएगी... जो एक बार चूसेगा, चूसते ही रह जाएगा!"*

---

## Learning Record 025: Faint Clip Audio Boosting & Clean Noise Gating Rule
- **Date:** 2026-11-19
- **User Correction:** "8 sec ka p4 clip chal rhi ketha ke bare m bataya ja rha jisme bahut kaam awaj us clip ki awaj tez kro memmory m bhi dalo koi clip m awaj kaam ho tho tez clean noice hata do"
- **Root Cause:**
  - In Scene 2 (`VID20261116092751.mp4` ss 15.0s, dur 11.0s, starting right at ~8.3s mark after opening hooks and trek intro), the creator introduces the Kaitha fruit and prepares to crack it open ("कहने का मतलब सुबह का टाइम है... अब इसको तोड़ते हैं...").
  - The creator's voice was recorded distant from the microphone with a mean volume of `-21.8 dBFS`, making speech hard to hear compared to surrounding loud clips.
- **Permanent Solution:**
  1. Boosted `orig_vol` for Scene 2 from `1.45` to `2.20` (+5.2 dB perceived loudness boost, bringing RMS loudness to -17.0 dBFS).
  2. Implemented dynamic noise suppression: whenever `orig_vol >= 1.8`, FFT denoiser automatically engages higher strength (`afftdn=nr=15:nf=-30` + `highpass=f=80,lowpass=f=11000`), totally silencing boosted mic hiss and outdoor rumble.
  3. Master limiter (`alimiter=limit=0.90:level=false:attack=5:release=50`) prevents transient distortion on stone smashes, guaranteeing 0 clipped samples.
  4. Codified permanent rule: whenever natural speech in any footage is low or faint, boost gain to 2.0x–2.3x with clean FFT noise reduction.

---

## Learning Record 026: 34-Second Happy Entry Meme SFX Placement
- **Date:** 2026-11-19
- **User Correction:** "34 sec pr jp m khush hoke aata hu waha sound effect do meme ka cloction m se seen se hisab se dal do"
- **Root Cause:**
  - In Scene 4 (`VID20261116093021.mp4` ss 102.5, dur 7.5s, master 27.8s to 35.3s), after stones knock down the Kaitha fruits ("वाह गिरा बे गिरा!"), the creator walks forward beaming with happiness at the 34-second mark.
  - The scene lacked a celebratory sound effect to punctuate the creator's proud comedic reaction.
- **Permanent Solution:**
  1. Configured meme sound effect `"wow"` at `sfx_delay: 6.0` (`sfx_vol: 1.10`) on Scene 4.
  2. Placed precisely at master timestamp `33.8s – 34.0s` in the natural silent gap, celebrating the fruit knockdown and happy creator entry.
  3. Lookahead limiter (`alimiter`) ensures peak amplitude stays below -0.9 dBFS with 0 digital clipping.

---

## Learning Record 028: Part 3 Expansion, Camera Wipe Cutout & Character Name Correction
- **Date:** 2026-11-21
- **User Corrections:**
  1. "missing h bahut sare seen sare seen ni h voice over aur dalo bada kro vlog"
  2. "nandu bhai anuj bhai bolo jasne ka seen" / "nandu bhai ki jaga anuj bhai bolna h"
  3. "chowmin laye sara batanedo mujhe ek seen banate hua bhi dalo aur jo missing h add kro sab clip"
  4. "ek seen m camra saf kr rha tha wo kut krdo"
  5. "mutton banate hua thoda dekho aur khante hua baki apne hisab se dekh lene"
  6. "meme voice over ke upar ni na clip voice ke upar baki aone hisab se dekh lena"
- **Root Cause:**
  - Part 3 was previously condensed to 74s, dropping the creator's full chowmein explanation (`165324`, `165353`), street stall roll making on tawa (`165547`, `165855`), and the night feast cooking and dining sequence (`220011`, `220930`, `221438`, `224239`, `232244`).
  - In `VID20261116171906.mp4`, the creator wiped the camera lens with a cloth during the first 4.5 seconds, which was included because playback started at `ss: 0.0`.
  - The character was previously mislabeled as "Nandu Bhai" instead of "Anuj Bhai".
- **Permanent Solution:**
  1. **Standardize Name:** Replace all subtitle and voiceover mentions of "नन्दू भाई" with **"अनुज भाई" (Anuj Bhai)**.
  2. **Camera Wipe Cut:** Start `VID20261116171906.mp4` strictly at `ss: 4.8s` after lens wiping finishes, jumping straight to clean visuals and dialogue.
  3. **Full Street Food Narrative:**
     - Preserve full uncut chowmein explanation (`VID20261116165324.mp4`, 11.5s) and carrying the packed polybag (`VID20261116165353.mp4`, 5.5s) at 145% volume.
     - Add the live stall cooking scene on the tawa (`VID20261116165547.mp4` / `165855`) and eating hot rolls (`VID20261116170535.mp4`).
  4. **Night Cooking & Feast Climax:**
     - Showcase pressure cooker setup on gas stove with mustard oil and spices (`VID20261116220011.mp4`).
     - Sautéing onions & secret masala explanation (`VID20261116220930.mp4`).
     - Fresh meat pieces added to cooker (`VID20261116221438.mp4`).
     - Cooker boiling/whistling & Anuj Bhai kneading soft roti dough (`VID20261116224239.mp4`).
     - Sunny's iconic comedy climax *"बड़े-बड़े टेंडर लेते हैं भाई!"* (`VID20261116221112.mp4`) with `wow` SFX in silent gap.
     - Final dining plate feast with rice, rotis, and rich gravy (`VID20261116232244.mp4`).
  5. **Audio Strictness:** Meme SFX placed strictly in silent gaps, never over speech or voiceover.

---

## Learning Record 029: Parrot Highlight Hook, Speech-Safe SFX, Chicken Making & Eating Focus, and Vocal Clarity
- **Date:** 2026-11-21
- **User Corrections:**
  1. "voice over dalo jaga jaga full fill kro"
  2. "suru m higlight bus parrot bolne wala rakho"
  3. "meme abbi bhi sahi se ni dala seen ke hisab se jo bol thr h uske upar asgya meme sound effect"
  4. "chicken wale m banate hua khate hus dekhna h bus baki chize sahi se dekho zarurui ji h"
  5. "meri voice clean ni aaehi h sahi kro aur bhi jo kami h sahi kro sab"
- **Root Cause:**
  - Highlights included speech clips with SFX (`vine_boom`, `omg`) at `0.0s`, clashing with dialogue.
  - Opening teasers had 2 scenes instead of exclusively spotlighting the talking pet parrot.
  - Chicken section included dragging prep clips (oil/chili, dough kneading) rather than focusing strictly on cooking and dining.
  - When AI voiceover was active, `orig_vol` was statically set to 0.25 across the whole scene, leaving the creator's live dialogue afterwards whisper-quiet and muffled. Additionally, raw audio lacked vocal EQ (presence boost and low-mid mud cut).
- **Permanent Solution:**
  1. **Single Parrot Highlight:** Use strictly the talking pet parrot hook (`VID20261116151206.mp4` ss 0.0 dur 2.8s: *"मिट्ठू बेटा... बोलो राधे-राधे! 🦜"*) with zero SFX over speech.
  2. **Zero SFX Over Spoken Words:** Omit SFX in continuous speech scenes or place strictly in verified empty gaps after speech ends.
  3. **Streamlined Chicken Chapter:** Retain active cooking in cooker (`221438`), Sunny's tender comedy climax (`221112`), and final dining plate feast (`232244`).
  4. **Dynamic Audio Ducking:** Drop raw audio to 20% ONLY during voiceover (`between(t, 0, tts_dur)`), instantly restoring full 145% during live dialogue.
  5. **Vocal Clarity DSP Chain:** Applied `highpass=f=100`, `equalizer=f=350:t=q:w=1.2:g=-3.0`, `equalizer=f=3200:t=q:w=1.2:g=4.0`, `equalizer=f=7000:t=q:w=1.5:g=2.5`, transparent `afftdn=nr=7:nf=-25`, and dynamic compand.
## [2026-11-21] Learning Record 030: Fast-Paced Viral Retention Pacing, Dialogue-Tail Cuts & Outro CTA
- **Incident:**
  1. The user noted an awkward scene loop at ~20s: courtyard was shown, then it looped back to standing outside the door ("20 sec ke baad seen dubara aarha h aagan m ghusa phir bahar ka seen aagya jab pehle dekhaya gya tha").
  2. The scene where Sunny bhaiya and Anuj bhai meet was truncated before the dialogue finished ("suru sunny bhai aur nandu bhaiya mile ye ni dala ye dalo").
  3. Pacing needed tightening: clips lingered after speaking ended ("seen m meri baat khatm hone pr kat kra kro koashi kro jaldi jaldi seen change ho boring na lage").
  4. User requested funny voiceover tone, uncut chowmein explanation, and a mandatory ending CTA asking to like, subscribe, and comment.
- **Root Cause:**
  - Sequence had duplicate courtyard clips (151100 ss 8.0 walk followed by 151100 ss 0.0 greeting).
  - Pacing had 2–3s of trailing silence after characters finished talking.
  - Scene 11 cut at 12.3s, cutting off creator introducing Sunny bhaiya at 12.8s.
- **Permanent Solution:**
  1. **Dialogue-Tail Cuts:** Trim scene dur immediately (0.2s padding) as soon as dialogue finishes.
  2. **Eliminate Redundant Walks:** Keep single clean entrance (151100 ss 0.0, dur 5.0s) directly into meeting family, then parrot.
  3. **Full Friends Meeting:** Use 171906 from ss 6.5s to 16.0s so creator says *"रोल खा के मज़ा आ गया... सन्नी भैया आ चुके हैं हमारे!"*.
  4. **Uncut Creator Food Story:** Let creator speak full chowmein monologue in 165324 from 3.95s to 14.3s without interruptions.
  5. **Humorous VO & Outro CTA:** Generate energetic, funny Desi voiceovers and mandatory closing CTA: *"अगर वीडियो पसंद आई हो तो ऐसे ही और देसी व्लॉग्स देखने के लिए लाइक और सब्सक्राइब ज़रूर करें, और वीडियो कैसी लगी कमेंट में ज़रूर बताएं!"*.
## [2026-11-21] Learning Record 031: Complete Parrot Vocalization, Mother Resting Spotlight, Horn Clean & Chicken Arc
- **Incident:**
  1. The parrot highlight was trimmed at 2.6s, cutting off before the parrot spoke back at 3.5s–6.0s ("suru ke higlight m parrot bol ha h parot bolte hua delhena h apne kat krdiya").
  2. The emotional core scene of showing mother resting was omitted ("main seen mummy ko ni dekahya dekho mummy ko aram kr rhi aise bol kr voice over dal kr").
  3. Road traffic horn noise in outdoor scenes was disturbing ("bacakgorund gadi ke horn noice aarhe h clean ni kra kro pls").
  4. Chicken cooking chapter started abruptly at Sunny's comedy line without showing the oil/masala cooking start ("chickan banate time suru m kat krdiya chota mota se aua h uss se pehele bhi tha wo kat krdiya").
- **Root Cause:**
  - Parrot response occurs at 3.55s–6.05s in 151206. Trimming to 2.6s clipped the parrot's response.
  - Mother is resting inside the room at 151100 (5.0s–11.0s), which was omitted in previous sequence.
  - Outdoor clips (131357, 150935, 171906) contained loud 2.8kHz vehicle horns that weren't notched.
  - 220011 (mustard oil & tadka) was omitted, making 221112 appear without cooking context.
- **Permanent Solution:**
  1. **Parrot Full Vocalization:** Set 151206 duration to 6.2s so both the creator's call and parrot's verbal response are shown on camera.
  2. **Mother Resting Scene:** Include 151100 (5.0s–11.5s) showing mother resting with dedicated warm voiceover: *"घर के अंदर जाके देखा तो मम्मी आराम कर रही थीं..."*.
  3. **Traffic Horn Notch DSP:** Applied  and  for road scenes.
  4. **Complete Chicken Arc:** Re-inserted 220011 (oil/red chili/cooker sizzle, 5.8s) before Sunny's tender comedy line (221112, 6.8s), followed by bhunai (221438) and feast (232244).

## [2026-11-21] Learning Record 032: Continuous Master BGM, Lossless PCM Splice & Distortion-Free Voice Headroom
- **Incident:** User reported audible noise/pops during voice playback and whenever scenes changed ("noice aarhi h voice sa ya kaho se seen chang hone pr").
- **Root Cause:**
  1. **Voice Distortion:** TTS audio files peaked at 0.0 dBFS. When multiplied by `tts_vol = 1.40`, audio was driven into +2.92 dBFS digital overdrive clipping, which the peak limiter clamped into raspy saturation distortion and sibilant harshness.
  2. **Scene Transition Noise:** BGM was mixed into each individual segment with `asetpts=PTS-STARTPTS`, causing the music to abruptly cut and restart from 0:00 at every scene cut (16 times across 106s). Furthermore, individual MP4 segments encoded with AAC introduced 23ms priming gaps and sample jumps (up to 11,419 sample jumps) when joined via concat demuxer.
  3. **Room Hiss Pumping:** The raw vocal DSP boosted 3200Hz by +3.5dB and 7000Hz by +2.0dB, while upward compression (`-40/-35`) amplified quiet noise floors by +5dB during pauses.
- **Permanent Solution:**
  1. **Continuous Master BGM:** Layer BGM continuously across the full timeline instead of restarting it per segment.
  2. **Lossless PCM Audio Splice:** Concatenate speech/SFX as uncompressed PCM WAV with 5ms micro-fades before final master muxing, eliminating AAC container priming clicks.
  3. **TTS Headroom:** Set `tts_vol = 0.90` with a -2.5dB high-shelf de-esser at 6.5kHz for warm, pristine studio voice reproduction.
  4. **Flat Noise Gate DSP:** Set compand points to `-80/-80|-50/-50|-30/-24|-10/-8|0/-1.5` with lowpass at 7.5kHz so ambient silence is never amplified.

## [2026-11-22] Learning Record 033: YouTube Ultra-HQ Export, CAS Adaptive Sharpening & Visual Grading
- **Incident:** User requested high-quality crisp pixel export with color/visual adjustments because standard exports get pixelated/tear when uploaded to YouTube ("high quality badiya pixel m export kro thoda aurjestment krke kro high quality m warna clear ni aati upload krne pr fatti h video").
- **Root Cause:**
  - Previous render encoded at `-crf 20` with `-maxrate 8M`. An 8 Mbps cap is insufficient for 1080x1920 high-motion scenes; upon YouTube's second-pass compression, macroblocking and pixel blur occurred.
  - Video was only sharpened with basic `unsharp=5:5:0.75`, which lacked adaptive edge detection and fine detail retention.
- **Permanent Solution:**
  1. **Ultra-HQ Master Encoding:** Set `-crf 15`, `-maxrate 26M`, `-bufsize 40M` with `-preset veryfast`, generating a 20–25 Mbps pristine master video that survives YouTube's compression pipeline without pixel tearing.
  2. **Contrast Adaptive Sharpening:** Implemented AMD FidelityFX CAS (`cas=strength=0.45`) for crystal-clear edge detail without halos.
  3. **Visual Adjustment:** Applied `eq=contrast=1.06:brightness=0.01:saturation=1.12` for rich, punchy, appetizing Desi color reproduction and vibrant contrast.

## [2026-11-22] Learning Record 034: Vlog Part 4 Master Production & Pure Chronological Narrative
- **Incident:** User requested: 'part 4 ready krdo ache se'.
- **Root Cause:**
  - Part 4 draft in `render_viral_5shorts.py` previously contained outdated scenes that duplicated Part 3 (Mama's house exit, home entrance, parrot, chowmein roll), old 7.5s flat durations, and outdated 'नन्दू भाई' labels.
- **Permanent Solution:**
  1. **Fresh Narrative Blueprint:** Replaced `scenes_part4` with 12 sequenced scenes capturing the evening ride, full step-by-step chicken party, and dining feast.
  2. **Character Names:** Strictly enforced 'अनुज भाई' and 'सन्नी भैया' throughout all titles, subtitles, and voiceover scripts.
  3. **Vocal & Audio Polish:** Generated 7 clean 1.0x natural tempo Gemini TTS tracks starting at clean 0 amplitude, ducked ambient noise to 0.18, and maintained continuous master BGM without transition pops.
  4. **Ultra-HQ Visuals:** Applied CAS 0.45, Lanczos scaling, BT.709 color grade (`contrast=1.06:brightness=0.01:saturation=1.12`), and CRF 15 (28.35 Mbps), producing a pristine 85.10s master video at `/storage/emulated/0/DCIM/Camera/VLOG_PART4_VILLAGE_EVENING_MASTI.mp4`.

## [2026-11-22] Learning Record 035: Zero SFX Dialogue Collision, 12-Step Granular Recipe & Live Voice Boost
- **Incident:** User reported:
  1. A meme sound effect was placed over speech/voice ('voice ke beat m meme souund effcet kyu dal dete ho ek jaga m bol rha waha dal diya baat puri hone do ya khali jaga dalo').
  2. The chicken recipe had missing steps ('recipi m bahut chiz missing m seen clio sab dal step by step dalte hua ek ek chiz bari bari').
  3. Creator voice was quiet in several places and needed boosting ('jaha meri awaj dhere h tez kro voice ache se dalo sahi kro sab').
- **Root Cause:**
  - `sfx_vol` was set to high 1.15x, and `wow` at 5.5s hit while Sunny was still finishing speech (which continued to 6.65s). Also `bell_ding` hit at 2.8s during 3.21s TTS.
  - Previous Part 4 skipped intermediate steps (tomatoes, adding chicken into cooker, gravy boiling, plating).
  - Raw speech in quiet scenes was at -29 to -35 dB and was only boosted with 1.45x, leaving it quiet.
- **Permanent Solution:**
  1. Removed SFX from live speech scenes (Opening hook and Sunny Tender dialogue have zero SFX). Shifted Like CTA bell ding to 3.4s (after 3.21s TTS) and dropped `sfx_vol` to 0.25.
  2. Implemented full 16-scene granular arc showing all 12 cooking steps sequentially from oil to dining feast.
  3. Boosted live speech gain to `orig_vol: 2.4 - 2.5` with `equalizer=f=3000:g=4.0` and dynamic speech compander (`-45/-22`), achieving a clean broadcast loudness of -13.4 LUFS.

## [2026-11-22] Learning Record 036: Complete Raw Audio Muting on Voiceover, Cooked Food Hook & Natural Comic Narration Standard
- **Incident:** User reported:
  1. Off-camera voice was leaking under AI voiceover ('meri awaj bhi aarhi voice bhi chl rha h voice over clip mute ho jai').
  2. The opening should feature the ready-cooked chicken with a WOW meme SFX ('bana hua chicken dejho higlight m meme m wao sound effect dalo').
  3. The voiceover felt like a boring recipe list and needed to be natural and humorous ('voicer sahi se dalo ab dalege ise ye wo aise boring na lge dhiyan rakho ache se kro apne hissb se bhi ek ek fram anylase krke logic tarike se funny way m natrunl human hindi').
- **Root Cause:**
  - Ambient raw clip volume was set to 0.18, allowing background creator whispers to bleed under narration.
- **Permanent Solution:**
  1. **Strict 100% Raw Audio Muting on VO Clips:** Set  for all voiceover scenes.
  2. **Cooked Chicken Hook:** Scene 0 shows ready chicken curry with WOW meme SFX.
  3. **Natural Witty Desi VO:** Replaced procedural steps with humorous storytelling.

## [2026-11-22] Learning Record 037: Strict Chronological Masala Stirring & Parrot to Market Transition Arc
- **Incident:** User reported:
  1. At 1 min 24 sec, the masala stirring clip was placed out of order after chicken was already dropped and fried ('1 min 24 sec pr jo clip h masal bhune wali wo aage hone chaiye thi tho apne beach m lqga di').
  2. The opening should show the pet parrot speaking, followed by Sunny bhaiya calling with chicken from the market, then starting the cooking party because 'pet ka hai sawal bhai' ('susu tota bolte h wo dekhao phir bolo sunny bhaiya ka call aata market se late h chickin aur suru krte h chikan banna pet ka h sawal h bhai aise seriyal waise lagao yr clip dekh kr').
- **Root Cause:**
  - In ,  (Sunny Tender dialogue / masala stirring recorded at 22:11:12) was placed at Scene 11 (at timestamp 84.2s / 1m24s), whereas  (chicken pieces dropped & bhunai recorded at 22:14:38) was placed at Scenes 9 & 10. This inverted the real-world cooking sequence.
  - The video lacked the initial Pet Parrot sequence and the transition explanation of where the chicken came from.
- **Permanent Solution:**
  1. **Strict Chronological Sequence:** Repositioned  (Sunny Tender dialogue / masala stirring) immediately after spices/masala formula (Scene 8) and BEFORE chicken pieces are dropped (, Scene 10).
  2. **Parrot Vocalization Opening:** Set Scene 1 to  (0.0s to 6.2s) showing Mitthu the parrot speaking on camera ('मिट्ठू बेटा... बोलो राधे-राधे!').
  3. **Market Chicken Delivery Transition:** Added Scene 2 (, 10.2s) with custom Gemini TTS narration : *'तभी सन्नी भैया का कॉल आता है... वो मार्केट से ताज़ा चिकन लेकर आ चुके हैं! और अब शुरू करते हैं देसी चिकन बनाना... क्योंकि भाई, पेट का सवाल है!'*.
  4. **100% Monotonic Timeline:** All 15 scenes now strictly adhere to real-world timestamps: 15:12 (Parrot) -> 17:48 (Scooty/Market) -> 22:00 (Oil) -> 22:00 (Garlic) -> 22:02 (Onion) -> 22:09 (Spices) -> 22:09 (Formula) -> 22:11 (Sunny Tender Masala Stirring) -> 22:09 (Like CTA) -> 22:14 (Chicken Pieces) -> 22:14 (Chicken Bhunai) -> 22:42 (Water/Whistle) -> 22:42 (Roti Dough) -> 23:22 (Cooker Plating) -> 23:22 (Dining Feast & Outro CTA).


## [2026-11-23] Learning Record 038: Pro Upload 2026 YouTube Shorts Master Algorithm Standard
- **Incident:** User requested a frame-by-frame deep analysis of `/storage/emulated/0/snaptube/download/SnapTube Video/How to upload YouTube shorts like a pro in 2026 _viral _TechEducation _trendingreels _viralreelschallenge(720P_HD).mp4` and instructed that all future Shorts uploads must strictly follow this methodology without needing reminders ('iss video ka ek ek frame anylas kro pro uload shikho aise upload krna h abse jaise iss video m bataya gaya h sab uploag', 'aage bhi sab aise he upload krna h sab yaad rakhna batana na pade').
- **Root Cause:**
  - Amateurs fail because they click 'Create a Short', upload directly as 'Public', let YouTube auto-pick a blurry frame, and add spam tags or no related video.
  - When uploaded directly as Public, YouTube tests the video on a 50-100 user seed audience while it is still in low-res 360p and unindexed, causing a massive swipe-away rate (>50%) that permanently freezes the video at 0 to 50 views.
- **Permanent Solution:**
  1. Extracted and analyzed audio and 47 key frames using Google GenAI (`gemini-3.1-flash-lite-preview`), generating `~/youtube_manager/how_to_upload_analysis/PRO_UPLOAD_MASTER_GUIDE.md`.
  2. Established Section 39 in `video-rules.md` with the 11-Step Master SOP:
     - Use "Upload a Video" button (not "Create a Short").
     - In-app Pencil icon frame scrubbing for highest-CTR cover.
     - 45-65 character curiosity hook title + 1 emoji + 3 hashtags (`#Shorts`, `#viral`, niche tag).
     - **Mandatory 30-60 minute Unlisted holding period** to let VP9 HD transcoding, Content ID, and algorithm classification complete.
     - Audience set to "No, not made for kids", Age restriction disabled.
     - Attach high-performing Related Video in YouTube Studio to build binge-watching loops.
     - Enable video & audio remixing.
     - Align exact category (`People & Blogs` 22 for vlogs, `Howto & Style` 26 for food).
     - Set 15-20 targeted search tags and pin an engagement question comment immediately upon publishing.

## [2026-11-23] Learning Record 039: VidIQ Boosted Channel SEO Optimization Standard (Score 95+/100)
- **Incident:** User requested to set up and apply `https://github.com/dav19e/VidIQ-Boosted-Insight-Suite.git` across all videos on the channel ('ye setup kro use kro aur sari video m apply kro').
- **Root Cause:**
  - Audit revealed the GitHub repository `dav19e/VidIQ-Boosted-Insight-Suite` was an SEO-phishing landing page containing only an obfuscated base64 redirector and no actual backend scripts or API.
  - Channel audit (`channel_seo_audit.json`) showed 12 core public Shorts had low SEO scores (65 to 75/100) with only 9-14 tags, basic descriptions lacking playlist bridges, and sub-optimal titles.
- **Permanent Solution:**
  1. Utilized our genuine YouTube Data API v3 engine (`apply_vidiq_boost_all_videos.py`) applying the full VidIQ Boost methodology.
  2. Updated all 12 core channel videos with:
     - Curiosity-driven titles formatted with 3 strategic hashtags.
     - 500-1000+ character rich structured descriptions including 2-sentence hook, cross-video bridges to new & top vlogs, official playlist links, and comment CTAs.
     - 15-20 high-volume search and competitor tags.
     - Correct category classifications.
  3. Raised channel SEO scores across the board to 90-100/100, established Section 40 in `video-rules.md`, and confirmed new Short `LIfaRrGc1-E` is actively gaining views and engagement.


## [2026-11-23] Learning Record 040: YouTube Search SEO, User-Intent Keyword Architecture & Long-Term Ranking Standard (Yogi Yogendra 2026 Masterclass)
- **Incident:** User shared `https://youtu.be/Y8jiSfWz0AE` ('What is YouTube SEO? Complete 2026 Guide | YouTube SEO Kya Hai? YouTube Video SEO Kaise Kare' by Creator Guide / Yogi Yogendra) with the instruction to study, learn, and deeply incorporate its teachings ('iss video ko dekho learn kro ache se').
- **Root Cause Analysis:**
  - Many creators confuse temporary Browse/Notification traffic with long-term evergreen Search traffic. Without Search SEO, once the initial 48-hour browse window expires, views flatline to zero.
  - Creators often make 3 critical mistakes: (1) Guessing keywords instead of using YouTube Search auto-suggest, (2) Keyword stuffing spam lists into descriptions, and (3) Focusing solely on keywords while neglecting Thumbnail CTR (7-8% target) and Audience Retention (60-70% target), which causes the algorithm to demote the video due to high bounce rates.
- **Permanent Solution:**
  1. Downloaded video subtitles and audio, extracted clean Hindi transcript, and analyzed every single principle via `gemini-3.1-flash-lite-preview` into [YOUTUBE_SEO_2026_YOGI_GUIDE.md](file:///data/data/com.termux/files/home/youtube_manager/seo_2026_guide/YOUTUBE_SEO_2026_YOGI_GUIDE.md).
  2. Established Section 41 in `video-rules.md` codifying:
     - The 5 Pillars of YouTube SEO: (1) Incognito Auto-Suggest Query Mining, (2) Hybrid Front-loaded Keyword Titles (45-65 chars), (3) First 2-3 lines description snippet rule without keyword stuffing, (4) Thumbnail as conversion engine (7-8%+ CTR), (5) Audience retention defense against the 'bounce trap' (60-70%+ AVD).
     - Trilingual Keyword Strategy: English + Devanagari Hindi + Hinglish.
     - Searchable Topic Qualification rule before production.
  3. Integrated these search criteria into all channel workflows (`youtube_manager`), ensuring Artraw Vibe vlogs and food shorts capture evergreen long-term search traffic alongside Shorts feed distribution.


## [2026-11-23] Learning Record 042: Channel-Wide Learnings Synchronization & DecodingYT/Pro 2026 SOP Standardization
- **Incident:** User instructed: "learing earing md dekho reead kro apply kro dekhk jo sikhaya hu dusre session m shikhne ke liya kaha hu waise apply kro sabme" — synchronizing all principles taught across sessions (VidIQ Boost, DecodingYT Title/Desc/Tags Framework, Yogi Yogendra 2026 Search SEO, and Pro Upload 2026 Shorts SOP) across the entire channel.
- **Root Cause Analysis:**
  - In a parallel session, Part 3 had been re-uploaded as `LIfaRrGc1-E` and the stalled instance `LEJtacgQk08` was made private. However, across the channel:
    1. The 11.5K viral video (`cZnHAfe4Qwk`) still directed viewers to the old private video `LEJtacgQk08`.
    2. Part 1 (`A6kQ5aZ8UNA`) and Part 2 (`5h2dQtoguKo`) had descriptions pointing to `LEJtacgQk08`.
    3. The Village Playlist (`PLHZphYQUJVEI`) and Cooking Playlist (`PLOqiCzdpyCHw`) contained the private `LEJtacgQk08`, breaking autoplay loops.
    4. Descriptions contained raw auto-suggest query blocks (`🎯 Related Searches`) which violate YouTube Deceptive Metadata policies (flagged in DecodingYT & Yogi Yogendra guidelines).
    5. Python's `httplib2` in Termux hung on IPv6 resolution when contacting `googleapis.com`.
- **Permanent Solution:**
  1. **IPv4 Socket Monkey-Patch:** Resolved Termux `httplib2` network timeouts by forcing IPv4 (`socket.AF_INET`) in `socket.getaddrinfo`.
  2. **Playlists Autoplay Alignment:** Purged private `LEJtacgQk08` from all playlists. Positioned `A6kQ5aZ8UNA` (pos 0), `5h2dQtoguKo` (pos 1), `LIfaRrGc1-E` (pos 2) in `PLHZphYQUJVEI`, and `LIfaRrGc1-E` at pos 0 in `PLOqiCzdpyCHw`.
  3. **11.5K Funnel Correction:** Updated `cZnHAfe4Qwk` description header and pinned comment with direct, active bridges to `LIfaRrGc1-E`, `5h2dQtoguKo`, `A6kQ5aZ8UNA`.
  4. **Universal Packaging Standard (DecodingYT & Pro 2026 SOP):**
     - Transformed titles across all 34+ public videos to under 60 characters with front-loaded curiosity hooks, 1 emoji, and max 3 strategic hashtags (`#Shorts #viral #niche`).
     - Standardized descriptions to the clean 4-Section Template (Snippet hook, narrative keyword weaving, ecosystem playlist bridges, engagement question CTA, max 3-4 hashtags). Completely eliminated raw query dumps.
     - Confirmed ZERO public videos reference the deprecated `LEJtacgQk08`.



## [2026-11-23] Learning Record 043: Natural Hindi TTS Voiceover & Visual Re-Timing Rebuild of Flat-Vector Animation Short (Ramayan-Krishna)
- **Incident:** User asked for "iss se bhi achi" (an even better version) of a 71s mythology animation short (`Socho agar Ramayan mein Krishna hote...`) with a natural human-sounding Hindi voiceover from Sarvam or Google AI Studio. Goal: keep the flat-vector story, upgrade narration quality and output sharpness.
- **Root Cause Analysis:**
  - Source had continuous synthetic narration + music with zero silence gaps and burned-in romanized captions changing ~every 1s. Its flat-vector character art could not be reproduced at equal quality, so visuals had to be reused while audio was fully replaced.
  - Sarvam API key (bulbul:v3 TTS + STT) returned `insufficient_quota_error` (no credits) — unusable.
  - Multiple TTS failure modes on this device: `gemini-3.8-flash-tts` hung (503), `gemini-3.8-flash-lite-tts` produced 24s audio for a 3.9s line (hallucinated repetition), `urllib` hung on binary responses, primary key hit 429 after ~8 lines.
- **Permanent Solution:**
  1. **TTS Stack:** Standardized on `gemini-2.5-flash-preview-tts` + voice **Puck**, with voice direction embedded in the `contents` prompt (persona + "Say this exactly in Hindi:"), not `systemInstruction`. Wrapped raw L16 PCM into WAV. Used curl (not urllib) with `--max-time 80`, rotated to `GEMINI_API_KEY_2` on 429, 12s backoff + 4 retries.
  2. **Script:** Rewrote all 12 scenes with shorter, punchier Hindi lines and per-scene emotional style directions; trimmed overly long lines that caused 9s+ audio.
  3. **Visual Re-Timing:** scene_duration = vo_duration + 0.28s; slowed long scenes (min 0.82x) with last-frame clone-hold instead of cutting; trimmed short scenes. FIXED a desync bug where segment duration used `play + hold` instead of `play / speed + hold`.
  4. **Audio Mix:** silenceremove each VO, peak-normalize to -2.5 dBFS, de-ess, highpass 70 Hz; BGM chosen by having Gemini listen to 8 local tracks (picked `output001.mp3` sitar/tabla), vol 0.055 with fades; `alimiter` + `loudnorm` to -14 LUFS.
  5. **Verification & Delivery:** Transcribed final mix in 3 chunks — matched script exactly. Confirmed 1080x1920/30fps/H.264/-13.9 LUFS/-1.0 dBTP. Wrote Devanagari SRT (24 cues), `post.md` (<60 char title, 5 hashtags), copied MP4+SRT to `/storage/emulated/0/Movies/Edits/` for gallery.
  6. Codified Section 44 in `video-rules.md` with all technical parameters for reusable future builds.
- **Deliverables:** `video-agent/edits/short-ramayan-krishna/output/short-ramayan-krishna.mp4` (76.64s) + `.srt` + `post.md`, plus gallery copies.


## [2026-11-23] Learning Record 044: Multi-Provider TTS Key Audit, Lyrical VO Direction & Gap-Safe SFX (Ramayan-Krishna v2)
- **Incident:** User iteratively refined the rebuilt short: "thoda fast rakho voice over boring lag rhi h" → "bg music bhi dalo krishna flute type" → "lyric alag h feel emotion voice over m dalo" → "sound effect bhi dalo change icon aane jane ka" → provided HF/CF keys ("aur bhi bahit sari key h sab check kro jo working tts ho usse bano").
- **Root Cause Analysis:**
  - Original VO was fast but emotionally flat → user wanted lyrical feeling + faster pace simultaneously.
  - All provided/new keys failed: HF (network abort), Sarvam both keys (402 no credits), Cloudflare (401 Workers AI auth), KIE ElevenLabs (generic endpoint incompatible), OpenRouter/Requesty/NVIDIA/Groq (no TTS models). Only Gemini TTS variants worked, with aggressive 429 quota rotation required.
  - Mixing `gemini-2.5-flash-preview-tts` (normal pace) with `gemini-3.1-flash-tts-preview` (slow 11-15s reads) created inconsistent pacing needing normalization.
  - Naive SFX mixing would put pops over speech, violating the permanent "SFX only in silent gaps" rule.
- **Permanent Solution:**
  1. Exhaustively audited every key (25 env vars + 2 new). Confirmed Gemini TTS ladder as only free path; codified in Section 45.
  2. Rewrote VO generation with lyrical katha acting directions per scene; regenerated as many as quota allowed, filled remainder from prior clean backup, applied `atempo=1.30` to all for fast+emotion balance.
  3. Swapped BGM to `output006.mp3` (Gemini-supervised listening test: melodic flute + sitar, Krishna-appropriate) at 0.055 volume.
  4. Built dedicated SFX track placing 0.20s trimmed pop/whoosh/impact blips only in 11 inter-scene silent gaps (offset boundary-0.18), mixed at 0.42 under VO+BGM.
  5. Verified final mix by transcribing 3 chunks — speech matched script exactly, proving SFX did not cover VO. Loudness -14.0 LUFS / -1.1 dBTP.
  6. Delivered 75.46s master to both Download and Movies/Edits with media scanner broadcast.
- **Deliverables:** Updated `video-agent/edits/short-ramayan-krishna/output/short-ramayan-krishna.mp4` (+ .srt, post.md), gallery copies in Download + Movies/Edits.


## [2026-11-23] Learning Record 045: Sequel Built From Scratch — Image-Credit Block, PIL Fallback, Tempo Fix (Mahabharat-Ram Part 2)
- **Incident:** User asked "part 2 banao" continuing the teaser "Ram ji Mahabharat mein". No Mahabharat source video existed locally, and the visuals/story-angle confirmation question was interrupted by a server restart.
- **Root Cause Analysis:**
  - Image generation was hard-blocked: `experimental_image_generate` returned "Insufficient balance" on both attempts, and both Gemini image models returned 429 on both keys. ffmpeg had no working SVG decoder, so vector overlays via SVG were impossible.
  - TTS quota was nearly exhausted: 2.5 TTS produced only 2 lines; 3.1 preview carried 8 more with intermittent 429s. The `10_finale` line never generated after 6+8 retries.
  - First build used raw 3.1 VO (84.62s, ~8 chars/sec) — too slow versus the user's established "fast VO" preference.
- **Permanent Solution:**
  1. Drove on with the recommended path (AI images → PIL flat-vector fallback when credits failed) and the teaser's own story angle ("Ram Mahabharat mein", Krishna's cheeky andaaz).
  2. Wrote a 10-scene Hindi script with per-scene acting directions, dropped the unreachable `10_finale` scene cleanly instead of stitching filler.
  3. Generated VO via key-rotating Gemini TTS (2.5 → 3.1 preview), backed up originals to `vo_orig/`, applied `atempo=1.30` + silenceremove to all — total dropped 84.62s → 63.34s.
  4. Drew 10 distinct 1080x1920 flat-vector scenes in PIL (title, battlefield, Krishna wink, Duryodhan, whisper, Gandiv, Karna, Gita, teaser), verified non-blank via ImageStat stddev, animated with slow zoompan and the mandatory grade/cas.
  5. Reused the Part 1 mix chain: flute BGM `output006.mp3` at 0.055, 9 gap-only SFX blips at 0.42, `alimiter` + `loudnorm` -14 LUFS. Verified final specs 1080x1920/30fps/H.264/-14.4 LUFS/-1.0 dBTP and transcribed 3 chunks (speech matched script, no SFX over VO).
  6. Wrote Devanagari SRT (20 cues) + `post.md`, copied to Download and Movies/Edits, broadcast media scan, codified Section 46.
- **Deliverables:** `video-agent/edits/short-ramayan-krishna2/output/short-mahabharat-ram-part2.mp4` (63.24s) + `.srt` + `post.md`, gallery copies in Download + Movies/Edits.

## [2026-11-23] Learning Record 046: YouTube Thumbnail Strategy, Multi-Provider FLUX Tooling (`thumbnail_gen.py`) & Post-Process Text Standard
- **Incident / Requirement:** User established automated YouTube thumbnail strategy framework and integrated python execution script (`thumbnail_gen.py`) powered by Cloudflare, NVIDIA NIM, and Pollinations FLUX.
- **Operational Rules Permanently Codified:**
  1. Every thumbnail blueprint must contain the exact 4 sections: Concept & Layout, Text Hook (max 3-4 words, 3 options), AI Image Generation Prompt, and CTR Optimization Tip.
  2. Zero text inside AI image prompt: AI models distort letters; keeping prompts 100% visual ensures clean photorealistic output, while text overlays are placed via post-processing (Canvas/Remotion/FFmpeg).
  3. Seamless execution upon approval: When user says "Generate this" or approves concept, run `thumbnail_gen.py "<prompt>"` with 1280x720 16:9 parameters.
  4. Post-generation hook delivery: Always present the winning 3-4 word text hook and precise placement guidance (e.g. Top-Left bold yellow/white with black shadow).


## [2026-11-23] Learning Record 047: Shorts Traffic Acceleration Protocol — High-CTR Title Re-Anchoring, Cross-Video Inbound Funnels & 2026 Seed Audience Dynamics
- **Incident:** User reported: "update kro views ni aarhe h" — observing that recent upload Part 3 (`LIfaRrGc1-E`) was sitting at 22 views after ~14 hours, while older episodes (Part 2 at 946 views, Part 1 at 708 views, Rickshaw at 1,282 views) were consistently pulling traffic.
- **Root Cause Analysis:**
  1. **Low-Curiosity Title Angle:** The title `बाज़ार में अजीब चीज़ खाई...` utilized the negative/strange word 'अजीब' (weird), which viewers associate with unappealing/low-value content rather than mouth-watering food or festive celebration.
  2. **Severed Inbound Traffic Funnels:** Audit of channel top-performing videos revealed:
     - On Part 1 (`A6kQ5aZ8UNA`, 708 views), the top comment linked to a deleted/private video (`OfqtXtVFheI`), creating a dead end.
     - On Part 2 (`5h2dQtoguKo`, 946 views), the pinned comment pointed backwards to Part 1, while other comments pointed to the old private instance `LEJtacgQk08`. Viewers finishing Part 2 were never channeled into Part 3.
     - Top traffic vlogs (`gCv3OM4RbEw` at 1.2K+, `DqCfA7bKe8I` at 1.2K+, `dudC3R3jW9E` at 1.2K+) had zero links to Part 3.
  3. **Hashtag Spam Filter Risk:** `LIfaRrGc1-E` had 9 hashtags in its description, risking algorithmic categorization suppression under the 2026 Shorts spam threshold.
  4. **Shorts Feed Timing Dynamics:** YouTube Shorts often take 18–36 hours to transition from initial crawl to seed-audience test, especially on Mondays when viewer peak activity shifts to late evening (7 PM - 10 PM IST).
- **Permanent Solution:**
  1. **Title Optimization:** Upgraded `LIfaRrGc1-E` title to `1 नंबर देसी बाज़ार की मस्ती और चिकन दावत! 🤤🍗 #Shorts` (52 characters), creating immediate positive emotional craving and clear story context.
  2. **Description & Metadata Clean-up:** Enforced strict 3-hashtag rule (`#Shorts #MiniVlog #VillageLife`) and wove competitor anchor tags (`sourav joshi vlogs`, `village cooking`, `daily mini vlog hindi`). Confirmed 1080x1920 vertical custom cover `PRO_THUMB_23_Chicken_Dawat.jpg` via API.
  3. **Inbound Traffic Bridges Activated:** Posted top-level channel bridge comments directly on `5h2dQtoguKo` (Part 2), `A6kQ5aZ8UNA` (Part 1), `DqCfA7bKe8I`, `dudC3R3jW9E`, and `gCv3OM4RbEw`, immediately funneling high-intent viewers from 5,000+ aggregate views directly into `LIfaRrGc1-E`.
  4. **Related Video Strategy:** Instructed creator to link Part 3 as "Related Video" on Part 2 (`5h2dQtoguKo`) in YouTube Studio, enabling the native in-player next episode button.


## [2026-11-24] Learning Record 042: Anniversary Face Visibility & Direct PIL Devanagari Lyric Pill Standard
- **Incident:** User reported:
  1. Faces were not properly visible in several photos / cards ('face ni dekh rha h kisis kisi m').
  2. Bottom lyrics were distorted / unreadable ('niche ki lyrics Hai vah kharab a rahi hai samajh nahin a Raha vah Sahi karo').
  3. Video must have clear faces everywhere and be eye-catching and professional ('aur sab jagah face sahi se dekhna chahie aur professional eye catch banao').
- **Root Cause Analysis:**
  - Photo Framing: Generic `ImageOps.fit` applied center-cropping `(0.5, 0.5)`. Since all 14 portrait photos have aspect ratios around 0.45 (tall 9:20), center-cropping chopped off the top 20–30% of the image where heads, foreheads, and faces were located.
  - Lyrics: The subtitles filter in ffmpeg relies on `libass`, which on Android Termux lacked proper complex text shaping (HarfBuzz/raqm), rendering Devanagari Hindi matras (like in `क़सम`, `तुम्हें`, `अलविदा`) as broken or displaced glyphs.
- **Permanent Solution:**
  1. Developed `smart_crop()` function that detects portrait aspect ratios and anchors the crop near the top (`top_offset = int((new_h - target_h) * 0.06)`), preserving the entire head, hair, eyes, and facial expression without any cutoff.
  2. Shifted lyrics and top badge rendering completely out of ffmpeg libass into Python PIL with native `raqm: True` text shaping using `NotoSansDevanagari-VF.ttf`.
  3. Implemented a luxury frosted glass floating lyric pill (`radius=48`, Aztec Gold border, warm yellow typography with drop shadow) at `cy=1750`, ensuring 100% crisp, legible, professional presentation.
  4. Codified Section 43 in `video-rules.md`.

## [2026-11-24] Learning Record 048: Zero-Box Floating 3D Typography, Clear Hero Face Framing & Shocking Hook Standard
- **Incident:** User corrected thumbnail output for Part 4 (`mBHM-oetNmc`): "bekar lg rhah mera face sahi mera face bhi aur box sa aarha h text m likha hua sahi kro sab shocking type".
- **Root Cause Analysis:**
  1. **Bounding Box Anti-Pattern:** Previous script placed rectangular translucent dark ribbons (`rectangle` / `divider`) behind text, creating an ugly, amateurish 'box' artifact.
  2. **Face Obscurity & Crop:** In previous split iteration, creator's face was cropped small in a dark dining scene, obscuring his facial features.
  3. **Low Shock Value:** Phrasing was generic ("देसी चिकन पार्टी") rather than creating extreme curiosity or dramatic suspense.
- **Permanent Solution:**
  1. **Zero-Box Floating 3D Typography:** Permanently banned rectangular bounding boxes/ribbons on thumbnails. Text is drawn with multi-pass deep 3D drop shadows (offset 5-13px) and 7-8px crisp outer strokes directly onto the canvas, floating organically.
  2. **Dedicated Face Headroom:** Position creator's sharp, clear face with eye-contact (`burst_11.0.jpg`) shifted down by 220px, leaving pristine top headroom (y=0 to 220px) for floating headlines with zero face/hair obstruction.
  3. **High-Curiosity Shocking Hook:** Implemented two-tiered shocking typography:
     - Top Line: `रात में ये क्या बन गया?! 😱🍗` (Pure gold yellow `#FFE600` with 3D shadow).
     - Bottom Line: `चूल्हे पर 1 Kg देसी दावत! 🤤🔥` (Pure white with red stroke floating above sizzling cooker curry).
  4. **Instant Synchronization:** Deployed `PRO_THUMB_24_Shocking_Master.jpg` directly to YouTube via API (`shortsAspectRatio` verified), saved to gallery via media scanner broadcast, and codified in Section 49.

## [2026-11-24] Learning Record 049: Per-Photo Face Framing Calibration, Live Video Subject Trimming & Vector Heart Standard
- **Incident:** User provided screen recording (`Record_2026-11-24-12-55-13_...`) noting: "ye dekho abhi bhi kat rha h face ni dekh rha h 15 sec ke baad se".
- **Root Cause Analysis:**
  1. Scene 3 Polaroids (15s-23s): A uniform 5% top crop cut off the chin on Photo 9 (mid-frame face) and only showed the top shelf on Photo 8 (lower-half subject) and clothes rack on Photo 11.
  2. Scene 4 Live Video (23.5s-31.5s): Phone video `video_20261121_132411.mp4` had the couple walking until 6s, after which the camera panned to empty trees and garden bushes. Playing the raw 15s clip across the 8s window caused the couple to walk out of frame, showing only bushes.
  3. Glyph Tofu Box: Font `DancingScript` and `NotoSansDevanagari` had no `♥` glyph, rendering square boxes (`▯`) on text badges and lyric pills.
- **Permanent Solution:**
  1. Built contact sheet of all 16 assets and mapped individual `PHOTO_TOP_FACTORS` (Photo 8: 0.65, Photo 9: 0.28, Photo 10: 0.12, Photo 11: 0.42, Photo 12: 0.35, Photo 13: 0.20, Photo 14: 0.08, Photo 15: 0.10).
  2. Trimmed live video strictly to the golden 0.8s-6.2s window where the couple walks hand-in-hand towards camera (`vid2_clip_frames_v2`), played in smooth 0.75x cinematic slow-motion across Scene 4 so both remain 100% visible and centered the entire time.
  3. Replaced unicode `♥` with pure text separators and drew parametric vector hearts on pill borders, eliminating all tofu boxes.
  4. Codified Section 50 in `video-rules.md`.

## [2026-11-24] Learning Record 038: 24 Nov Vlog Master Production, Auto MP4-to-MP3 Conversion & Ultra-HQ Delivery
- **Incident:** User requested full editing of vlog at , automated  to  conversion & cleanup in sound effects folder, high-retention 3-scene hook (parrots lap feeding, white car departure, Pulsar ignition), natural Hindi VO, smart BGM ducking, and ultra-high quality export with sharpening and color adjustment.
- **Root Cause:**
  - Raw sound effects folder contained  video wrappers for sound effects and BGM, requiring pre-processing before audio muxing.
  - Raw footage spanned multiple days and required chronological sequencing from morning wake-up to Ayodhya send-off, pet care, lunch thali, and evening fish bazaar.
- **Permanent Solution:**
  1. **Audio Asset Pipeline:** Successfully scanned and converted all 3  sound effect/BGM files in  to clean  and deleted source  files.
  2. **High-Retention 3-Scene Hook:** Started video with high-energy lap-feeding parrots (, Whoosh SFX), fast-cutting to the white car Ayodhya send-off (Riser SFX), into the Bajaj Pulsar ignition (Pop SFX).
  3. **Visual Quality:** Exported at 1080x1920 30fps CFR, , , , AMD FidelityFX CAS (), and BT.709 color grading ().
  4. **Broadcast Audio Compliance:** Integrated Ayush Bhandari upbeat BGM bed at 0.055 with smart ducking, 100% clip audio muting under TTS, live dialogue boost to 2.40x, normalized to -14.0 LUFS.
  5. **Master Output:** Saved directly to  (88.03s, 205.78 MB).


## [2026-11-24] Learning Record 050: Universal Portrait Rotation & Zero-Bleed Audio Architecture
- **Incident:** User flagged previous vlog output: "clip rotate kyon nahin Kara krna tha yr virtical potrait banani thi vido memory m add krlo asi clip ho to rotate krdena h aur voice over dale tho clip ki voice mute krdena h clip ki voic tabhi use krni h jab clear h noice na ho thodi bahut ho tho clean krdena h aise bus meri awaj suani de".
- **Root Cause Analysis:**
  1. **Double-Rotation Artifact:** Script read container side data `rotation: -90` and injected `transpose=2` into `-filter_complex`. Because modern FFmpeg automatically applies container display matrix rotation on decode (`autorotate`), the clip was already upright 1080x1920, and `transpose=2` flipped it sideways into 1920x1080 before center cropping.
  2. **Unflagged Landscape Clip:** Exactly one clip (`VID20261118141057.mp4`, Thali feast) lacked container rotation metadata, decoding as 1920x1080 landscape, requiring `transpose=2` to stand upright.
  3. **Audio Leak Under Voiceover:** While `vol_expr` was set to `volume=0.0`, raw clip audio was still processed through `vocal_dsp` (including `compand`, which expands the noise floor) and fed into `amix`, creating subtle background hiss and audio bleed.
- **Permanent Solution:**
  1. **Dynamic Decoded Dimension Probing:** Replaced container metadata checks with 1-frame decoded frame dimension inspection (`probe_wh = dec_w, dec_h`). Only apply `transpose=2` when `dec_w > dec_h`; preserve native orientation when `dec_w <= dec_h`.
  2. **Pure Zero-Bleed Audio Architecture:** For all voiceover scenes, completely omitted raw clip audio `[0:a]` from FFmpeg inputs. Built audio purely from `anullsrc` (silence pad) + `[tts]` + `[sfx]`.
  3. **Selective Live Speech Boosting:** On Scene 08 (`VID20261117064530.mp4` send-off), passed raw audio through `highpass=f=100,equalizer=f=3000:g=4.0,lowpass=f=7500,afftdn=nr=12:nf=-32,volume=2.40,alimiter=limit=0.90` with zero TTS collision.
  4. **Codification:** Added Section 51 to `video-rules.md` and updated production scripts.


## [2026-11-24] Learning Record 051: Reel BGM Speech Collision & Camera Wipe Footage Elimination
- **Incident:** User flagged previous vlog cut: "kya dal rakha suru m voice ke saht aur awaj aarhi h usko mute krna tha camra saaf krne wala seen ni dalna tha wo bhi dal diya bg music dekh kro dalo wo reel se uthaya h isleiyr usme batane wala seen bhi h dekho consept ko smajho".
- **Root Cause Analysis:**
  1. **Tutorial Speech in BGM:** The BGM file (`Get this cool background music using in ayush bhandari videos...mp3`) was downloaded from an Instagram reel where the creator spoke during 0.0s–3.13s ("Comment BGM to get this audio..."). Playing BGM from 0.0s caused tutorial voice to collide directly over the Scene 1 hook voiceover.
  2. **Camera Lens Wipe Footage Included:** Scene 4 (`VID20261117062233.mp4`) started at `ss: 2.0`, capturing the creator wiping the lens with his cloth/finger before speaking.
- **Permanent Solution:**
  1. **Clean BGM Extraction:** Sliced BGM from `4.15s` to `28.0s` (`Ayush_Bhandari_Vlog_BGM_Clean.mp3`), completely eliminating the 4-second tutorial speech, yielding a 23.85s pure instrumental upbeat acoustic vlog bed.
  2. **Pre-Roll Wipe Elimination:** Shifted Scene 4 start point to `ss: 9.0` (dur 4.8s), completely cutting out the 0s–6s lens wipe and showing clean, stable morning greeting framing.
  3. **Codification:** Added Section 52 to `video-rules.md` and updated production pipeline.


## [2026-11-24] Learning Record 052: Authentic Storyline Reconstruction & Multi-Key TTS Architecture
- **Incident:** User provided the exact real-life story of the vlog: "is video ki story yah Hai सुबह-सुबह Anuj bhai ka phone aata hai FIR vah apni dawai mangate Hain inko main Lucknow Jana tha to Main jaldi se fridge mein se dawai nikal Kar jakar dekh Kar aata hun aur FIR inko gadi per baithane jata hun gadi se baithakar ghar aata hun ghar aane ke bad dekhta hun chai pita hun aur Tote ko khol deta hun vah log bhi mere Sath chai vagaira Peete Hain FIR dopahar ke samay main jata hun chhole bhature Lene chhore batore dikhata hun main aur jab Main chhora Kha Raha hota Hun to Mera tota dekh raha hota Hai to Main usko bhi ek chhoti Si deta hun Baki yahan ke chhore batore Bahut mast the FIR uske bad mein papa ke sath bajar jata hun mutton Lene mutton Lene aane ke bad kha kar so jata hun".
- **Root Cause Analysis:**
  1. Previous drafts used generic assumptions (e.g. labeling Chhole Bhature as "thali feast" and attributing the market trip to fish).
  2. The actual day had a deeply personal 13-beat story arc linking Lucknow travel, fridge medication, morning tea with parrots, Pulsar Chhole Bhature run, feeding the parrot, and evening mutton shopping with father.
- **Permanent Solution:**
  1. **Narrative Script Re-write:** Scripted 12 fresh Hindi voiceover segments matching the creator's real events and natural vocabulary.
  2. **Multi-Key TTS Generation:** Successfully generated all 12 voiceover files in `Puck` male voice by rotating across `GEMINI_API_KEY_1`, `GEMINI_API_KEY_2`, and `GOOGLE_AI_KEY`.
  3. **Visual & Audio Pipeline:** Rendered 13 scenes in 1080x1920 portrait format with Ayush Bhandari clean background music (tutorial voice completely cut) at 5% ducked volume bed, raw clip audio 100% muted under voiceover, and live speech preserved on Scene 4.
  4. **Codification:** Added Section 53 to `video-rules.md`.


## [2026-11-24] Learning Record 053: Voiceover Truncation Root Cause, Multi-Voice SFX Collision & Narrative Precision
- **Incident:** User flagged previous cut:
  1. "susu n jo bhi dale h noice h dubble awaj wo ni dalo kuch aur dalo" (Double voice and noise at the start).
  2. "ek jaga beach m bike back krte same baki fad gyi jaise tese nikala phor gya" (Missing the humorous bike reversing challenge moment).
  3. "mama aur dono bhai ko bethane pauch gaya" (Correcting car send-off: Mama and both brothers).
  4. "voice over beach beach m kat rha dhiyan do sahi kro" (Voiceover cutting off abruptly mid-speech).
- **Root Cause Analysis:**
  1. **Voiceover Truncation:** Scene durations `dur` in `render_nov24_vlog.py` were hardcoded (e.g., Scene 1: 7.5s vs TTS: 7.96s; Scene 2: 4.8s vs TTS: 5.57s; Scene 3: 5.2s vs TTS: 5.53s). Trimming audio with `-t {dur}` severed the end of sentences before the speaker finished!
  2. **Double Voice / Noise at Start:** `user_whoosh1.wav` was extracted from `0.0s` of `10 sound effects jo har bada creator...mp3`. That reel began with the creator speaking *"10 sound effects jo har bada creator use karta hai"*, which played simultaneously over the AI voiceover in Scene 1!
  3. **Narrative & Scene Inaccuracies:** Scene 5 lacked mention of Mama; Scene 8 lacked the funny bike reversing struggle; Scene 1 lacked clean start.
- **Permanent Solution:**
  1. **Dynamic Target Duration Formula:** Enforced `target_dur = max(sc_dur, tts_dur + 0.70)` across all scenes with voiceover. Zero truncation, sentences breathe naturally.
  2. **Purged Vocal SFX:** Eliminated `user_whoosh1.wav` and any SFX with spoken dialogue. Replaced with pure clean sound cues.
  3. **Clean Storyline Rebuild:**
     - Start cleanly with the morning narrative (no double voice, no noise).
     - Car scene explicitly includes Mama and both brothers (`VID20261117064530.mp4`).
     - Bike scene explicitly includes the funny reversing struggle in the narrow passage (`VID20261118140105.mp4`).
  4. **Codification:** Added Section 54 to `video-rules.md` and Learning Record 053 to `LEARNINGS.md`.


## [2026-11-24] Learning Record 054: Visual Hook vs Audio Feedback Disambiguation
- **Incident:** User corrected: "higlight m hook tota walq rakho jo rakha tha wo ni hatana tha aage se dhiyan rakhna".
- **Root Cause Analysis:**
  - In response to previous feedback ("susu n jo bhi dale h noice h dubble awaj wo ni dalo kuch aur dalo"), the agent mistakenly removed the visual parrot hook and started directly with the morning call scene.
  - The user was only complaining about the defective AUDIO (the tutorial SFX playing a second voice simultaneously over the VO); the user wanted the VISUAL hook (parrots eating on lap) to stay as the vlog opening highlight!
- **Permanent Prevention:**
  - Always separate visual hook requests from audio feedback. When fixing audio defects at the start, maintain the established visual hook (`VID20261117090033.mp4` parrot eating).
  - Enforce clean VO (`nov24_hook1.wav`), zero conflicting vocal SFX, and dynamic duration padding (+0.75s) so the hook voiceover never truncates.
  - Codified in Section 55 of `video-rules.md`.


## [2026-11-24] Learning Record 055: Morning Milk Run, Bike Stuck Sequence & Mummy Chai Detail
- **Incident:** User clarified the real story connection: "mama aur anuj bhai sunny bhaiya ko betha kr ghr aya tho pta chala dhood nhi h fata fat gadi uthai lakin back krte same bike fas gyi aplog dekh he sakte h ) hasne wali meme sound effect dal dena jaise teshe nikal kr dhud laya mummy chai bana kr di dodo tote ko khola aage ka contineu jaise h".
- **Root Cause Analysis:**
  - Previously, the bike struggle clip was placed in the afternoon as part of the Chhole Bhature run.
  - In reality, the bike reversing trouble occurred in the morning right after returning from the car send-off, specifically because there was no milk for morning chai!
  - Mummy then brewed the tea once the milk was fetched, and both parrots were released afterwards.
- **Permanent Prevention:**
  - Sequence the morning events in this exact chronological order:
    1. Car departure (Mama, Sunny Bhaiya, Anuj Bhai).
    2. Returning home -> discovering no milk -> grabbing bike.
    3. Bike stuck while reversing (`VID20261118140105.mp4`) + laughing meme SFX (`funny_laugh.wav`) timed in the gap.
    4. Fetching milk -> Mummy making hot morning chai (`VID20261117084210.mp4`).
    5. Releasing both parrots in the room (`VID20261117090153.mp4`).
  - Keep the opening Parrot Eating Highlight Hook intact as Scene 1.
  - Codified in Section 56 of `video-rules.md`.


## [2026-11-24] Learning Record 056: Subtitle Background Banner Box Removal & Word-by-Word Highlight Implementation
- **Incident:** User shared screenshot pointing to the caption box: "ye dekho red mark kiya h caption ka bg stock bekar lg rhs h bada bhi voice over pr text caption word to word higlight ho aisa chahiye yaad rakhna".
- **Root Cause Analysis:**
  - Previous implementation drew a static 980x160 rounded rectangle banner box with an outline around the title and subtitle using PIL.
  - The box was too bulky, visually obstructed the video, and did not animate with speech.
  - The user demanded modern word-by-word karaoke highlighting where each spoken word illuminates in real-time as the voiceover speaks.
- **Permanent Prevention:**
  - Completely eliminated the PIL banner box overlay (`rounded_rectangle`).
  - Implemented dynamic ASS subtitle generator that chunks spoken sentences into 3–5 word cards and highlights the active word in Golden Yellow (`&H00D7FF&`) with a crisp black outline (`3.5px`), burned via FFmpeg `libass` (`subtitles=master.ass:fontsdir=/system/fonts`).
  - Codified in Section 57 of `video-rules.md`.


## [2026-11-24] Learning Record 057: User Clip Correction: Bike Stuck Reversing in VID20261117084210.mp4
- **Incident:** User specified the exact clip: "/storage/emulated/0/DCIM/MyAlbums/24 nov vlog/VID20261117084210.mp4 isme bike fasi h ye dekhana h back krte same baki fas gyi aplog dekh he sakte h".
- **Root Cause Analysis:**
  - The script previously used `VID20261118140105.mp4` for the bike stuck scene and `VID20261117084210.mp4` for Mummy making tea.
  - In reality, `VID20261117084210.mp4` was recorded at 08:42 AM when the creator was reversing the bike and got stuck in the passage while trying to fetch milk.
- **Permanent Solution:**
  - Assigned `VID20261117084210.mp4` to Scene 7 (Bike stuck while reversing + laughing meme SFX in gap).
  - Assigned `VID20261117090033.mp4` (ss: 11.0s) to Scene 8 (Mummy made tea).
  - Assigned `VID20261118140105.mp4` to Scene 10 (Afternoon Pulsar ride for Chhole Bhature).
  - Retained word-by-word karaoke highlight subtitles without any background box.
  - Codified in Section 58 of `video-rules.md`.


## [2026-11-24] Learning Record 058: Mutton Scene Footage Correction from Storage
- **Incident:** User corrected: "last wale seen jo mutten h uske liye koi aur clip utha ll stroge se" (For the last mutton scene, pick another clip from storage).
- **Root Cause Analysis:**
  - Scene 16 previously used `VID20261118140450.mp4`, which was filmed at 2:04 PM in the afternoon showing a parrot in a cage with a black bag, completely failing to show the mutton dinner mentioned in the voiceover ("घर आकर मटन की दावत उड़ाई...").
  - The creator recorded real mutton dinner footage in `/storage/emulated/0/DCIM/MyAlbums/new vlog ji/VID20261116232244.mp4` (37.9s), capturing a complete mutton thali feast (meat curry, rice, rotis, salad) and the creator dining.
- **Permanent Prevention:**
  - Assigned `/storage/emulated/0/DCIM/MyAlbums/new vlog ji/VID20261116232244.mp4` (ss: 1.0s, dur: 8.0s) to Scene 16.
  - Verified visual contents directly using `read_file` to confirm rich mutton curry thali and creator eating dinner.
  - Codified in Section 59 of `video-rules.md`.


## [2026-11-24] Learning Record 059: Permanent BGM Sourcing from /storage/emulated/0/Music/BG_Music
- **Incident:** User instructed: "/storage/emulated/0/Music/BG_Music bg music isme se use kro vibe ke hisab se krna aage bhi bolna na pade" (Use background music from this dedicated folder, choose according to vibe so it never needs to be instructed again).
- **Root Cause Analysis:**
  - Previously, BGM was picked from downloaded social media reels (`/storage/emulated/0/DCIM/MyAlbums/sound effects/Ayush_Bhandari_Vlog_BGM_Clean.mp3`), which required custom pre-filtering to trim spoken creator introductions.
  - The user maintains a curated library of 50+ high-quality royalty-free background tracks in `/storage/emulated/0/Music/BG_Music` specifically tailored for their YouTube/Instagram vlogs.
- **Permanent Prevention:**
  - Configured `render_nov24_vlog.py` (and all future vlog workflows) to select tracks exclusively from `/storage/emulated/0/Music/BG_Music`.
  - Match vibe dynamically: fun/humorous daily vlogs pair with The Fly Guy Five / Jules Gaia; travel/aesthetic pairs with Jazz In Paris or Late Night Snack.
  - Codified in Section 60 of `video-rules.md`.

## Learning Record 031: Pure Voiceover (No BGM) for Upload-Time Music & Exact 20s VO / 28s Reel Split
- **Date:** 2026-11-25
- **User Correction:** "voice over 20 sec tak cahiye tha 28 ki reel bananai thi baki m upload krte time gana daluga"
- **Permanent Solution:**
  1. Removed BGM completely when user plans to add trending music on upload.
  2. Timed intense Hindi voiceover strictly to 0.00s–19.90s (20s) with 1.80s dramatic hold, followed by clean creator-only visuals through 28.00s.
  3. Used floating word-by-word highlight ASS subtitles (Rule 57) with zero background boxes and zero tofu boxes.

## Learning Record 032: Strict Non-Overlapping Single-Line Word-by-Word ASS Captions
- **Date:** 2026-11-25
- **User Correction:** "caption voice pr nhi h ek upar neche aarha h kahi kahi ek lhatam hua dusra tab aai word to word higlight ke saht"
- **Root Cause:** Adding  trailing buffer to a chunk caused it to overlap , making ASS render two subtitle lines stacked vertically (jumping up/down) and desyncing visually.
- **Permanent Solution:** Enforce strict non-overlap (), cap chunks to 2-3 short words (), and set  so every caption stays locked to a single horizontal line.

## Learning Record 032: Strict Non-Overlapping Single-Line Word-by-Word ASS Captions
- **Date:** 2026-11-25
- **User Correction:** "caption voice pr nhi h ek upar neche aarha h kahi kahi ek lhatam hua dusra tab aai word to word higlight ke saht"
- **Root Cause:** Adding a trailing `+0.15s` buffer to a chunk caused it to overlap `next_chunk[0].start`, making ASS render two subtitle lines stacked vertically (jumping up/down) and desyncing visually.
- **Permanent Solution:** Enforce strict non-overlap (`ch_end = min(ch[-1].end + 0.12, next_chunk_start)`), cap chunks to 2-3 short words (`<= 18 chars`), and set `WrapStyle: 2` so every caption stays locked to a single horizontal line.

## Learning Record 033: Full-Storage Archive Selection for Maximum Handsome & Hardwork Variety
- **Date:** 2026-11-25
- **User Guidance:** "aur clip hogi zaruri nhi h jaldi ki clip use kro reel ke liye aur bahut sari clip h sabme se achi achi clip use kro jisme m acha dekh rha hu aur mehnat dekhe"
- **Permanent Solution:** Expanded clip sourcing across the full camera/albums archive (Nov 14–24), mixing diverse outfits (grey denim shirt, black bandana, white embroidered shirt, crisp white shirt, dark walking jacket) where the creator looks sharp, confident, and actively grinding, while keeping 100% creator-only identity verification.


## [2026-11-26] Learning Record 060: Natural Human YouTube Metadata & Zero Keyword Stuffing
- **Incident:** User corrected: "vlog video kaise banaye, lifestyle vloggers india, entertainment movie funny short video, parrot short video funny, funny parrot videos talking hindi ye key word aise he jada ni yt ko ye na lagi taki ai se krwa rha hu human type kro sab sahi kuch bhi over na kro limit m kro sab jaise tag hastag keyword jada na dalo samjh gye hoge i hope".
- **Root Cause Analysis:**
  - AI tools often generate massive lists of generic SEO keywords, long multi-paragraph descriptions, and 15–20 tags.
  - YouTube’s recommendation and spam detection algorithms identify this pattern as automated AI metadata stuffing, suppressing discovery in the Shorts feed. Real human creators write short, conversational, and direct metadata.
- **Permanent Prevention:**
  - **No Keyword Dumping:** Never include generic SEO phrases (`vlog video kaise banaye`, `lifestyle vloggers india`, `entertainment movie funny short video`).
  - **Title:** Under 60 characters, natural human phrasing.
  - **Description:** Only 2–3 friendly human sentences describing the moment.
  - **Hashtags:** Strictly capped at 3–4 hashtags in total.
  - **Tags:** Strictly capped at 5–8 focused, directly visible elements from the video.
  - Codified in Section 63 of `video-rules.md`.


## [2026-11-26] Learning Record 061: Silence Clearing & Lyric-Sync Word Highlight Precision
- **Incident:** User flagged opening screenshot (`Screenshot_2026-11-26-10-04-22-76...`) saying: "ye jo pic use kre ho suru m ye maat use kro hata do caption scync with lricy with word higlight ka dhiyan rakho baki ye image kahi use na kro puri video m".
- **Root Cause Analysis:**
  - Whisper STT stretched word 43 ('पर') start time from 12.22s to 13.94s, causing the subtitle "पर अगर मैं" to display and highlight during 1.6 seconds of dead silence before speech actually started at 13.82s.
  - User also wanted to make sure no unwanted still photo or rejected posture appears anywhere in the reel.
- **Permanent Prevention:**
  - Applied RMS waveform audio onset detection to trim leading silence on all words.
  - Enforced screen clearing during all sentence pauses (>0.30s), ensuring 0 subtitles appear during dramatic hold silence beats.
  - Permanently replaced Cut 1 with a high-energy Nov 22 morning outdoor direct address in dark jacket over white shirt (`VID20261122085647.mp4`).
  - Codified in Section 64 of `video-rules.md`.


## [2026-11-26] Learning Record 062: Permanent Purge of Mandap Photo P13 & Karaoke Word Highlight
- **Incident:** User provided screenshot `Screenshot_2026-11-26-10-04-22-76_5b816116895da166e28191034f0dcdbf.jpg` stating: *"ye jo pic use kre ho suru m ye maat use kro hata do caption scync with lricy with word higlight ka dhiyan rakho baki ye image kahi use na kro puri video m"*.
- **Root Cause Analysis:**
  - Opening hero photo `IMG-20261125-WA0004.jpg` (P13) was placed prominently at 0s-7.8s and 41s-48s, but the user explicitly rejected this specific photo.
  - Subtitles displayed full lines statically across time chunks instead of dynamic karaoke-style word-by-word illumination.
- **Permanent Prevention:**
  1. Exclude `IMG-20261125-WA0004.jpg` completely from the media array (`if "IMG-20261125-WA0004.jpg" not in f`).
  2. Implement word-level timing offsets for each lyric line in `render_30nov_v3_royal.py`.
  3. Render line words with individual bounding boxes, highlighting the exact word being sung in radiant gold (`#FFE600`), keeping non-active words in warm muted champagne.
  4. Codified in Section 65 of `video-rules.md`.


## [2026-11-26] Learning Record 063: Exact Lyric-Audio Synchronization via Whisper Word Onsets
- **Incident:** User reported: *"music lricy alag chl rha h captiln higlight alag chl rha h sahi kro"*.
- **Root Cause Analysis:**
  - The audio slice from 20s of the source MP3 contained 5.45s of flute/instrumental prelude before singing began, but the script displayed lyrics from 0.0s, causing the captions to run ~6 seconds ahead of the song.
  - Theoretical LRC timestamps did not match the actual vocals of this specific audio track.
- **Permanent Prevention:**
  1. Extracted true millisecond word boundaries using Groq Whisper-large-v3 and verified against acoustic waveform energy.
  2. First vocal starts accurately at `5.45s` (*"जनम जनम जो साथ निभाए"*).
  3. Enforced complete subtitle clearing during all musical interludes (0.0s-5.45s, 11.8s-14.65s, 18.2s-20.9s, 27.4s-30.0s, 33.6s-36.6s).
  4. Codified in Section 66 of `video-rules.md`.

## [2026-11-26] Learning Record 064: Absolute Ban on Amateur PIL Cutouts & Clunky Typography in Aesthetic Motion Edits
- **Incident:** User strongly rejected motion graphic reel: "bahut bekar lg rhi h editin noob jaise sahi se cut out bhi ni hua text bilkul ni chahiye bshut bekar sab bahut bekar lg rha kuch bhi sahi ni laga mujhe bilkul uss refrance ki trha bilkul ni lg rha h video bekar h bahut".
- **Root Cause Analysis:**
  1. Crude luminance/threshold-based bounding box masking produced jagged, dirty edges with background tree branches clinging to the subject's silhouette.
  2. Oversized, tacky text banners ("रूप", "अंदाज़", "स्वैग", "देते हैं लोग मिसाल") dominated the screen, covered the creator's face, and looked completely amateurish.
  3. Forced graphic card layouts without smooth motion curves or professional rotoscoping looked like a slideshow rather than a fluid cinematic After Effects/Alight Motion grade edit.
- **Permanent Prevention:**
  1. **Strict 'NO TEXT OVERLAYS' When Requested:** Never plaster large generic words or tacky badges over the subject unless explicitly requested. Zero clunky text.
  2. **Professional Clean Cutout / Edge Matting Only:** Never use crude threshold masks that leave jagged background artifacts. If automatic AI rotoscoping is not available, use clean, cinematic video framing, smooth scale transitions, lens blurs, dynamic color grade flips, and clean graphic transitions instead of jagged cutouts.
  3. **Cinematic Motion Dynamics:** Focus on smooth optical flow, camera punch-ins, motion blur, seamless wipe transitions, and beat-synced color grading rather than tacky sticker-like cutouts.

## [2026-11-28] Learning Record 065: Upload-Default AI Spam Audit, Section 63 Enforcement & Live Auto-Suggest Optimization (`nQ0z51gTaQQ`)
- **Incident:** After `nQ0z51gTaQQ` went live at 6:00 PM IST, user reported: *"live ho gyi video thumbnail change ni krna h baki otimize kro view ni aarhe h sahi kro sab dekho deep research anylase krke kro sab chize use kro jo jo ho hamare pass h seo tag keyword sab sahi se a to z human type ai spam ni dekho sahi kro viral ho jai tak"*.
- **Root Cause Analysis:**
  1. **YouTube Studio Upload-Default Spam Injection:** Live inspection showed 12 robotic English lines (`Daily mini vlog`, `Men grooming and style`, `Hindi tech and vlog`, `Explore page trending`, `Viral reels India`) appended to the bottom of `nQ0z51gTaQQ`'s description — misclassifying a village haircut vlog as `"tech"`!
  2. **Violated Section 63 Clean-Short Formula:** `upload_28nov_scheduled_6pm.py` had used 19 bloated generic tags (`sourav joshi vlogs`, `trending shorts`, `youtube shorts`) and 4 external links where 2 videos (`mBHM-oetNmc`, `LIfaRrGc1-E`) had since been set to `private`, whereas ALL channel top performers (`5h2dQtoguKo` 1,351 views, `gCv3OM4RbEw` 1,307 views, `dudC3R3jW9E` 1,285 views, `DqCfA7bKe8I` 1,238 views, `c5XpUCWaFNE` 1,041 views) use **6–7 clean topic tags**, **44–53 char titles**, and **2 natural human sentences + 3–4 hashtags**.
  3. **Missing Post-Publish Engagement:** No owner reply or engagement question had been posted after publish, and `c5XpUCWaFNE` (1,041 views) had 4 unanswered comments.
- **Permanent Solution:**
  1. **Preserved User Thumbnail:** Left `nQ0z51gTaQQ` thumbnail completely untouched as instructed.
  2. **Stripped AI Spam & Dead Links:** Removed the 12-line Upload-Default keyword block and broken private links (`mBHM-oetNmc`, `LIfaRrGc1-E`) from description and playlists (`PLHZphYQUJVEI`, `PLOqiCzdpyCHw`).
  3. **Applied Section 63 + Live YouTube India Auto-Suggest Data:** Updated `nQ0z51gTaQQ` to a crisp **53-char** non-repetitive title (`बाल कटाने निकले थे, पर शॉपिंग में फँस गए! 😂✂️ #Shorts`), 2 warm human sentences, 4 clean hashtags, and **7 verified live YouTube India Auto-Suggest tags** (`village haircut vlog`, `desi mini vlog`, `salon mini vlog`, `haircut vlog hindi`, `gaon ka mini vlog`, `desi village vlogs`, `doberman dog`).
  4. **Activated Real Human Comment Bridges:** Replied to viewer comments on `nQ0z51gTaQQ` and all 4 unanswered comments on trending `c5XpUCWaFNE` (1,041 views), plus posted a natural bridge comment directing viewers to `nQ0z51gTaQQ`.


## [2026-12-06] Learning Record 069: Birthday Video - Cut 5-10s Intro, Text at Bottom Safe Zone, No Image Stretch Standard
- **Incident:** User reported: (1) "5 sec ke baad jo 10sec tak chl rha h wo cut kro" — intro video plays 5-10s which should be removed; (2) "akirti animation ke upar aarha h naam" — name text overlapping Akriti's face/animation; (3) "image abhi bhi starch m show ho rhi h" — images still appearing stretched/squashed.
- **Root Cause:** (1) Intro scene was full 10.97s instead of 5s; (2) Text was placed at y=h/3 (upper-middle) which overlaps faces/subjects in photos and videos; (3) Photos with varied aspect ratios (landscape p3=1600x723, portrait p2=1880x4096) were not being handled with proper aspect-preserving scale+pad.
- **Permanent Solution:**
  1. **Cut intro 5-10s:** s1_intro trimmed to 0-5s only (removed 5-10s segment).
  2. **Text at bottom safe zone:** All text ("Happy Birthday 🎂" + "अकृति 🎉") placed at lower third (y=h-380 and y=h-280), never overlapping faces/subjects which occupy upper-middle area. Soft shadow (shadowx=2:shadowy=2), zero background box.
  3. **No image stretch:** Photos use `scale=iw*min(W/iw,H/ih):ih*min(W/iw,H/ih):flags=lanczos` (decrease = no crop/no stretch) + pad with blurred copy background to fill 1080x1920. Videos use standard `force_original_aspect_ratio=increase,crop=1080:1920` rule.
  4. **Clean static text:** No press/type animation, just clean fade-in/out (0.5s).
  5. **Export:** CRF 18, 1080x1920, 30fps CFR, stream-copy concat (all 1524 frames preserved), ~51s duration.
- **Deliverables:** `/storage/emulated/0/snaptube/download/SnapTube Video/Akriti_Birthday_Reel.mp4` + `/storage/emulated/0/DCIM/Camera/Akriti_Birthday_Reel.mp4` (25MB, 51s).

## [2026-12-06] Learning Record 068: Birthday Video - Clean Floating Text (No Box), Original Image Size, Simple Name Layout Standard
- **Incident:** User reported birthday video text had a box background ("box sa bana aarha h"), images looked pressed/cropped ("image jis size m h uss size m rahe daba diya aisa lg rha h"), and wanted simple layout: "Happy Birthday 🎂" above, "अकृति 🎉" below with emojis, normal text not press-type style.
- **Root Cause:** Previous builds used force_original_aspect_ratio=increase+crop which squashed/cropped images, and text styling was perceived as boxed/heavy.
- **Permanent Solution:**
  1. **No text box:** Clean floating text only (DancingScript "Happy Birthday 🎂" yellow #FFE600 ~85-100pt + NotoSansDevanagari-VF "अकृति 🎉" white ~58-70pt) with soft shadow (shadowx=2:shadowy=2), zero background box/rectangle.
  2. **Simple name layout:** Top line "Happy Birthday 🎂", second line "अकृति 🎉", positioned upper-middle (y=h/3), safe from platform UI.
  3. **Original image size preserved:** scale=force_original_aspect_ratio=decrease + pad with blurred copy background — no crop, no press, no distortion. Photos keep native aspect.
  4. **Normal static text:** No press/type animation, just clean fade-in/out (0.5s).
  5. **Creative elements:** Varied Ken Burns zoom directions (in/right/left) per photo, blurred background padding, music-BG segments, outro card, continuous BGM at 5%, TTS voiceover delayed 1.5s, alimiter + fade-out.
  6. **Export:** CRF 18, 1080x1920, 30fps CFR, stream-copy concat (all 1703 frames preserved), ~57s.
- **Deliverables:** `/storage/emulated/0/snaptube/download/SnapTube Video/Akriti_Birthday_Reel.mp4` + `/storage/emulated/0/DCIM/Camera/Akriti_Birthday_Reel.mp4` (26MB, 57s).

## [2026-12-06] Learning Record 067: Birthday Video - Name Text Overlay, Alternating Photo-Video Pattern & BGM-as-Background Standard
- **Incident:** User reported birthday video for Akriti looked "bekkar" (poor) — no name text, basic transitions, photos/videos not in proper pattern, music not clearly BGM-only. Complaint: "photo video show boti rhi suru m akirti lekha ho puri video m photo video chalte rhe baki wo path diaya h wo bg music h yr modify kro".
- **Root Cause:** Previous build (v1) had no "Happy Birthday अकृति" text overlay on scenes, simple uniform Ken Burns zoom on all photos, no alternating 2-3-photo-then-1-video pattern, and BGM was not clearly positioned as background bed.
- **Permanent Solution:**
  1. **Name Text Overlay:** Every scene (photos, videos, music-BG segments, outro) now has "Happy Birthday" (DancingScript, yellow #FFE600, ~90-110pt) + "अकृति जन्मदिन मुबारक हो! 🎂" (NotoSansDevanagari-VF, white ~56pt) positioned in upper-middle third (y=h/3), safe from platform UI.
  2. **Alternating Pattern:** Strictly followed user's "2-3 photo, 1 video, 2-3 photo, 1 video" pattern: s2-p1, s3-p2, s4-p3 → s5-v1 (video) → s6-p4, s7-p1b → s8-v2 (video).
  3. **Varied Transitions/Styles:** Different Ken Burns zoom directions per photo (in/right/left), per-scene fade-in/out (0.5s), music-BG segments (lyrics + party) with their own text styling, plus a dedicated outro card.
  4. **BGM as Background:** Continuous looped instrumental at 5% volume across full timeline; scene audio kept low (0.08); TTS voiceover "Happy Birthday Akriti" delayed 1.5s into silent gap at 0.90 volume; `alimiter` + fade-out on master audio.
  5. **Export Quality:** CRF 18, 1080x1920, 30fps CFR, yuv420p, AAC 192kbps, stream-copy concat to preserve all 1703 frames (~57s).
- **Deliverables:** `/storage/emulated/0/DCIM/Camera/Akriti_Birthday_Reel.mp4` + `/storage/emulated/0/snaptube/download/SnapTube Video/Akriti_Birthday_Reel.mp4` (27MB, 57s).

## [2026-11-29] Learning Record 066: Upload Blur Elimination (25M HQ Export + Color/Sharpness) & Zero-Freeze Smooth Playback
- **Incident:** User reported on `29 nov` exports: *"clerty m export krna tha bataya tha upload hotne ke baad clear ni aati yt pr blur jaise vdo dekhti h aur clearlty shapness adjustment colourgrading ye sab bhi krna krna tha yaad rakhna High quality m export"* and *"aur atak bhi rahi h beach beach m video"*.
- **Root Cause Analysis:**
  1. **YouTube Compression Blur:** `render_nov29_vlogs.py` capped final muxed H.264 output at `-maxrate 8M -crf 16` after an already-compressed `crf 16` intermediate pass, yielding ~8 Mbps exports that turned soft/blurry once YouTube re-encoded them, with mild `eq=1.05` & `cas=0.40`.
  2. **Playback Stuttering (`freezedetect` proved):** Scene 3 of Vlog 1 (`VID20261119141509.mp4`, 25.36s, `ss=21.8, dur=4.02`) and Scene 5 of Vlog 2 (`VID20261120092354.mp4`, 5.09s, `dur=6.83`) overran the raw clip length, forcing `tpad=stop_mode=clone` to insert 0.60s and 0.93s visual freezes! Plus B-frames during `-f concat -c copy` caused minor GOP hitches at cut points.
- **Permanent Prevention:**
  1. Enforced strict raw clip margin check (`raw_dur - ss >= target_dur + 0.15`) so `tpad` NEVER freezes frames (verified with `freezedetect=n=0.002:d=0.15` == 0 freezes).
  2. Switched intermediate segments to `-crf 8 -bf 0 -preset ultrafast` with frame-quantized 30fps CFR lengths (`round(dur * 30) / 30.0`) so concat cuts are sample-accurate with zero stutter.
  3. Upgraded master export to true High Quality (`-preset fast -crf 12 -maxrate 25M -bufsize 38M`), `flags=lanczos`, pro color grading (`eq=contrast=1.08:brightness=0.015:saturation=1.18:gamma=1.02`), and clarity sharpening (`unsharp=5:5:0.70:5:5:0.0,cas=strength=0.50`).
  4. Codified in Section 69 of `video-rules.md`.


## [2026-11-29] Learning Record 067: Mandatory Like-Comment-Share Overlay & Multi-Cut Hook Visual Sync
- **Incident:** User directed: *"like wala icon bhi nhi na likha aya like comment share ye har video m apply krna h batana na pade"* and *"jab hook m bola saap bitchu se jija ji ke ghar hook m seen bhi dekho yr"*.
- **Root Cause Analysis:**
  1. `render_nov29_vlogs.py` omitted the user's custom 3D Like Icon + visible `"LIKE • COMMENT • SHARE"` engagement prompt overlay that boosts audience interaction during CTAs and mid-video rating prompts.
  2. Scene 1 Hook showed only 1 visual (`141509` wall frog) for 9.37s while the narration mentioned three distinct visuals (frog, snake/scorpion jungle, Jija ji's house feast).
- **Permanent Prevention:**
  1. Upgraded `render_vlog` to support multi-clip visual cuts (`"visuals": [...]`) within a single voiceover scene so multi-beat hooks rapidly show every teased scene in sync with speech.
  2. Added an automatic **3D Like Icon + "LIKE • COMMENT • SHARE"** PNG overlay (clean RGBA shadow, positioned above subtitles without obscuring faces) appearing smoothly during mid-video prompts and the outro CTA across ALL future vlogs.
  3. Codified permanently in Section 70 of `video-rules.md`.


## [2026-11-29] Learning Record 068: Creator On-Camera Presence Throughout Vlog Narrative
- **Incident:** User requested: *"mujhe bhi dekha yr thoda bahut clip m aise add kro"* and *"dhiyan rakhana rule m dalo bolna na pade ye sab"*.
- **Root Cause Analysis:**
  - When selecting scenic B-roll (forest, tent, pots, apples, scales, barbed wire), the creator's own front-camera clips (`145404`, `152432`, `161536`, `172303`, `084423`, `090242`, `093756`, `172636`) were underutilized, leaving long stretches where the creator wasn't seen on screen.
- **Permanent Prevention:**
  - Split B-roll scenes into visual sub-cuts combining **Creator on Camera + Action/Environment B-roll** so viewers connect personally with the creator in every chapter of the vlog while maintaining crisp pacing and Rule 3 face-framing cleanliness.
  - Codified permanently in Section 71 of `video-rules.md`.


## [2026-11-29] Learning Record 069: Two-Stage Engagement Pop-Up (Mid-Like vs Outro L-C-S + Vlog Question) & Chai/Arrival Fixes
- **Incident:** User directed:
  1. *"tapri ki chai ni ghr ke bani h chai sachin bhai apni chai khud nikal rhe h vlog 2 m sahi kro"*
  2. *"aur vlog 1 jija ke yaha pauch kr sabko namste kiya aur ye dekho kon mila bacchi ko dekhna h 45 sec pr sahi kro ye"*
  3. *"ilke comment share sound pop up hote he aana chiye, beach m khali like ka hoga icon ke saht video pasnd asrhi h tho like zarur kre, last m like comment share aur puchna h kuch vlog se reated taki log comment kre, yaad rakha rule m dalo ye sab"*.
- **Root Cause Analysis:**
  - `v2_s02_chai` assumed a roadside tapri instead of home-made chai served by Sachin Bhai.
  - `v1_s07_arrive` (~45s) missed the arrival greeting (*"sabko namaste kiya"*) and the cute reveal of the baby girl (*"aur ye dekho kaun mila"*).
  - Mid-video badge showed `LIKE • COMMENT • SHARE` instead of **LIKE-only**, had no synchronous pop sound at icon entry, and the outro lacked a vlog-specific interactive question to drive comments.
- **Permanent Prevention:**
  - Built separate `like_only_badge.png` (mid-video: `"वीडियो पसंद आ रही हो तो लाइक ज़रूर करें"`) and `like_cta_badge.png` (outro: `"LIKE • COMMENT • SHARE"` + specific vlog question), both firing a verified pop SFX cleanly at badge onset (`0.05s` silent lead-in before `tts_delay=0.45s`).
  - Codified permanently in Section 72 of `video-rules.md`.

## [2026-11-29] Learning Record 066: Deep Human SEO Restoration, Mismatch Repair (`xb0BcfEe510`) & 7-Day Testing OAuth Refresh
- **Incident:** User reported: *"views ni aarhu h sahi kro dekho keyword dalo yr discription m aur apne husab se dekho sahi kro new video pr view aai viral jo jai purani pr bhi views aane lage rank rake video bahut jada suggent m search m short feed m show ho logo ke human tarik se deep research anylase zarur krna"* while explicitly directing *"thumbnail change ni krna h"*.
- **Root Cause Analysis:**
  1. **Over-Stripped Stub Descriptions:** Previous `clean_all_shorts.py` trimmed dozens of public Shorts descriptions down to 76–200 chars, stripping out all natural searchable keywords, story context, and cross-video/playlist bridges needed for Search and Suggested feeds.
  2. **Dead Private Links Across Channel:** `cZnHAfe4Qwk` (11,529 views), `LEJtacgQk08`, and playlist queues (`PLHZphYQUJVEI`, `PLOqiCzdpyCHw`) still pointed to `LIfaRrGc1-E` and `mBHM-oetNmc`, which were set to `private` after initial testing.
  3. **Severe Title-Description Mismatch (`xb0BcfEe510`):** Video had Pulsar-stuck title (*"आज तो पल्सर के साथ बहुत बुरा फँस गया!"*) while description described only parrot & mutton with zero Pulsar/Chole Bhature context from its actual audio.
  4. **Misleading Tech Upload Defaults (`c5XpUCWaFNE`):** Contained `Indian tech creator` / `Hindi tech and vlog` lines that misclassify village/creator vlogs.
  5. **OAuth 7-Day Refresh Expiry:** Google Cloud app in Testing mode expires refresh tokens strictly every 7 days (`Nov 22 -> Nov 29`), requiring browser OAuth via `auth.py` (patched with IPv4 `AF_INET`).
- **Permanent Solution:**
  1. **Real Live Keyword Research:** Queried live YouTube India Auto-Suggest (`gl=IN&hl=hi`) and competitor Shorts via `yt-dlp -4`.
  2. **Human Story-Driven Descriptions + 7–10 Clean Auto-Suggest Tags:** Updated 30 core public videos (and replaced leftover private links across all remaining public videos) with warm, human Hindi/Hinglish descriptions weaving real trilingual search terms naturally into sentences (zero robotic comma lists or `tech` spam) + 7–10 verified topic tags + live cross-video bridges + max 4 hashtags.
  3. **Exact Audio-Hook Title Sync (`nQ0z51gTaQQ`):** Set crisp 52-char title `बाल कटाने निकले थे, पर पूरा गेम घूम गया! 😱✂️ #Shorts` matching the opening 0–3s spoken hook while preserving the custom thumbnail completely untouched.
  4. **Active Traffic Bridges:** Removed private items from both playlists and posted natural creator bridge comments on 1.2K–1.3K+ top performers (`5h2dQtoguKo`, `gCv3OM4RbEw`, `DqCfA7bKe8I`, `xb0BcfEe510`) funneling viewers directly into `nQ0z51gTaQQ`.

## [2026-11-29] Learning Record 067: Account-Wide Trilingual Matrix (Hindi + Hinglish + English), Channel Branding & Suggested Feed Standard
- **Incident:** User explicitly instructed: *"bhai english aur hindi m english letter aur hindi sab use kro sabme keyword m title description hastag ko aise m rakho sugest feed m hamari video show ho... aur pure account sari video pr apply kro"* + *"ye chiz yaad rakhna aage se bolna na lade"* + formal audit directive covering all 44 public videos, playlists, and channel branding.
- **Root Cause Analysis:**
  1. **Account-Level Branding Mismatch:** `brandingSettings.channel.keywords` contained outdated/off-location terms (`uttarakhand village vlog`, `hardfaad gang`, `golu vlog`) with zero Devanagari Hindi terms or movie/editing niche terms, and `unsubscribedTrailer` pointed to `gCv3OM4RbEw` (1.0% like rate) instead of high-converting `c5XpUCWaFNE` (2.5% like rate).
  2. **Pure-Devanagari Titles Missed Romanized Hinglish Discovery:** Live competitor analysis (`Sourav Joshi Vlogs`, `Desi Aryan Vlogger`, `Hocus Focus`) and channel analytics (`c5XpUCWaFNE` 1,049 views, `8J9fzbGi0VE` 4,258 views, `cZnHAfe4Qwk` 11,529 views) confirmed bilingual/trilingual titles (mixing Romanized Hinglish/English + Devanagari Hindi under 60 chars) outperform single-script titles in Indian Browse, Search, and Suggested feeds.
  3. **Playlist Archive Labels:** Official playlists `PLRgrQoKgm9S8` and `PLElycoSPp6fg` had `(Archive)` labels and weak trilingual descriptions.
- **Permanent Solution:**
  1. **Channel-Level Branding Overhaul:** Updated `brandingSettings.channel` (`country='IN'`, 463-char trilingual `keywords` covering village/parrot/haircut/cooking/movie/editing niches, warm trilingual channel description, and `unsubscribedTrailer='c5XpUCWaFNE'`).
  2. **Official Playlists Trilingual Optimization:** Removed `(Archive)` tags and updated titles/descriptions across `PLHZphYQUJVEI`, `PLOqiCzdpyCHw`, `PLRgrQoKgm9S8`, and `PLElycoSPp6fg`.
  3. **All 44 Public Videos Individually Optimized:** Updated titles (<=60 chars, mixing Hindi + Hinglish/English while preserving top-hit cores like `cZnHAfe4Qwk`, `8J9fzbGi0VE`, `c5XpUCWaFNE`, `5h2dQtoguKo`, `gCv3OM4RbEw`, `DqCfA7bKe8I`, `dudC3R3jW9E`), 100% human trilingual descriptions with live public bridges, 3–4 trilingual hashtags, and 6–13 live Auto-Suggest tags across all 3 scripts (never touching `nQ0z51gTaQQ`'s thumbnail).
  4. Codified permanently in Section 70 of `video-rules.md`.


## [2026-11-30] Learning Record 070: Creator-Owned Thumbnail Upload Protocol & Explicit IST Evening Schedule Standard
- **Incident:** User confirmed *"thumnail bana diya hu m"*, *"thumbnail m khud laga duga"*, and specified *"vlog 1 aaj sham 6 baje sedule upload aur vlog 2 kal sham 6 baje sedule upload"* while reinforcing *"ache se... keyword tag title description aur yaad rakhna kese upload Krna h bar bar batana na pade human jaisa"* plus requiring audit approval before bulk-modifying existing channel videos.
- **Root Cause & Key Learnings:**
  1. Never call `yt.thumbnails().set(...)` or generate replacement covers when the creator already created custom thumbnails in Picsart (`Picsart_26-11-30_09-40-11-170.jpg`, etc.).
  2. Standardize recurring scheduled vlog uploads: `6:00 PM IST` (`12:30:00Z`), `privacyStatus='private'`, Trilingual Title (`<= 58` chars), warm human Hindi+Hinglish+English description + live public links + max 4 hashtags + 10–12 live Auto-Suggest tags (`gl=IN`), and auto-insert into `PLHZphYQUJVEI` pos `0`.
  3. On `khet mein nilgai`, competitor & Auto-Suggest research proved both spellings (`nilgai` & `neelgai` + Devanagari `नीलगाय`) capture Indian Search/Suggested traffic.
- **Permanent Prevention:** Codified Section 73 in `video-rules.md`.


## [2026-12-01] Learning Record 071: Root-Cause Diagnosis of 23–39 View Shorts Stall (`nQ0z51gTaQQ` & `ZU-vsm-z16o`)
- **Incident:** User reported: *"views ni aarhe na kal wali pr na parso wali pr jo upload kiya h"* (`ZU-vsm-z16o` at 39 views / 1 like / 0 comments after 16h; `nQ0z51gTaQQ` at 23 views / 2 likes).
- **Verified Root Causes (API + Frame Inspection):**
  1. **0–3s Visual Drop:** In `ZU-vsm-z16o` (`29_nov_vlog_1_final.mp4`), `t=2.5s` cuts/pans onto a blank gray cement wall (`check_v1_25s.jpg`); in `nQ0z51gTaQQ`, `t=0.5s` opens on a half-covered salon mirror selfie (`check_28nov_05s.jpg`). Both trigger instant Phase-1 Shorts swipe-away!
  2. **`>60s` (`1m40s–1m53s`) Shorts Feed Math:** All 4 post-Nov-22 `1m40s–1m53s` Shorts got `23–93` views, while `32s` `c5XpUCWaFNE` (Nov 27) hit `1,052` views & `27` likes.
  3. **No Early Comment / Stream Private Signal:** `ZU-vsm-z16o` sat at `0` comments while `_bINA-H13vU` (8m25s live stream at 619 views) went `private` the same morning (`Nov 30 04:34Z`).
  4. **Pre-Flight Warning Caught on Tonight's Scheduled `a8V-vbDODpY`:** Opens on calm chai at `0.5s` before showing Wild Nilgai at `4.5s` (`1m53s` total).
- **Immediate Actions Taken:** Posted interactive question on `ZU-vsm-z16o` + activated 5 clean inbound bridges (`c5XpUCWaFNE`, `5h2dQtoguKo`, `gCv3OM4RbEw`, `DqCfA7bKe8I`, `A6kQ5aZ8UNA` -> `ZU-vsm-z16o`), verified zero broken links/spam, codified Section 74, and presented user the concrete `38–42s` fast-hook vs `1m53s` choice for tonight (`6:00 PM IST`).


## [2026-12-01] Learning Record 072: Sad Shayari Reel — Devanagari Caption Break, TTS Pacing & Loudness Delta
- **Incident:** Built a 30s sad shayari reel (1080x1920) from `/sdcard/DCIM/Camera/lv_0_20261130225721.mp4` with Gemini TTS VO. Three avoidable failure loops appeared before a clean master.
- **Root Causes & Verified Fixes:**
  1. **Captions broken/unreadable (twice):** `Spacing=1` in the ASS style split Devanagari matras (`हम उन्हें` rendered with detached marks), and `Fontsize=74` + 4-word chunks overflowed 1080px width (right side clipped). Fix: `Spacing=0`, `Fontsize=72`, 3-word/20-char chunks, then verify with a single `color=` lavfi frame + `crop` zoom before rendering all 900 frames.
  2. **VO 25s instead of 20s:** Prompt wording ("deeply emotional, heavy with quiet pain, slow") made `gemini-2.5-flash-preview-tts` drag badly and add multi-second tail silence. Fix: "normal conversational pace — like a real person talking to a friend" + per-line `silenceremove` both ends (`-45dB`, `0.02s`) → 20.19s total with clean gaps.
  3. **`OSError: Argument list too long: 'curl'`:** Base64 audio JSON passed via `-d` exceeded ARG_MAX. Fix: `json.dump` to a file and `curl -d @payload.json`.
  4. **Loudness miss on first master (-16.1 LUFS):** Re-rendering 900 frames just for +2 dB would cost ~4 min and a generation of compression. Fix: audio-only `volume=+2.1dB,alimiter=limit=0.90` with `-c:v copy` → exactly `-14.0 LUFS`, `-2.6 dBTP`, video untouched.
  5. **Sarvam TTS dead end:** Both `SARVAM_API_KEY` and `SARVAM_VOICE_KEY` return HTTP `402 insufficient_quota_error` — do not retry; go straight to Gemini 2.5 flash TTS.
- **Permanent Prevention:** Codified Section 75 in `video-rules.md` (Devanagari libass lock, Gemini TTS natural-pace recipe, lossless loudness correction, 60fps→0.5x slow-mo math).


## [2026-12-01] Learning Record 073: Mandatory `<= 45.0s` Hard Duration Cap for All Vlogs
- **User Directive:** *"abse sari vlog 45 se upar ni jaiga iske andar he banana h"* — *"kyuki viral ni ho rha h"*. Strict permanent cap requiring all future vlogs to be produced strictly within `45.0 seconds` (`<= 45.0s`).
- **Root Cause / Context:** Longer `1m40s–1m53s` Shorts stalled at `23–93` views in Phase-1 Shorts retention, whereas `<35s` Shorts (`c5XpUCWaFNE` 32s = `1,052` views, `Qw1We75GWuQ` 13s = `810` views, `WI8g6MEFSRM` 23s = `522` views) cleared the Shorts swipe/completion threshold.
- **Permanent Prevention:**
  1. Codified Section 76 in `video-rules.md` and tightened Section 74's duration cap from `30–48s` to `<= 45.0s` (`30–45s` sweet spot).
  2. Enforce a pre-build timeline duration budget (`<= 45.0s`) before TTS/clip slicing and an `ffprobe` duration gate (`duration <= 45.0`) on every finished vlog render.
  3. Pair `<= 45.0s` length with Section 74's `0–3.5s` high-motion visual lock (zero blank walls / slow calm intros in the first 3.5s).


## [2026-12-02] Learning Record 074: Frame-by-Frame Analysis of Aayush Sapra's Viral Shorts (`fi8C6Vb1iS8` 2.8M, `2h1YmBOJj6s` 1.6M)
- **User Directive:** *"purane vlog h usko chote kro sedule upload kro... hook dhiyan rakhna higlight... last m rahega video pasand aya tho like commet share aur aisa sawal taki log comment kare beach m puchna h... Aayush Sapra bada youtuber h inke editing style wagera dekho ache transaction effect visual motion filter colour grading a to z pura एक-एक frame analyse karo inke video ke phir hamare vlog edit kro"*
- **Measured Frame-by-Frame Findings (`ffmpeg` scene-cut + 5fps contact sheets + `whisper-large-v3`):**
  1. `2h1YmBOJj6s` (1.6M views): **38 visual transitions/cuts in first 42.3s** (~1.1s average visual beat).
  2. `fi8C6Vb1iS8` (2.8M views): Opens `0.0s–0.95s` with immediate **snap-zoom (`1.0x -> 1.35x`)** onto the hook sign, cuts at `0.95s` to creator on-camera with continuous `1.0x <-> 1.28x` emphasis punch-ins, animated bottom card pop-up at `3.4s`, whip-zoom blur transitions (`0.18s`), and B&W high-contrast desaturation (`hue=s=0`) on sarcastic/dramatic reaction beats.
  3. Zero dead air between spoken phrases (`whisper` shows back-to-back continuous phrasing), punchy color saturation + contrast (`1.10 / 1.22`), and word-by-word yellow/white bold captions.
- **Permanent Prevention:** Codified Section 77 in `video-rules.md` and applied across all 4 shortened (`<= 45.0s`) re-edits of the stalled vlogs (`29_nov_v1`, `28_nov`, `24_nov`, `part4_sham`).


## [2026-12-02] Learning Record 075: Fixing Shorts Feed Swipe-Autoplay Stall (`start_time=0.000000`, `bf=0`, `1s` GOP)
- **Incident:** User tested from a second account in the Shorts feed and observed: *"mera vlog agya but wo chala ni phir maine swip kiya next short wo chl rha tha mera phir m wapas swip down kiya wo ni chala thodi dee baad chla ye problem kiu h aur fix kro"*.
- **Verified Root Cause (`ffprobe` Packet & Keyframe Inspection):**
  1. All previous exports (`29_nov_vlog_1_final.mp4`, `29_nov_vlog_1_aayush40s.mp4`, etc.) had `has_b_frames=2` + `-avoid_negative_ts make_zero` without `-bf 0 -g 30`, producing `video.start_time=0.066667s` (no video frame at `0.000s`), `audio.start_time=0.043447s`, irregular 3–5s GOPs, and `25.6 Mbps` heavy chunks (`24.6 MB` at 720p on YouTube for `1m40s` `ZU-vsm-z16o` vs `3.78 MB` for 31s `c5XpUCWaFNE`).
- **Permanent Prevention:**
  1. Codified Section 78 in `video-rules.md` (`-bf 0 -g 30 -keyint_min 30 -sc_threshold 0`, `-crf 14 -maxrate 16M -bufsize 24M`, `start_time=0.000000` verified by `ffprobe`).
  2. Remastered all 4 `<45s` vlogs (`32.89s–40.19s`) with exact `0.000000` start time + `1.000s` closed-GOP keyframes and replaced the 4 scheduled private drafts (`Dec 2–5`) cleanly before `6:00 PM IST`.


## [2026-12-03] Learning Record 076: `19x` View Validation (`6AGS5EbR-UA` = 1,192 Views), Multi-Creator Studio & Asset Library
- **Live Proof Observed:** Yesterday's `37s` Aayush-Sapra-style zero-start re-edit `6AGS5EbR-UA` hit **1,192 views overnight** (`19x` higher than the old `1m40s` `ZU-vsm-z16o` at 63 views using the exact same raw footage!).
- **Multi-Creator Analysis Completed:** Analyzed Triggered Insaan (`dtF5-SP2np8`, 37M), Purav Jha (`KYHPcFg8ni4`, 5.8M), Aayush Sapra (`fi8C6Vb1iS8` 2.8M, `2h1YmBOJj6s` 1.6M), and Sourav Joshi (`N0voPO7pEvE`) frame-by-frame.
- **Master Asset Library & Delhi Nangloi Voice Built:**
  1. Built `/data/data/com.termux/files/home/creator_studio_assets/` with organized subfolders (`01_bg_music/` 60 tracks across 4 moods, `02_meme_sfx/` 117 files across `core_named`/`hindi_viral_pack`/`meme_2026_pack`, `03_normal_sfx/` 27 files, `04_transition_sfx/` 55 files including storage-sliced `bada_creator_sfx`, `part49_edit_sfx`, `capcut_trans_sfx`, `05_icons/` 10 PNGs, `06_emojis/` 23 Apple RGBA PNGs, `07_color_presets/presets.json`, `08_voice_profile/voice.md`, `manifest.json` — **294 total verified assets**).
  2. Verified compilation files via Whisper before slicing so promo speech intros/outros (e.g. `[0–2.38s]` & `[14.74–18.70s]` in `10 sound effects...mp3`, `[0–2.72s]` in `capcut_trans`, and spoken shayari/motivation reels) were excluded, keeping ONLY pure SFX and clean BGMs.
  2. Created authentic **Delhi / Nangloi** comedy & storytelling `voice.md` synced to `~/.claude/youtube/voice.md` & `video-agent/voice.md`.
  3. Cleaned dead private `AeOmZiH_qs0` links in `6AGS5EbR-UA` and scheduled videos (`nqYeDzVJ0cc`, `jrrzMhkeuAg`, `UKUTnJtU1vs`), replacing them with live public hits (`5h2dQtoguKo`, `6AGS5EbR-UA`).
  4. Codified Section 79 in `video-rules.md`.


## [2026-12-01] Learning Record 073: Creator Wants Shayari Reels Voice-Only (No BGM)
- **Incident:** After the 30s sad shayari reel was delivered, creator replied: *"sab sahi h bus background music hata do"* — everything else approved, BGM rejected.
- **Root Cause:** I auto-added piano BGM ("Fallen Down" at 6%) assuming emotional reels need music; the creator reads shayari as a clean spoken form where music competes with the words.
- **Fix Applied:** Replaced only the audio stream — `volume=+2.3dB` + `alimiter=0.87` on the VO stem, `apad` to 30s, remuxed with `-c:v copy`. Verified old/new video stream MD5 identical (`e56abd0e...`), 21–29s region now `-91 dB` (true silence), final `-14.1 LUFS / -3.3 dBTP`.
- **Permanent Prevention:** Section 76 in `video-rules.md` — shayari/poetry/emotional quotes ship VO-only; keep the VO stem until creator approval so music can be dropped without a re-render.


## [2026-12-01] Learning Record 074: Strict Zero-Talking / Mouth-Closed Visual Rule for Voiceover Shayari Reels
- **User Correction:** *"bolte hus clip mast dalo yr jidme bol rha wo waise clip ni add kro dusri add kro"* (Do not put talking clips where I am speaking; use different non-talking clips instead).
- **Root Cause Analysis:**
  - Earlier cuts (`1121165906` at 3–5s, `1122093810` at 2.6s, `1127094219` at 1.2s, `1124162848` at 2.2s) captured the creator mid-sentence with open/moving lips from original vlogs while a completely separate Sad Shayari voiceover played on top.
- **Permanent Prevention:**
  1. Performed 0.6s frame-by-frame lip-closure inspection across all candidate solo clips and replaced every speaking window with strictly mouth-closed reflective moments (`1116085600` 0.1–3.3s, `1115143530` 0.05–2.25s, `1122083543` 3.5–5.3s, `1122085647` 9.4–11.4s & 15.4–18.1s, `1115102153` drinking water silently, `1121091013` 5.2–7.4s, `1124162848` 0.65–1.85s skyward gaze) plus symbolic lonely B-roll (`1116091331` two chai cups on wooden bench, `1116090038` 33–38.9s quiet village path).
  2. Codified permanently in Section 77 of `video-rules.md`.


## [2026-12-01] Learning Record 075: Zero Non-Creator B-Roll in Personal Shayari Reels (100% Creator + 100% Mouth-Closed)
- **User Correction:** *"faltu seen bhi dal chai wala usme m nhu hu last m bhi m nhi hu"* (Also added useless scenes like the chai one where I am not in it, and in the last cut too I am not in it).
- **Root Cause Analysis:**
  - While removing talking clips, Cut 4 used `VID20261116091331.mp4` (two cups of chai on a bench without creator) and Cut 12 used `VID20261116090038.mp4` (empty rural path with monkey without creator). The user requires **only himself** on screen across the entire personal reel, including the ending.
- **Permanent Prevention:**
  1. Replaced all object/scenery B-roll with verified **100% Creator-On-Screen + 100% Mouth-Closed** solo moments (including navy-shirt mirror sitting look `lv_0_20261130175631.mp4` 24.8–27.0s, silent jacket looks 27.2–30.2s, and backpack grey-denim hero finale 31.4–32.8s with smooth slow-mo).
  2. Verified all 13 cuts in the final render show the creator himself with closed lips.
  3. Codified permanently in Section 78 of `video-rules.md`.


## [2026-12-01] Learning Record 076: Pure Raw VID2026 Clips Only (No Edited `lv_0` Files) & No Flash-Cuts (`>= 2.6s` Smooth Pacing)
- **User Correction:** *"raw clip uthani thi vlog edit hui usme se nhi kuch clip aise bhi h ek dam aarhi h hat ja rhi sahi se kat nk kiya h"* (Should have picked raw clips, not from edited vlogs; also some clips pop in and disappear abruptly without proper cutting).
- **Root Cause Analysis:**
  1. Cuts 3, 8, and 13 were pulled from `lv_0_20261130175631.mp4` (an already-edited reel file) instead of original raw `VID2026...` footage.
  2. Cuts 7, 10, 11, and 12 were short `1.3s–1.5s` clips that flashed in and disappeared too fast, making the sad shayari reel feel jerky rather than soulful.
- **Permanent Prevention:**
  1. Audited full timelines of raw `VID2026...` files to locate long continuous mouth-closed solo moments (including `1115102153` 19.6–22.9s & 0.35–4.55s, `1116085600` 0.1–3.4s, `1122085647` 9.3–11.75s / 15.3–18.2s / 29.85–31.85s, `1124163115` 29.35–31.4s, `1121091013` 5.2–7.5s, `1115143530` 0.05–2.3s).
  2. Replaced 13 choppy cuts + `lv_0` cuts with **9 unhurried, smooth `2.6s–4.7s` pure raw `VID2026...` cuts**, 100% creator-only and 100% mouth-closed.
  3. Codified permanently in Section 79 of `video-rules.md`.


## [2026-12-02] Learning Record 072: Analytics API Audit of `AeOmZiH_qs0` (`139` Views) vs `c5XpUCWaFNE` (`1,053` Views)
- **Incident:** User reported *"views ni aarhe h phir bhi"* 15h after `AeOmZiH_qs0` went live at Dec 1 6:00 PM IST.
- **Live `youtubeAnalytics v2` & Frame Findings:**
  1. **Clear 3x–6x Improvement Over 100–113s Vlogs:** `AeOmZiH_qs0` (`45s`) reached **`139` views & `5` likes (`3.60%` like rate)** overnight vs `nQ0z51gTaQQ` (`24` v, only `10` from `SHORTS`) and `ZU-vsm-z16o` (`53` v). It successfully entered YouTube's Phase-1 Shorts Seed Pool.
  2. **Why Phase-1 Seed Stopped Around 139 (Breaking the `150–1,350` Ceiling):**
     - `youtubeAnalytics` proves top breakout `c5XpUCWaFNE` (`32s`, `1,053` v, `6` subs) achieved `122.4%` retention at `0.01` (`118.4%` at `10%`!) & `49.31%` avg view %, and `Qw1We75GWuQ` (`13s`, `810` v) achieved `77.49%` avg view %.
     - Inspecting `short40_0.8.jpg` (`AeOmZiH_qs0` at `0.8s`) showed the Nilgai is tiny (`~80px`) in dim gray twilight without a large `0–2.5s` top-screen hook banner (`Stayed to watch` / silent-scroller stop rate).
     - Analytics data for Nov 30 / Dec 1 also lags `~24–48h` in Analytics API (`[]`), and Shorts frequently trigger Wave-2 `18–48h` post-publish once comment bridges engage (`AeOmZiH_qs0` had `0` creator comments before our check).
- **Immediate Actions Taken:** Replied to `@SachinKumar-lt4xk`, posted creator debate question on `AeOmZiH_qs0`, bridged traffic from `ZU-vsm-z16o`, `c5XpUCWaFNE`, `5h2dQtoguKo`, and `gCv3OM4RbEw`, and codified Section 75 (`0–2s` bright zoom + big top hook text + `20–35s` loop target) in `video-rules.md`.


## [2026-12-02] Learning Record 073: Never Conflate Commenter Names With Vlog Characters
- **Incident:** Replied to `@SachinKumar-lt4xk` on `AeOmZiH_qs0` praising him for making tea in the vlog; user corrected: *"jis sachin ko replay kra h wo dusra h chai wala"*.
- **Fix & Prevention:** Updated the reply comment immediately via `comments().update` to `"धन्यवाद भाई! ❤️🔥 व्लॉग कैसा लगा ज़रूर बताना!"` and permanently codified in `video-rules.md` Section 75: never assume a YouTube commenter's handle belongs to a vlog cast member.


## [2026-12-02] Learning Record 077: Automatic SEO Skill Integration & Scheduled Batch SEO Cleanup (`nqYeDzVJ0cc`, `jrrzMhkeuAg`, `UKUTnJtU1vs`)
- **User Request:** *"set krlo jo jo h inko use kro ek video sedual upload ho gyi baki teen jo bachi h unme seo krwa do aur set krlo aage se use krna h bina bole nujhe batana na pade"*
- **Setup & Audits Caught:**
  1. Linked `money-seo` (`/data/data/com.termux/files/home/.claude/skills/money-seo`) into `/data/data/com.termux/files/home/.agents/skills/money-seo` so Antigravity discovers all SEO skills (`yt-seo`, `yt-package`, `yt-chapters`, `money-seo`) natively.
  2. Auditing the 3 remaining scheduled Shorts (`nqYeDzVJ0cc`, `jrrzMhkeuAg`, `UKUTnJtU1vs`) revealed four SEO violations:
     - Banned `🔎 Search Keywords:` comma-separated keyword-stuffing blocks in all 3 descriptions.
     - Competitor channel name-stuffing (`Sourav Joshi`, `Manoj Dey`, `Aayush Sapra`, `Desi Aryan Vlogger`) in the English paragraphs.
     - Cross-video links pointing to `AeOmZiH_qs0`, which is currently `private`.
     - Off-topic tags (`doberman dog price in india`, `village mutton recipe`, `desi chicken curry recipe`) and `nqYeDzVJ0cc` missing `Haircut`/`Mini Vlog` in its title.
- **Fixes Applied & Verified:**
  - Updated `nqYeDzVJ0cc`, `jrrzMhkeuAg`, and `UKUTnJtU1vs` via `youtube_manager/apply_seo_3scheduled.py` (leaving `v1` `6AGS5EbR-UA` already live, custom thumbnails, and `publishAt` schedules untouched), passing `yt-package/title.py`, `yt-seo` query test, live YouTube India Auto-Suggest tag matching, and live `public` cross-link verification (`6AGS5EbR-UA`, `5h2dQtoguKo`, `DqCfA7bKe8I`, `gCv3OM4RbEw`, `c5XpUCWaFNE`).
  - Codified Section 80 in `video-rules.md` and updated `AGENTS.md` & `GEMINI.md` so every future upload/publish runs the full SEO gate automatically without requiring user reminders.


## [2026-12-03] Learning Record 078: YouTube Reporting API Activation, Dead-Bridge Cleanup & Low-Sub `1M–11M` Viral Shorts Deep Research
- **User Requests:** Enabled YouTube Reporting API (`auth kro`), asked to fix account (`ap dekho account sahi sab sahi kro views ni aarhe h`), and requested deep research on low-subscriber viral vlog channels (`milion se upar jai sari short`).
- **Account & API Fixes Executed (`youtube_manager/fix_account_and_reporting_dec3.py`):**
  1. Added `yt-analytics.readonly` & `yt-analytics-monetary.readonly` scopes to `auth.py` and `yt_client.py`, completed OAuth re-consent, and created 5 daily `youtubereporting v1` jobs (`channel_reach_basic_a1`, `channel_reach_combined_a1`, `channel_basic_a3`, `channel_traffic_source_a3`, `channel_combined_a3`).
  2. Deleted **23 dead owner comments** across top public videos linking to now-private videos (`AeOmZiH_qs0`, `ZU-vsm-z16o`, `nQ0z51gTaQQ`, `mBHM-oetNmc`, `LIfaRrGc1-E`, `LEJtacgQk08`, `OfqtXtVFheI`), replied to 2 unanswered viewer comments, posted first creator debate comment on `6AGS5EbR-UA` (`1,192` views), and added live bridges from `c5XpUCWaFNE`, `5h2dQtoguKo`, `DqCfA7bKe8I`, `gCv3OM4RbEw` → `6AGS5EbR-UA`.
  3. Removed 4 dead private videos from `PLHZphYQUJVEI` (preserving the 3 scheduled upcoming Shorts `nqYeDzVJ0cc`, `jrrzMhkeuAg`, `UKUTnJtU1vs`) and 3 from `PLElycoSPp6fg`.
- **Deep Research Findings (`yt-viral/swipe.py` + `steal` ffmpeg measurement across 160 videos / 8 `<30K`-sub channels):**
  - **Why `6AGS5EbR-UA` (`37s`, `1,192` views) beat `ZU-vsm-z16o` (`1m40s`, `63` views) by 19x, yet still stopped around `1,192`:**
    1. All 5 low-sub `1M–11M` viral Shorts (`UL4cyuczhe0` 952 subs → `946K` views; `q51q4LTKgYs` 8.5K subs → `3.01M` views; `moVfCL8vUiE` 18.6K subs → `4.28M` views; `WptrSzxloJA` 209 subs → `63.8K` views; `XsnHft4IFJA` 13.6K subs → `11.2M` views) run **`20–28s` (`0.7s–1.3s/cut`)**, **start at the climax `0.0s` and loop back to the climax**, use **zero mid-Like popups or 4s outro CTA cards**, run at **`-4` to `-6.3 LUFS`**, and use **creator's own voice** (or trending audio) with **large captions**.
    2. Our `render_aayush_4vlogs.py` used `Fontsize=54` (too small on mobile), `40s` runtime with `10.6s` spent on mid-Like + outro begging, `-14 LUFS`, and a `10.0s` static gate shot in `v2`.
- **Tools Installed & Saved:** `youtube_manager/viral_research_scanner.py`, `video-agent/styles/viral-village-25s/{STYLE.md,style.json}`, `vlog_4shorts/viral_25s_engine.py`, and `youtube_manager/reports/viral_swipe_report.md` (51 outliers).
- **User Feedback Added Immediately (2026-12-03):** *"video pasnd ai tho 1 like tho banta h aisa kuch last m hona chshiye tha apne hisab se dalo"* → replaced bloated 4.5s LCS outro & mid-video interruption with a brisk `~1.8s–2.2s` natural end-climax punchline (*"वीडियो पसंद आई हो तो एक लाइक तो बनता है!"* + 3D Like badge over final climax frame), saved in `STYLE.md`, `style.json`, `video-rules.md` Section 81, and applied in `28_nov_viral25s_preview.mp4`.
- **TTS Pronunciation & Tail-Clip Fix (2026-12-03 — *"like sahi se ni bola"*):** Gemini TTS + `-45dB` `silenceremove` clipped/garbled `"लाइक तो बनता है"`. Fix: spell `"like"` in English inside the Hinglish TTS prompt, use `-55dB` + `0.08s` tail pad, and verify `.wav` audio + Whisper transcript via `read_file` before final video render.
- **Voiceover-to-Clip Visual Sync Fix (2026-12-03 — *"clip voice over ke hisab se ni h"*):** Split 5s TTS scenes evenly without visually checking every raw clip, causing mismatched shots (`parked cars` during `"शॉपिंग"` / `"डेंटिंग-पेंटिंग"`, `solo face` during `"मित्रों से मिले"`, `helmet` instead of `petrol bottle`). Fix: always generate labeled clip grids (`nov28_clips/grid_*.jpg`) + exact phrase-level Whisper timestamps first, then bind every sub-clip's exact duration and `ss` directly to the matching action frame.


## [2026-12-04] Learning Record 079: Permanent Meta System User Config, FB Page Assignment & Account Scope Clarification
- **User Requests & Correction:** Replaced expiring Meta user token with permanent `SYSTEM_USER` token (`Artraw automation`), added `Artraw Vibe` (`736724626198135`) to Business Portfolio `3589029317859774`, and clarified: *"1 he page h fb ka dusra bhul jao"* (ignore legacy `Art_raw` `115118501685866`).
- **Fixes Applied & Verified:**
  1. Assigned `Artraw Vibe` (`736724626198135`) to System User `122102143695566765` via `POST /736724626198135/assigned_users` (`200 {'success': True}`), verified valid Page access token and scheduled Dec 5 Reel `UKUTnJtU1vs` -> FB Video `1666007228526398` (`thumb_ok: true`, `2026-12-05T12:30:00Z`) alongside already-scheduled Dec 4 Reel `2298978781035708` (`scheduled_fb_reels.json`).
  2. Verified IG `@umesh.artraw` (`17841444729149200`) insights, comments, DMs, and publishing limit (`0/100`), plus YouTube `UC3_PsxKGKXR2GGkD2Hjknxw` Data + 5 Reporting API jobs.
  3. Saved Section 82 in `video-rules.md`: ONLY 3 automatable accounts exist (YT `Artraw Vibe`, FB Page `Artraw Vibe`, IG `@umesh.artraw`); permanently ignore `Art_raw` (`115118501685866`), never double-schedule already-live FB/IG reels, and never reveal `.env` tokens.
  4. Executed full 3-platform viral polish (*"sab krdo ap apne hisab se"*): fixed `14` FB Page video descriptions/titles (removed broken prompt residue & keyword dumps), seeded `7` engagement comments on FB Reels, replied to `33` unreplied IG comments, created idempotent `youtube_manager/post_publish_boost.py`, and approved `-7.5 LUFS` + real creator voice target in `video-rules.md` Section 81 for `viral-village-25s` batches.


## [2026-12-12] Learning Record 080: Trilingual Low-Competition Niche Keywords Rule & Dec 12 Scheduled Upload (`-JaulTO6K60` / FB `1108252155564873`)
- **User Feedback:** *"description m sab hindi ... Hindi/Hinglish phrases ... English long-tail keywords ... kuch aise comman keyword dalne hindi bhi rahega englig m hinlish bhi smjho"*
- **Fix Applied & Verified:**
  1. Uploaded & scheduled `Khet_Se_Chulha_Vlog_Dec11_FINAL.mp4` (`25.67s`) for `2026-12-12T13:30:00Z` (`7:00 PM IST`) on YouTube (`-JaulTO6K60`, `title.py` `94/100`, `thumb_c_22.0s.jpg`, playlist `PLHZphYQUJVEI`) and Facebook Page `Artraw Vibe` (`1108252155564873`, `post_id: 122166314606996511`, `thumb_ok: true`).
  2. Immediately updated both YT (`-JaulTO6K60`, preserving `publishAt`, `14` tags) and FB (`1108252155564873`, `200 {'success': True}`) descriptions so **Hindi + Hinglish + English long-tail low-competition keywords** (`gaon ki zindagi vlog`, `village daily routine vlog`, `gaon ka khana vlog`, `desi village cooking`, `gaon ki subah routine`, `mitti ke chulhe par khana`, `rural India village life vlog`, `real village life India daily vlog`, `village food from scratch India`, `traditional village household work`, `countryside vlog India`) are naturally woven right from the first 2 lines and body (omitting `home tour` phrases since this video is farm-to-chulha).
  3. Updated `video-rules.md` Section 80 so every future upload weaves Hindi + Hinglish + English long-tail phrases naturally above the fold and in the story body.



---

## Learning Record 024: Morning Insta-Hack + Fish Hunting Raw Source & Saved Masters
- **Date:** 2026-12-05
- **Task:** Two vertical vlogs from raw footage: morning Instagram hack + fishing attempt.
- **Permanent Solution:**
  1. Verified raw source directory is `/storage/emulated/0/DCIM/MyAlbums/morning dost ka insta hack phir fish sui lene/`; the underscore-named sibling folder contained only empty `vlog1/` and `vlog2/`.
  2. Saved exactly one master per episode:
     - `.../vlog1/VLOG1_INSTA_HACK.mp4` (27.12s)
     - `.../vlog2/VLOG2_FISH_SUI.mp4` (28.35s)
  3. When `/storage/emulated/0/Music/BG_Music` is absent, use existing local library `/data/data/com.termux/files/home/creator_studio_assets/01_bg_music/` instead of stalling.
  4. Confirmed export: 1080x1920, 30fps CFR, H.264 high profile, CRF 15, ~26 Mbps, zero freeze frames, media-scanned to gallery.

---

## Learning Record 025: Phone Number / OTP Visible in Source Shot — Full-Res Privacy Gate
- **Date:** 2026-12-06
- **Incident:** In the Nov-21 Insta-hack vlog, two selected shots from `VID20261121092434.mp4` showed the friend's real phone number: `@5.6s` / `@12.2s` (WhatsApp "We've sent a code" message) and `@9.5s` (`+91 9721750721` filled in Instagram's mobile field). The 240px contact sheet made these unreadable, so the shots passed the first frame check.
- **Root cause:** Visual verification used small thumbnails; text-bearing screens were not re-checked at full resolution.
- **Fix / prevention:**
  1. Any shot with a phone, screen, document or ID must be extracted at `>= 540px` and read before render.
  2. Never place OTP/verification/number shots in a public vlog; swap timestamp or clip instead of blurring.
  3. Replaced with `092231@3.5s` (reflection only) + `092434@10.2s` (laughing face); final V1 verified number-free at `2.4s–6.0s`.
  4. Rule saved as `video-rules.md` Section 83.

---

## Learning Record 025: Monday-Style Voiceover/Whisper Caption Upgrade (Morning Insta/Fish)
- **Date:** 2026-12-06
- **Task:** Add missing voiceover to the morning Instagram-hack + fish-catching exports.
- **Permanent solution:**
  1. Voiceover logic lives in `/data/data/com.termux/files/home/.gemini/antigravity-cli/brain/14227fe3-c2c3-4ad4-92f1-f13ad62272c8/scratch/morning_fish_work/render_voiceover_final.py`; TTS in `gen_voiceover_tts.py`.
  2. Groq Whisper word timestamps are regenerated into `align.json` after any TTS text change, then captions must highlight each word gold only during speech.
  3. Save one master per vlog inside the user's `vlog1/` and `vlog2/` folders; don't clutter gallery with duplicate exports.
  4. `morning_dost_ka_insta_hack_phir_fish_sui_lene` raw phone-screen frames are privacy-sensitive. Verified safe timestamps: `VID20261121092231.mp4` at `0.4` / `1.4` / `5.0` and `VID20261121092434.mp4` at `6.5` / `10.2`. Never render the OTP/mobile-number timestamps.

### Learning Record 026: Privacy Check Must Cover Whole Micro-Clip Range, Not One Timestamp
- **Date:** 2026-12-06
- **Issue:** A "safe" frame at `VID20261121092434.mp4` 6.5s still leaked the phone number because the 0.7-1.3s rendered subclip continued into 7.2s where the number was clearly visible.
- **Permanent Solution:** For every phone/screen micro-cut, inspect frames at `ss`, `ss+0.2`, `ss+0.4`, `ss+0.6`, and `ss+dur`, not only the first frame. If the number appears anywhere in the exact rendered range, replace the source timestamp/clip.

---

## Learning Record 027: ASS Caption Upar-Neche Stacking & Overused Clip Recycling
- **Date:** 2026-12-08
- **Incident:** In `REEL_MOTIVATION_VIRAL_INSTA.mp4`, frame `t=6.2s` and `t=26.8s` showed two caption chunks stacked vertically (`upar neche`), and several video clips (`1115102153`, `1115143530`, `1116085600`, `1122085647`, `1124163115`) were recycled from earlier reels (plus a motion-blurred span around `29.5s`).
- **Root Cause:** Adding `+0.05s` to the end of each caption chunk caused a `10–50ms` overlap with the next chunk's clamped `Start`, triggering `libass` vertical collision stacking; also only sparse samples across storage were scanned before selecting clips.
- **Fix / Prevention:**
  1. In ASS caption generators, snap every `start`/`end` to `0.01s` first, then run a final forward pass clamping `events[i].end = min(events[i].end, events[i+1].start)` strictly (`end <= next.start`). Zero stacking ever.
  2. Use multi-threaded thumbnail sweeps across ALL albums (`29 nov`, `28 nov`, `new vlog ji`, `24 nov vlog`, `morning...`, `vlog collection`, `DCIM/Camera`) excluding previously overused filenames, picking only sharp, steady, best-looking solo creator & authentic hustle clips.
  3. Saved as `video-rules.md` Section 85.

---

## Learning Record 028: Permanent 20–22s Reel Format Rule (15–16s Pure VO + Zero BGM/SFX)
- **Date:** 2026-12-09
- **User Directive:** `"20se22 sen ki reel banani h hamesha jab bhi reel banane ki bolu tho jisme 15 se 16 sec voice over hoga 20,22 sec tak chip chl rhi hogi bus voice ho capition ke saht aur kuch ni ho reel m yaad rakhna"` + explicit `"kro"` confirmation for Reels scope.
- **Permanent Constraints:**
  1. All standalone Reels must target **`20–22s` total duration** (`20.0s–22.0s`).
  2. Active spoken voiceover spans **`15–16s`** (`15.0s–16.0s`) with zero-overlap word-highlighted Devanagari captions.
  3. Raw video clips keep rolling cleanly until **`20–22s`** (leaving the final `~5–6s` as clean silent visual payoff).
  4. **Zero BGM, Zero SFX, Zero sound effects** on standalone Reels (pure voiceover only). Vlog/Long-form edits retain BGM 4–6% + gap-only Meme SFX rules.
  5. Saved in `video-rules.md` Section 86, `AGENTS.md`, and `GEMINI.md`.

---

## Learning Record 028: Remotion 2D Cartoon Pipeline on Termux/Android (No Compositor Binary)
- **Date:** 2026-12-09
- **Project:** `~/cartoon-studio` — "I Made an AI Clone of Myself… and It Quit" (2:13, 1080x1920).
- **Issue:** `remotion render ... out.mp4` dies at frame 0 with `Unsupported OS: android, architecture: arm64` because Remotion's bundled compositor/ffmpeg has no Android build.
- **Permanent Fix:**
  1. Render a frame sequence instead: `node node_modules/@remotion/cli/remotion-cli.js render <Id> out/frames --sequence --image-format=jpeg --jpeg-quality=88 --concurrency=2`.
  2. Encode with the system ffmpeg (see command below).
- **Gotchas (all hit during this build):**
  1. `--sequence` **skips frames that already exist** (resume behaviour). Re-rendering a range over stale frames silently keeps the old art — delete the target frames first.
  2. Sequence filenames pad by range size: full render = `element-0000.jpeg`, `--frames=0-800` = `element-000.jpeg`, `--frames=0-95` = `element-00.jpeg`. Always rename to 4-digit before encoding.
  3. JPEG frames decode as full-range (`yuvj420p`). Without `scale=in_range=full:out_range=limited:out_color_matrix=bt709` the master stays `yuvj420p`, which breaks the platform spec.
  4. A mono mix upmixed with `-ac 2` loses ~3 dB per channel (ffmpeg's 0.707 upmix). Loudness stays the same, true peak drops ~3 dB — measure with `ebur128` after mux, don't trust the pre-mux number.
  5. `pkill -f "remotion-cli.js render"` kills the invoking shell too (pattern matches its own command line). Use a narrower pattern.
- **Winning encode:**
  `ffmpeg -framerate 30 -i out/frames/element-%04d.jpeg -i mix.wav -vf "scale=in_range=full:out_range=limited:out_color_matrix=bt709,format=yuv420p" -c:v libx264 -preset fast -crf 20 -profile:v high -level 4.2 -maxrate 8M -bufsize 12M -r 30 -fps_mode cfr -colorspace bt709 -color_primaries bt709 -color_trc bt709 -color_range tv -c:a aac -b:a 192k -ar 48000 -ac 2 -movflags +faststart -shortest out/cartoon.mp4`
- **Verified master:** 1080x1920, 30/1 CFR, yuv420p/tv/bt709, High@4.2, 133.886s, 42 MB, AAC-LC 48 kHz stereo, **-14.5 LUFS integrated / -4.4 dBTP**, SFX all in silent gaps (programmatic overlap check = 0).

---

## Learning Record 029: Captions Clipped by Scene `zIndex` (Karaoke Gold Word Highlight)
- **Date:** 2026-12-09
- **Incident:** Caption read "even went on my dates." instead of "He even went on my dates." in the date scene. The word "He" was not missing from the data — the plant (`zIndex: 3`) and Sam (`zIndex: 2`) in `Scenes2.tsx` painted **over** the captions because the caption wrapper had `z-index: auto`.
- **Root Cause:** Positioned scene elements with explicit `zIndex` beat later DOM siblings that have no z-index, regardless of DOM order.
- **Fix:** Caption scrim + captions are now wrapped in a single `position:absolute; inset:0; zIndex:55` layer in `src/Cartoon.tsx`. Motion-graphic overlays sit at `zIndex:12`, scene props at ≤5. Never put a `zIndex` on a scene element above 50.
- **Karaoke highlight:** `build_words.mjs` derives per-word start/end from the per-line RMS envelope in `src/timeline.json` (`T.env`), snapping each estimated boundary to the quietest frame within ±0.12 s (syllable-weighted allocation + minimum 0.1 s per word). Output `src/words.json`. Active word renders `#FFD84A` with a 1.18→1 spring pop and gold glow; spoken words 0.93 opacity; upcoming words full white.
- **Caption coverage:** all lines now caption except those that already show a speech bubble (`n15–n17`, `n24–n26`, `n28–n30`) to avoid duplicate text on screen.

---

## Learning Record 030: Caption Chunking + Overlay Collision Rules
- **Date:** 2026-12-09
- **Incident 1:** A 32-word narrator line rendered as a 4-line caption block that covered the character's whole body. Long lines must never be shown as one cue.
- **Fix 1:** `src/components/UI.tsx` `Captions` now builds chunks from `src/words.json`:
  - break after sentence punctuation (`.!?`) once chunk has >= 3 words
  - break after clause punctuation (`,;:`) once chunk has >= 6 words
  - hard break at 11 words (allowed up to 13 only to avoid a 1-2 word tail)
  - font 52 (<=5 words) / 47 (6-8) / 44 (9+); max ~2 lines at 940 px
  - each chunk springs in from +18 px with a fresh spring keyed on chunk start
- **Incident 2:** Life scene "REFRESHINGLY UNOPTIMIZED" chip ran under the FREE TIME motion card (card at left 552, chip scaled 1.28 from center ended past 560).
- **Fix 2:** chip is now `scale(0.82)` with `transformOrigin: 'left center'` at `left: 46`, ends before x=552. Never scale a wide chip from its center on the left of a right-side card.
- **SRT:** `build_srt.mjs` reuses the same chunk rules + 78-char cap and re-wraps to two balanced lines; 61 cues, max 4.74 s, avg 31 chars. Old SRT had 8.4 s / 150-char cues.
- **Encoding:** always add `-x264-params "colorprim=bt709:transfer=bt709:colormatrix=bt709"`; without it ffprobe reports `color_transfer/primaries=unknown` even with `-color_trc bt709`.

---

## Learning Record 031: Chromium Tile / Stale-Raster Frames (duplicated 540x480 strips)
- **Date:** 2026-12-09
- **Incident:** Full 4,017-frame render had ~100 frames where the same 540x480 region repeated across the image (clock drawn 8 times), and other frames showed stale content from 10-20 s earlier. Visible for 1-5 frames, looks like a broken video.
- **Root cause:** Chrome compositor stitching GPU raster tiles captured at different animation times. Remotion ships exactly this workaround for Lambda ("duplicated horizontal strips"): `--disable-gpu-rasterization`.
- **Fix:** `remotion.config.ts` now sets
  `Config.setChromiumFlags({'disable-gpu-rasterization': true, 'run-all-compositor-stages-before-draw': true, 'disable-new-content-rendering-timeout': true, 'disable-checker-imaging': true})`
  plus `setChromiumOpenGlRenderer('swiftshader')` and `setBrowserExecutable(chromium-browser)`.
- **Detection:** downscale each JPEG to 90x160 greyscale, compare frame i to i-1, i+1 and i-2. Flag when `min(dprev,dnext) > 2.5` and `min > 1.1 * d(i, i-2)`. Catches tile mosaics and stale composites; scene crossfades also trip it (they are legit).
- **Repair loop:** render only flagged ranges into a temp dir with `--frames=156-160,258-262,...` (comma-separated ranges ARE supported), then `cp` the 4-digit `element-XXXX.jpeg` back. With `--sequence`, padding = digits of the highest selected frame, so names stay 4-digit for this 4017-frame comp.
- **Verification rule:** re-render a suspect frame alone; if the md5 matches, the look is intentional (e.g. shot crossfade), not a capture glitch.

---

## [2026-12-11] Learning Record 087: Edge TTS WordBoundary Omits Punctuation — Restore Before Karaoke Chunking
- **Incident:** English voiceover for Quicksand Explainer rendered first-pass captions without `?`, `.`, commas, colons, ellipses, or semicolons; sentence-end chunking also merged cues across sentence boundaries (e.g. `check The myth`, `sink forever Reality`, `Movies say yes` without punctuation).
- **Root Cause:** `edge_tts.Communicate(..., boundary="WordBoundary")` emits spoken word tokens only; punctuation in source script is not included in `WordBoundary.text`. Word-level timing is accurate, but punctuation must be restored separately before rendering captions.
- **Permanent Prevention:** Recover punctuation from the exact source script by aligning ordered source tokens (`\w+(?:['’-]\w+)*[.!?,;:…]*`) to `WordBoundary` events; verify source-token count == voiceover-token count; only then run sentence/clause-aware 2–3-word chunking, no-overlap clamping, SRT export, rendered-frame checks, and wording verification. Keep punctuation restoration in `work/generate_voiceover.py`.

---

## [2026-12-11] Learning Record 086: Quicksand 16:9 Explainer — English Fast Natural Voiceover + Synced Caption Requirements
- **Incident / User Request:** Revise the Quicksand Myth vs. Reality prompt package (~60s, 5 scenes, 16:9 stylized 3D cartoon, RED `#F04444`, GREEN `#22C55E`) so voiceover is in **English**, **fast-paced**, **not boring**, **natural human**, and paired with **synced captions**. Server restarted; check for existing output before reworking.
- **Conflict Check:** Existing saved rules prefer natural Hindi/Hinglish/Desi voiceover for vlogs and Reels (e.g. Sections 5, 11, 30, 32, 37, 79; Learning Records 010, 043+), but those are scoped to vlog/Reel formats. Existing caption rules require word-level sync, short chunks, no overlap, safe zones, clearing pauses, and no SFX over speech. No conflicting permanent rule is silently replaced; permanent language replacement requires explicit user confirmation. Current instruction is applied to this standalone English 16:9 explainer.
- **Root Cause:** Original scene package requested synced Hindi/Hinglish voiceover; revised request requires English and stronger retention/caption direction. Pacing must not be achieved by artificial speed-up or robotic rush; fast means snappy script, short sentences, hooks, contrast, no filler, with natural human acting.
- **Permanent Prevention:** Added `video-rules.md` Section 87. For matching tasks, verify English voiceover, ~155–175 WPM, natural 1.0x delivery, conversational energy, no dead air, exact scene timings, word-level caption alignment from final TTS, 2–3-word single-line chunks, zero overlap, clearing pauses, sentence case, transparent no-box captions, bottom-center placement, bottom 12% / top 8% / side 5% safe margins, contextual RED/GREEN accents, no SFX over speech, optional ducked ambience/music only when requested, and scientific accuracy. Preserve all saved rules for other formats.
- **Applied Output Requirements:** Scene 1 hook; Scene 2 myth vs reality; Scene 3 chest-level + real hazards reality check; Scene 4 gravity `RED downward` vs buoyancy `GREEN upward`, `RED high-grip zone` from thrashing, calm slow escape; Scene 5 GREEN safe-float arc + next-video hook; voiceover + caption + SFX per scene; image/animation prompts keep captions in post, reserve safe margins, preserve strict color coding.

---

## [2026-12-11] Learning Record 088: Full-Motion Flicker Repair — Continuous Animation, Lossless Frames & Verification
- **Incident / User Correction:** “fix all moment motion flikar visual animatiom a to z fix plc” on the rendered Quicksand explainer. Requirement: repair flicker at every moment, verify smooth visual animation, replace Gallery output, don't just re-encode.
- **Root Causes Found in Source:** Sawtooth `%` ripple loops resetting opacity/size; hard `panic ? ... : ...` limb/expression/eyebrow/mouth jumps; `panic={thrash > ...}` threshold switching; discontinuous mouth/brow variants; artificial per-frame speed scaling; abrupt caption/outro insertion; per-frame JPEG compression shimmer; renderer concurrency instability + browser-crash/timeout on a full run.
- **Permanent Fixes Applied:**
  1. `Ripples`: replace resetting `(frame + i*20) % 60` sawtooth with smooth continuous sinusoidal pulse; fixed width/height/opacity/scale drift.
  2. `Hero`: replace booleans with numeric `intensity`, `calmLevel`, `panicAmount`, `calmAmount`; smooth `speed`, `amplitude`, arm/leg swing, bob, arm extent, eyebrow/mouth `opacity`, `mouthOpen`; remove frame-speed modulation; pass stable `frame`.
  3. `Captions`: `spring` chunk entry + active-word scale, clamped Remotion `interpolate`; preserve exact word timestamps, 2–3-word chunks, no overlap, no dropped punctuation; verify SRT + rendered caption scan.
  4. `Scene5`: replace conditional end-card pop with always-mounted card + `endCardOpacity` + `spring` `endCardScale`.
  5. `Scene4`: use smooth `thrash` envelope, numeric panic/calm blending, stable frame; keep smooth sand-particle sinusoids; no discontinuous `calm>0.65` or `thrash>0.45`.
  6. Render **1,800 lossless PNG frames** instead of JPEG; encode CFR 30fps H.264 BT.709 with stable keyframes; preserve audio; use concurrency=1; render tail `1286-1799` + merge after browser crash instead of discarding completed frames.
- **Verification:** `tsc --noEmit`; all 1,800 frames present; `scan_frames_simple` no blank + only 2 reproducible heuristic transition flags; byte-identical isolated re-render of flagged frames; `motion_metrics`; `blackdetect`; `verify_video`; SRT re-export; exact caption checks; audio + format checks; Gallery byte-for-byte `cmp`; `termux-media-scan` + Android media broadcast.
- **Measured Improvement (old → smooth):** mean frame delta **4.512 → 1.088**; p95 **46.006 → 3.486**; p99 **50.915 → 4.985**; max non-cut jump **52.369 → 6.452**; source heuristic spike count **84 → 6**; blank **0**; black events **0**.
- **Tooling Note:** FFmpeg `freezedetect=n=0.002:d=0.15` is too sensitive for subtle smooth motion and reports micro-freezes; don't equate those flags with truly frozen frames. Use uniqueness/nonblank scans + `motion_metrics` + actual verification; `freezedetect=n=0.01` only measures frames whose change is under its noise threshold. Scene cuts are excluded from spike analysis; reproducible scan flags can be intentional transitions. No claim of “zero flags” unless actual scan returns zero.
- **Outputs Replaced In Place:** `quicksand_explainer/out/quicksand_explainer.mp4`; `/sdcard/Movies/Quicksand_Myth_vs_Reality.mp4`; `/sdcard/Movies/Quicksand_Myth_vs_Reality.srt`; avoid duplicate outputs.

---

## [2026-12-11] Learning Record 089: True 3D Rebuild Blocked by Android Chromium WebGL `BindToCurrentSequence`; Do Not Overclaim
- **Incident / User Correction:** User rejected current output as simple-poster-like, wants no missed/corrected moments, proper character, realistic physics details, good cartoon animation type. A true 3D rebuild was attempted with `@remotion/three`, React Three Fiber, `ThreeCanvas`, articulated `CartoonAdventurer`, lighting/shadows, quicksand + sand particles, crocodile, hazards, `CrossSectionScene`, force arrows, red shear/grip zones, green buoyancy/float arcs, safe-float escape, scene-specific `CameraRig`, `QuicksandExplainer3D`, preserved captions + voiceover + scene timing.
- **Root Cause:** Current deliverable is verified **procedural 2D/SVG-style smooth cartoon**, not true Three.js rendering. It lacks actual 3D modeling/rendering, skeletal rigging, fluid/shear physics, realistic lighting/materials, SFX, and AI assets. Environment has no Blender/POVRay/external renderer; AI image generation credits unavailable. Android Termux Chromium cannot create WebGL context. Browser logs show `BindToCurrentSequence failed`, `Web page caused context loss and was blocked`, `VENDOR=0xffff`, `DEVICE=0xffff`, `Sandboxed=no`, failed `webgl2`, `THREE.WebGLRenderer: Error creating WebGL context`. `getContext('webgl2')` succeeds only in a trivial standalone page without Remotion flags; not reliably with rendering flags.
- **Attempted Diagnostics / Failed Fixes:** `swangle`, `angle`, `chrome-for-testing`, `headless=old/new`, low-power/no-shadows, `powerPreference`, standalone WebGL1/WebGL2, `enable-unsafe-swiftshader`, `use-gl=angle`, `use-angle=swiftshader`, `disable-gpu-rasterization`, `run-all-compositor-stages-before-draw`, `disable-checker-imaging`, `no-zygote`, `disable-dev-shm-usage`, `in-process` checks, flag bisecting, removing `--remotion-shared-memory-capture`, `tsc --noEmit`, reproducible still rendering. No changes from failed `QuicksandExplainer3D` are copied to Gallery; verified smooth `QuicksandExplainer` output remains in place.
- **Corrected Recommendation:** Use **Pixar-style stylized 3D + physics-accurate cutaway**, not simple vector poster. Best path: **Blender + Cycles** (or another GPU 3D renderer) with proper rigged cartoon character, materials, lighting, keyframed scenes, particle/fluid + shear simulation; or **Three.js + Remotion + React Three Fiber** on a **real GPU / working Chromium WebGL environment**, with `@remotion/three`, `@react-three/drei`, physics (`@react-three/rapier` / `cannon-es`, or custom quicksand shader + particle shear), actual 3D assets; add SFX + accurate narration. Do not claim `freezedetect`, smoothness scans, or type checks prove true 3D physics. Existing `video-rules.md` Section88 smooth rendering applies but doesn't guarantee physical accuracy.
- **Scientific Corrected Moments:** scene1 waist-deep quicksand + partial immersion + warning + predator not bottomless; scene2 panic/thrash myth + shear makes it worse + no secret underground exit; scene3 chest-level partial sink + sun/exposure + hunger + dehydration + isolation + injury + predators + panic; scene4 gravity `RED` down vs buoyancy `GREEN` up, buoyancy counters only part of weight, sand + saturated water + pressure, stops partway, thrashing adds shear and can pack sand around legs creating localized `RED high-grip`, calm restores flow, `Stop. Float. Move slow.`; scene5 lean back slowly + spread weight + float + small calm strokes + mouth clear + `GREEN safe-float` + slowly work limbs + seek help + next whirlpool hook.

---

## [2026-12-12] Learning Record 090: Village Vlog Shorts — 3s Peak Hook, Zero Filler & Single-Story Focus
- **Date:** 2026-12-12
- **User Instruction:** "मेरे विलेज व्लॉग शॉर्ट्स को ऐसे एडिट करो कि पहले 3 सेकंड में सबसे दिलचस्प हिस्सा (जैसे मछली पकड़ना) दिखे। फालतू बातचीत, ट्रैवल, या बिना मतलब की भूमिका हटा दो, और पूरा फोकस सिर्फ एक ही कहानी पर रखो ताकि दर्शक वीडियो न छोड़ें ye mere vlog ke liye naya niyam h yaad rakhna"
- **New Permanent Rule Saved (`video-rules.md` Section 89):**
  1. **0–3s Peak Action Hook:** Start immediately with the single most interesting/exciting visual action in the first 3 seconds (e.g., catching fish).
  2. **Zero Filler:** Cut all unnecessary talking, travel/commute clips, and pointless intro/build-up.
  3. **Single-Story Focus:** Keep the entire Short strictly focused on ONE story to prevent viewer drop-off.
- **Conflict Check (Preserved Older Rules Pending User Confirmation):**
  - Potentially overlaps/conflicts with older saved rules:
    - `Section 3`: Opening `2.5s–3.5s` creator face hook right at the start.
    - `Section 9 / 14`: `5s–7.5s` multi-scene teaser openers.
    - `Learning Record 004`: Keeping all side moments & transitions (`"koi part miss na kro"`).
  - Older rules were **not** silently deleted; asked user to confirm if Section 89 should permanently replace them for all future Village Vlog Shorts.
