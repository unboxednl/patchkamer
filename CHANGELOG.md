# Changelog

*Nederlandse versie: [CHANGELOG_NL.md](CHANGELOG_NL.md)*

All notable changes to Patchkamer (the host and the desktop app) per version. The version number is in `patchkamer/version.json` and shown under **Settings > Version**. Older history is in the git log.

## 0.52.7 (2026-12-30)

### Fixed
- **Convolution Reverb 1.1.0: Length no longer stutters while playing.** Like Early/tail, changing Length rebuilt the impulse response (a 70 to 90 ms main-thread stall, and the reverb tail dropped out). The tail is now split into seven segments with a live gain each; Length drives those gains, also via modulation. **Note:** the cut is soft per segment (boundaries at 0.25, 0.5, 1, 2, 4 and 8 s), not sharp to the second, and CPU is about 1.1 to 1.3 times higher. At full length the output is identical to the previous version. Start and Stretch still rebuild.

## 0.52.6 (2026-12-30)

### Fixed
- **Convolution Reverb 1.0.2: Early/tail no longer stutters while playing.** Changing the balance rebuilt the whole impulse response (a 70 to 90 ms main-thread stall per adjustment, and the reverb tail of what was already sounding dropped out). The impulse response is now split into a head and a tail with a live gain each, also when driven by modulation. At a fixed balance the output is identical to the previous version. Start, Length and Stretch still rebuild. New test: `docs/tools/test-convolution-reverb-live.py`.

## 0.52.5 (2026-12-29)

### Fixed
- **Cinematic Synth 1.17.2: clicks and high CPU under a fast step sequencer with a long release.** With e.g. Night Texture (release 4 s) under Rolling Techno (sixteenths) the synth hit the 32-voice limit and every new note stole the oldest voice. That voice jumped from nearly silent to its sustain level before fading out: an audible click, about 7 per second. The steal now starts from the real gain (measured: largest sample jump 0.20 to 0.001). A releasing voice also stops as soon as it is below -80 dB, instead of after 1.6 x the release time, so far fewer voices sound at once and CPU drops. Sound and settings are unchanged (rms equal). New test: `docs/tools/test-cinematic-voice-steal.py`.

## 0.52.4 (2026-12-07)

### Added
- **English style guides, group C — the theory layer is now fully bilingual.** The last 8 of the 25 style guides in `songs/styles/` now have an English sibling: `hip-hop_EN.md`, `industrial_EN.md`, `jazz-blues_EN.md`, `lo-fi_EN.md`, `neo-classical_EN.md`, `pop_EN.md`, `reggae-dub_EN.md`, `trap_EN.md`. `songs/styles/README.md` also gets an English sibling, `README_EN.md`, with the same style table pointing at the English guides. All 25 style guides and the overview now exist in both languages; Dutch stays the source text and leads on difference, each pair links to the other. `songs/AGENTS.md` and `songs/MUSIC-THEORY.md`/`MUSIC-THEORY_EN.md` now link to both languages of `styles/README` wherever they referenced it.

## 0.52.3 (2026-12-07)

### Added
- **English style guides, group B.** Eight more of the 25 style guides in `songs/styles/` now have an English sibling: `afrobeat-latin_EN.md`, `ambient_EN.md`, `ballad_EN.md`, `chiptune_EN.md`, `cinematic_EN.md`, `dark-ambient_EN.md`, `funk-disco_EN.md`, `garage-2step_EN.md`. Same convention as group A: Dutch stays the source text, each pair links to the other. 17 of 25 style guides now have an English version; the remaining 8 and `songs/styles/README.md` follow in a later batch.

## 0.52.2 (2026-12-07)

### Added
- **English style guides, group A.** Nine of the 25 style guides in `songs/styles/` now have an English sibling: `techno_EN.md`, `house_EN.md`, `deep-house_EN.md`, `trance_EN.md`, `drum-and-bass_EN.md`, `dubstep_EN.md`, `breakbeat_EN.md`, `electro_EN.md`, `synthwave_EN.md`. Dutch stays the source text; each pair links to the other. The remaining 16 style guides and `songs/styles/README.md` follow in later batches.

## 0.52.1 (2026-12-07)

### Added
- **English music theory.** `songs/MUSIC-THEORY_EN.md` is the English version of the theory layer for agents that compose songs (note numbers, scales, chords, progressions, rhythm, dynamics, structure, arranging, mixing, converting to Patchkamer values, checklist). Dutch stays the source text. `songs/AGENTS.md` and the AGENTS.md of the eight sequencers now link to both languages. The 25 style guides in `songs/styles/` follow later.

## 0.52.0 (2026-11-29)

### Added
- **Three more starter songs: Hollow Vigil (dark ambient), Autumn Etude (neo-classical) and Neon Skyline (synthwave).** New `songs/dark-ambient/`, `songs/neo-classical/` and `songs/synthwave/` folders, continuing the starter-song set from 0.51.0. Checked on paper and by measurement (`check-song.py`, full song length, no clipping, no NaN), not listened to. `songs/README.md`/`README_NL.md` extended with the three new entries.

## 0.51.0 (2026-11-28)

### Added
- **Three starter songs: Quiet Horizon (ambient), Low Light (deep house) and Quiet Harbor (ballad).** New `songs/ambient/`, `songs/deep-house/` and `songs/ballad/` folders, each with a short song meant to be opened, played and then replaced piece by piece — a quick route from an empty workspace to something that plays. Checked on paper and by measurement (`check-song.py`, no clipping, no NaN), not listened to. A pointer to the starter songs was added to the Songs section of both user manuals and to `songs/README.md`/`README_NL.md`.

## 0.50.2 (2026-11-28)

### Fixed
- **Documentation: missed cross-references and a stale version number.** Seven existing devices/presets were missing from the "Matching devices, tunes and presets" section of their style guide (Formant Singer in dark-ambient.md, Brass Section/Brass Studio in cinematic.md and afrobeat-latin.md, Woodwinds in reggae-dub.md, the preset "UK Garage 2-Step" in garage-2step.md, among others); added, no new devices. `songs/AGENTS.md` still named contract version 1.13 instead of 1.36, corrected. Two short sub-paragraphs added: break-chopping with Loop Slicer in drum-and-bass.md (Jungle) and the long build-up in trance.md (Progressive Trance). No device, host or contract change.

## 0.50.1 (2026-11-28)

### Fixed
- **Acid Stepper 1.14.1: DC offset during sustain.** The drive stage saturates an asymmetrically shaped wave coming out of the resonant filter, which built up to about −19.2 dB DC relative to the RMS during a held note (protocol limit: −20 dB). A 20 Hz highpass (biquad, Q 0.7) after the output limiter blocks the DC without touching the audible range; now about −57.8 dB. Measured with `docs/tools/measure-synth-browser.mjs` (browser-based, offline render). Ports, state and presets unchanged. Not listened to.

## 0.50.0 (2026-11-25)

### Added
- **Master volume in the top bar.** With a Speakers on the canvas, a *Volume* slider appears next to Swing. It shows and sets the volume of the Speakers (with more than one Speakers: the highest, and dragging moves them all in the same ratio). The knob on the Speakers card and the slider follow each other. Without Speakers the slider is hidden.

### Fixed
- **Keyboard 1.2.0: several Keyboards on one canvas no longer play together.** The computer keys (and Z/X for the octave) used to reach every Keyboard, so a second Keyboard played its own devices along. Now only one Keyboard has the computer keys: the one you clicked last (without a click: the first). A Keyboard that loses the keys releases its notes, and its panel says whether it has them. Sound, state, presets and ports are unchanged. Not tried with real hands: tested with a script that presses the keys on two and four Keyboards.

## 0.49.4 (2026-11-23)

### Fixed
- **Measuring page: the delay test no longer says ASIO.** With ASIO on, the row *Audio route* of the delay test said "ASIO (through the app)", while the test measures a browser audio context of its own. It now says browser, with a note that the delay of ASIO is in the ASIO card.

## 0.49.3 (2026-11-16)

### Added
- **App: the measuring page can measure the ASIO route.** `meten.html` has a new card, *ASIO route of the app* (only in the app, only with ASIO on). While the host plays a song, it reads the ring buffer for ten seconds and reports the driver, the buffer, the delay the driver reports, the average and highest ring fill, the estimated delay and the glitches (underruns). The report gets `asio: true` and an `asioRoute` block. The headroom and main thread tests on that page still run through the browser's own audio path, not ASIO; the page says so.

## 0.49.2 (2026-11-16)

### Fixed
- **App: the audio measuring page was missing from the exe** (404 in the app). `meten.html` is now bundled, and `npm run test:package` checks that every host file the app serves by name is in the exe.

## 0.49.1 (2026-11-15)

### Fixed
- **App: the audio measuring page opens in the app.** The link under Settings > Audio opened `meten.html` in the default browser, which says nothing about the audio path of the app. It now opens in its own app window, so the measurement is about the app.

## 0.49.0 (2026-11-14)

### Added
- **Clip Arranger 1.39.0: play and stop a song.** The song bar has **▶ Play song** and **■ Stop**. If the page clock is stopped, the Clip Arranger's own clock runs (as with Play this clip); **Play from section** now starts that way too.
- **Clicking a section while playing** jumps there: in **Song** at the next bar, after which the song continues with the following sections; in **Clips / scenes** the scene of that section loops. A pending jump has a dashed outline.

### Tested (headless Chromium, Stadium Daybreak; not listened to)
- Playing a song with the clock stopped, clicking section 4 (jumps, then the song carries on), Stop, Play from section 3, and in Clips / scenes section 5 (scene 5 loops): no page errors, in Dutch and English. Also with the page clock running (host transport): clicking a section jumps and the song carries on.

## 0.48.1 (2026-11-14)

### Fixed
- **Documentation screenshots refreshed** (NL and EN) for the new Fast record button next to Start. `docs/tools/make-screenshots.py` works again: Copy and Paste options are now opened from the device menu, as the host does since the move out of the card bar.

## 0.48.0 (2026-11-14)

### Changed

- **Sax Studio 1.3.0: long held notes no longer tick.** The recordings loop over 80 to 110 ms, and on a long note that repetition was audible as ticking. On load the device now bakes, per recording, a long loop of more than two seconds of ordinary sound, with a 120 ms crossfade at a start point that matches the end in phase and level. If that fails, the short loop is kept. Measured (12 s held): the peak of the second derivative against the median fell from 53 to 11 (alto), 174 to 18 (tenor) and 94 to 26 (baritone). Not listened to. The sustain itself (the envelope) was not processed separately: the long loop carries the recording's natural variation.
- **Sax Studio 1.3.1: no octave jump above or below the range.** A note outside the range of the recordings was folded by an octave just 2 semitones beyond it, so on the tenor G5 in a scale jumped an octave down. Such a note is now retuned from the nearest recording (up to 7 semitones above, 4 below the range); only beyond that does the octave fold apply. Far outside the range, retuned notes sound less natural.

## 0.47.0 (2026-11-14)

### Added
- **Fast record:** a button next to **Start** that records the whole song into your Multitrack without sound and faster than real time, in the background. Patchkamer plays the song in a hidden copy of itself on an offline audio context, with a virtual clock for the timers of the host and the devices. You hear nothing, and the page stays usable. You choose the length of the recording and optionally when the song itself stops (the rest is for reverb and ringing notes). The take lands in the Multitrack like a live take: one stereo WAV per channel, sample-aligned, exactly the length you asked for, so a clean take for mastering without dropouts or clicks from a busy audio thread. Cancel any time with the same button. Nothing from the hidden copy is saved: your workspaces and settings stay as they are.
- **Multitrack 1.12.0:** records an exact number of frames and has three methods for Fast record (`offlineRecord`, `offlineTake`, `offlineAdd`, see its `AGENTS.md`). Armed tracks without a source are skipped in Fast record. Live recording is unchanged. New worklet name `nl-patchkamer-multitrack-1-12-0`.

### Tested (headless Chromium, song Skyline Ignition, 22 devices; not listened to)
- The whole song (4:34, 8 tracks, 16 bit): done in 4:22, so only about 1.05 times real time; the first 20 s ran at 1.2 to 1.4 times, the drop is heavier. All tracks have exactly the requested length, no page errors, no jump above 0.15 in any track. The speed is limited by the audio work of the devices, so Fast record is mainly for recording without sound and without dropouts, not for being much faster.
- Drums: the same as a live take (correlation 0.99996, same level). Two Fast records of the same song are the same to within about −70 dB or better (not bit for bit: messages to worklets arrive at slightly different moments).
- Devices with a free-running modulation (the chorus of Chord Poly) start it at the same point every time, so those tracks differ from a live take, which depends on how long the page had been open.
- Not tested: devices that load files (Acoustic Drums kits, sample devices, convolution reverb), inputs from outside (microphone, MIDI, Audio Capture are not played), a background tab and the desktop app, other devices than the Multitrack as recorder (the Recorder does not offer Fast record yet).

## 0.46.0 (2026-11-14)

### Added
- **Audio measurement page** (`meten.html`, linked under Settings > Audio, also in the app at `/meten.html`): shows the delay the browser reports for the chosen latency setting and sample rate, loads the audio thread in steps of 10 percent of the buffer time and reports where the audio clock falls behind, and checks whether a busy main thread disturbs the audio. Nothing is played; the report can be copied or saved as JSON. Run in headless Chromium on Linux only, where the numbers say nothing about a real sound card; not yet run on Windows.

## 0.45.1 (2026-11-14)

### Changed
- **Lighter audio thread** (measured in headless Chromium with the song Skyline Ignition, 22 devices: about 83% of one core before, about 61% after, in the first 10 seconds; not measured on a real output and not listened to):
  - **Pulse Drums 1.20.3:** the rumble convolver only runs when a kick is connected, and tones and noise layers stop after their own envelope. All 8 lanes busy: 0.51 to 0.35 of a core.
  - **Supersaw Swarm 1.14.1** and **Chord Poly 1.14.1:** without voices and after the tail the chain is disconnected (sleep) and wakes without a click on the first note; a target that is already reached is not set again. Chord Poly with an LFO on the cutoff: about 29% lighter. The detune of Chord Poly changes by at most 1.5 ns of oscillator phase (up to -68 dBFS in normal use, -47 dBFS in extreme settings).
  - **Reverb 1.0.3** and **Delay 1.1.1:** with a silent input and a finished tail they skip their calculation; Reverb Spring is about 2x faster. Output equal to the old version (at most -144 dBFS difference). One change in sound: Reverb clears the state of an input filter that is switched off, so it no longer plays back as a tick when the filter is switched on.
- In busy parts of a song (the drop) the gain is small; the sleep helps mostly in quiet parts, intros and unused branches.

## 0.45.0 (2026-11-14)

### Added
- **Kits and recordings load by themselves when a song opens** (contract v1.36): a device may have a method `restoreFiles()` that the host calls, one device at a time, after a song or workspace has been opened and the state is applied. Acoustic Drums (1.1.0) and Sax Studio (1.2.0) use it to fetch the kit or the recordings that their saved state points to, exactly as their Load button would (same source, progress and error messages). New state field `kit` (false until a kit has been loaded; songs saved before this keep their button until saved again). The three funk songs have `kit` set. New setting **Load files from the internet automatically when a song opens** (on by default); off means you click Load yourself. `create`, `mount` and `setState` still never fetch anything. Validator, contract (NL and EN) and tests have the new method.

### Fixed
- **"(library not loaded)" next to a preset or tune after opening a song.** A song stores the id of the library on the computer where it was made, which does not exist elsewhere. The host now picks the preset or tune with the same name from a loaded library of that device (also when the library finishes loading later), so presets of Master Chain and other devices show as chosen. The values themselves were always in the device state.

## 0.44.0 (2026-11-14)

### Changed

- **Startup screen: 100% now means really done.** The progress bar only counted loaded items; restoring the workspace (building the cards) and connecting the cables were not counted, so the bar showed 100% while you still had to wait. The bar now reserves a share for the workspace, stays below 100% until the end, and only reaches 100% (and the screen closes) once the cables are connected. If there is no workspace to restore, nothing is reserved. Display only: what is loaded and the order are unchanged. Tested in headless Chromium (the bar holds at 92% while the workspace is built, 100% only afterwards); not tested on a real, slow machine.

## 0.43.0 (2026-11-14)

### Changed
- **Sections never overlap.** Dropping a section (dragging it by its title or by an empty spot, dragging a group, restoring a minimised section, creating a new one) over another section, or within 48 points of it, now pushes that other section aside with its devices, the same logic as for devices. Before, only growing a section pushed others away.
- **Opening a song tidies the sections.** Every section grows where needed so that its devices lie completely inside it, and sections that touch or overlap move apart, from top to bottom and left to right (with their devices). It runs once the cards have their size, so also for devices whose screen is built late.

## 0.42.0 (2026-11-13)

### Added
- **Sax Studio 1.1.0**: new control **Rasp** (default 0.4) for a slightly rough, raspy saxophone sound. Band-limited noise modulates the amplitude of the whole sound, so a light roughness sounds around the harmonics, only while the note sounds. Measured with the alto (note 62): noise between the harmonics -24 dB at 0, -20 at 0.3, -15 at 0.6, -11 at 1; the bands above 3 kHz do not change. The original recordings are very clean (-26 to -33 dB). With 0 the sound is as in 1.0.0; the 36 tunes now have the default 0.4. Not listened to.

## 0.41.0 (2026-11-13)

### Added
- **Funk songs** in `songs/funk/`: **Back Alley Drawbars** (106 BPM, F blues: backbeat drums, bass, muted guitar chanks, call-and-response drawbar organ and horn shouts) and **Sunday Grease** (104 BPM: drums, bass, funk guitar, two organ solos, horn stabs and a phaser) next to **Sunday Pocket**, which is back in the repository. All three are played by a Clip Arranger and use Acoustic Drums (the kit loads only after a click). Checked by measurement, not listened to.

## 0.40.0 (2026-11-13)

### Added
- **Realtime meter:** under ☰ → Other, next to Latency, there is now a **Realtime** line, and a red lamp appears next to Start when the audio thread cannot keep up. Every second the host compares the audio clock with the wall clock over the last three seconds: 100% is good, below that this much sound is missing every second and it glitches. The first two seconds after Start do not count. The meter only reads; sound, devices and songs are unchanged. It only reports when the thread is (nearly) full, not how much room is left (`AudioRenderCapacity` does not exist in the browsers). Manual (NL and EN) and AGENTS.md updated.

## 0.39.0 (2026-11-13)

### Added
- **Clip Arranger 1.38.0**: button **New project** next to the project name. It starts an empty project: one empty scene, one empty section in one song, empty clips and no title; the four standard tracks stay. Undo brings the old project back. State and presets are unchanged.

## 0.38.0 (2026-11-13)

### Added
- **Sax Studio** (synths, 1.0.0): lifelike soprano, alto, tenor and baritone saxophones from real recordings (MTG Solo Saxophones, CC BY 4.0) that are fetched from the internet only after a click on **Load** and are never copied into the repository. Velocity picks subtone, normal or bite, note length picks staccato, overlapping notes play mono-legato; growl, falloff, scoop, vibrato, breath and key noise, and a section mode for funk and soul stabs. With the tune pack **Sax Studio Styles** (36 tunes) and the skin Compact. Measured, not listened to.
- **Brass Studio** (synths, 1.0.0): brass as a physical model (lip reed, bore and bell): trumpet, flugelhorn, trombone, bass trombone, French horn and tuba, a section of one to four players, mutes with wah, scoop, rip, fall, doit, shake and drop, and legato. With the tune pack **Brass Studio Styles** (45 tunes) and the skin Compact. Measured, not listened to.
- **Funk Bass** (synths, 1.0.0): a bass guitar as a physical model for soul, funk and jazz, with dead notes, fingers, pull, slap and pop from velocity and note length, hammer-on and slide, fretless, flatwound or roundwound strings, pickups and 4 or 5 strings. With the tune pack **Funk Bass Styles** (26 tunes), nine **Step Sequencer** patterns (`step-sequencer-funk-bass`) and the skin Compact. Measured, not listened to.

## 0.37.3 (2026-11-13)

### Fixed
- **Iron Acid** (Acid Baselines Classics 1.1.1, tune 1.0.1): filter FM lowered from 0.2 to 0.05. At 0.2 the filter ran away in the offline render (152240 non-finite samples); resonance was not the cause. The guard of the device only runs live, so there it caused a short dropout. Now 0 non-finite samples. Not listened to: the bite may differ slightly.
- **Tune Finder 1.22.2**: index rebuilt, Iron Acid now has a real fingerprint.

## 0.37.2 (2026-11-12)

### Changed
- **Tune Finder 1.22.1**: the index was rebuilt and now holds 2961 tunes of 38 instruments (including Neuro Bass, Drawbar Organ, Brass Section, Squelch Box and the extended packs). The analysis is unchanged; the manual and AGENTS.md have the new counts.
- **Counts and tables corrected:** `tunes/README` and the tunes manual (NL and EN) now state 47 packs with 3365 tunes (36 for synths, 4 for samplers, 7 for drums), with the missing rows Neuro Bass, Squelch Box and Acoustic Drums and the counts and folders of the extended packs; `presets/README` states 57 packs with 2345 presets, with the row for Remix.

### Note
- The tune **Iron Acid** (Acid Baselines Classics) produces 152240 non-finite samples in the offline render when the index is built; the tune predates the extension and was not changed.

## 0.37.1 (2026-11-12)

### Improved
- **Reverb (1.0.2) computes about 1.5 to 2.5 times less.** The eight sines for the modulation of the delay lines are no longer calculated per sample but with a rotation that is restored exactly every block. Measured in Node with the settings from Iron Cathedral and Skyline Ascent: chamber over 2.4 times faster than 1.0.0, hall and plate about 1.5 to 1.6 times. The output deviates by at most one Float32 step (1.5e-8, or -156 dBFS), which is inaudible. Not listened to.

## 0.37.0 (2026-11-12)

### Added
- **Funk song Sunday Pocket** in `songs/funk/` (104 BPM, swing 0.12, E dorian, 104 bars): Acoustic Drums with ghost snares, choked hi-hats and rimshots, Drawbar Organ with a rotary that moves from stop to slow and fast per section, bass and guitar, Stage Keys and Brass Section, Mixer and Master Chain. The drums need the kit download ("Load kit" on Acoustic Drums, about 31 MB); without that kit the song plays without drums. Not listened to. Section in `songs/styles/funk-disco.md` and rows in both songs READMEs.

## 0.36.2 (2026-11-12)

### Improved
- **Drum Kit (1.19.3): lighter page.** The marker for the current step on the step buttons was updated every animation frame on all buttons of all channels; it now only updates when the step changes. In a main-thread measurement the drawing time of Drum Kit dropped from about 0.2 to 0.03 s per 6 s. Sound, state and appearance are unchanged.

## 0.36.1 (2026-11-12)

### Fixed
- **Stutter and Transient Shaper now sit in a subcategory of Effects.** They were missing from the library layout and so stood loose at the top of Effects, above the subcategories. Stutter is now under Time & space, Transient Shaper under Dynamics.

## 0.36.0 (2026-11-12)

### Added
- **Acoustic Drums** (drums, 1.0.0): a sampled acoustic drum kit for funk, soul and jazz with real snares, hi-hats and cymbals. The recordings (a freely licensed jazz kit, CC0) are loaded through a link after a click and never copied into the repo; source, licence and download size are shown on the card before the click (sets Funk and soul, Funk and soul compact and Jazz, 15 to 45 MB per microphone). Velocity layers with crossfade, round robin, automatic ghost notes and rimshots, side stick, flam, buzz, snares on/off, tuning and damping, hi-hat with closed, pedal, half, open and splash and choking without a pop, ride with bell, crash, toms, microphone mix, separate outputs and the same clip and lane coupling as Drum Kit. Pack `acoustic-drums-styles` with 40 voicings. Not listened to.
- **Drawbar Organ** (synths, 1.0.0): a drawbar organ with a shared bank of 91 tonewheel generators (equal tempered, with octave foldback and crosstalk), two manuals and bass pedals with split points, key click, percussion, vibrato and chorus, a rotary speaker (stop, slow, fast with ramp, Doppler and two microphones), preamp with spring reverb and a second sound model, Combo. Pack `drawbar-organ-styles` with 88 tunes (jazz, soul, funk, gospel, blues, ballad, percussive, rotary, combo and bass split). Not listened to.

## 0.35.6 (2026-11-12)

### Improved
- **Reverb (1.0.1), Transient Shaper (1.0.1) and Pump (1.14.2) compute less.** States are now in local variables, constants are determined per block and for a switched-off part (for example Early at 0 in Reverb) the calculation is skipped. In a calculation test with the settings from Iron Cathedral and Skyline Ascent: Reverb 1.1 to 1.5 times faster, Transient Shaper about 1.7 times, Pump 1.0 to 1.1 times in that case (up to 3.5 times in other settings). The output is identical sample for sample (hash over all output bits, on several inputs).
- Delay and Distortion were investigated and not changed: every variant that gives the same output was not faster.
- Not listened to; the speeds were measured in Node on a busy machine.

## 0.35.5 (2026-11-12)

### Improved
- **Mastering devices compute much less.** Master Chain (1.17.1) was the most expensive device in a busy piece (in Iron Cathedral, removing it gave +0.25 on the audio time/wall time ratio). Per sample, powers, exponentials and new arrays were calculated; these are now cached or removed, the true-peak measurement uses a loop without modulo, and filter and envelope states that stayed stuck at denormal numbers after silence (around 1e-310, where the processor computes up to five times slower) are now set to zero. The same changes were made in **Balance EQ 1.15.1**, **Bus Compressor 1.15.1**, **Multiband Balance 1.15.1** (about 40% faster), **Patina 1.17.1**, **Stereo Space 1.15.1** and **Mix Check 1.15.1**.
- The sound and the reported LUFS, LRA and true-peak values are bit-identical in two test settings with 10 s of music (output and meter messages hashed). Only in silence, for values below 1e-30 (below -600 dBFS), is the output not bit-identical (largest deviation 2.3e-29). That is inaudible and was only measured.
- The processing time per block of Master Chain drops from a median of 125 to 60 microseconds in a Node test. In the real host (Chromium), Iron Cathedral got a better audio time/wall time ratio (0.70 to about 0.8 on a heavily loaded machine). Not listened to.

## 0.35.4 (2026-11-12)

### Improved
- **Devices that are lighter on the processor.** Same cause as with Celestial Mechanics (0.35.3): objects whose fields were added later, which stopped the browser from speeding up the inner loop. For each device the output was compared with the previous version and is identical sample for sample (with a fixed noise source), except where noted below.
  - **Click Synth 1.19.1:** about 3.5 times faster in the inner loop.
  - **Layered Landscape 1.14.1:** 1.6 to 2.6 times faster (parameter names are no longer rebuilt every block).
  - **Latin Percussion 1.18.1:** 1.3 to 1.5 times faster.
  - **Poly Chorus 1.13.1:** 25 to 34% faster (the settings are no longer kept in a dictionary-mode object).
  - **Grain Cloud 1.14.1** and **Four-Operator FM 1.14.1:** small gains (up to about 12% and 4 to 9%).
  - Woodwinds, Piano and Paradox were checked and not changed: nothing to gain there.
- **Cinematic Synth 1.17.1: second voice limit.** Released notes that were still ringing out did not count towards the limit of 10 voices, so when played very fast more than 150 voices sounded at once and the audio clock fell behind (measured ratio 0.29, now 1.0). There is now also a limit of 32 sounding voices: a ringing-out voice is cut first (30 ms fade), otherwise the oldest. Normal playing is unchanged; only above 32 simultaneous voices is a ringing tail cut earlier. This is a behaviour change that was not listened to.
- Not listened to; the speeds were measured in Node on a busy machine.

## 0.35.3 (2026-11-12)

### Improved
- **Celestial Mechanics (1.14.1) is much lighter on the processor.** In a busy piece with many planets this device took the most of the audio thread of all devices (measured about 52%). The planets got their fields only gradually, which stopped the browser from speeding up the inner loop; they now have the same fields from the start. In addition, no new arrays are created per audio block, there is one sine less per planet per sample and the panning is computed per block. In a calculation test with 14 planets it was two to four times faster, with exactly the same output (same samples as 1.14.0). Not listened to; it was measured that the sound does not change.

## 0.35.2 (2026-11-12)

### Fixed
- **Pulse Drums tunes: kicks no longer sound like a bongo.** In the *Pulse Drums Techno* pack (1.1.1), 24 of the 37 tunes had a kick that was too high or too short: a fundamental above 80 Hz or a decay below 0.1 s (mostly the newer drum and bass tunes with a `tune` around -6 to +4, and the short kicks of Hypnotic, Squelch, Half-Time and Miami, among others). For each tune only the kick's `tune` and `decay` were changed (the rest of the state is untouched), measured in the real host: the fundamental now lies between about 37 and 76 Hz, falling to about 32 to 59 Hz, and the decay is longer (-12 dB after 0.09 to 0.2 s). Not listened to.

## 0.35.1 (2026-11-12)

### Fixed
- **Clip Arranger (1.37.2): the matrix keeps its scroll position.** Playing a scene lower down no longer jumps back to the top scene. The matrix now also scrolls the scene that is playing into view when it is out of view.

## 0.35.0 (2026-11-12)

### Added
- **Six new songs for dance genres**, each with a Clip Arranger for the structure: **Concrete Meridian** (techno, 130 BPM, 4:26), **Late Train Home** (house, 124 BPM, 4:23), **Skyline Ascent** (trance, 138 BPM, 5:48), **Skyline Ignition** (EDM, 128 BPM, 4:15), **Slow Horizon** (progressive, 126 BPM, 7:07) and **Golden Hour Lights** (top 40 pop, 102 BPM, 3:08), in `songs/techno/`, `house/`, `trance/`, `edm/`, `progressive/` and `pop/`. The top 40 song was started with **Remix** (recipe New song, style Pop, hit score 100 out of 100) and then worked out. The Pulse Drums kicks are lower and longer (model Deep, tune -16 to -17, decay 0.8, sweep 0.65: a fundamental of about 63 Hz falling to about 45 Hz, a tail of about 0.35 s), because a high, short kick sounds like a bongo. Every track and every drum channel gets notes from the sequencer. Checked with `check-song.py` and per-device measurements; for four songs the full length was not measured in one run (the machine was overloaded, the rest was measured in test copies). **Not listened to.**

## 0.34.2 (2026-11-12)

### Fixed
- **Pop on a choke** in Drum Kit (1.19.1) and Pulse Drums (1.20.2): when a closed hat cut off an open hat, the decaying envelope jumped back to its peak. The release now holds the current value (`cancelAndHoldAtTime`). Not listened to.
- **Drum Kit 1.19.2 and Drum Machine 1.18.1**: same fix as Pulse Drums 1.20.1. A hit now starts on the next 128-sample block boundary, so every hit sounds the same at 135 BPM. Measured in an offline render (135 BPM, first 20 ms of the onset): the Drum Kit kick had a three-hit cycle (0.057 / 0.042 / 0.045) and is now even (0.044 / 0.043 / 0.043); the Drum Machine snare had 0.099 / 0.117 / 0.089 and is now even (0.106). Click Synth and Latin Percussion start in a worklet, sample-accurate, and do not have this. Not listened to.
- **Pump 1.14.1**: a duck event within half a sample of the block end was lost (about 0.4% of events); its position is now clamped to the last sample of the block.

## 0.34.1 (2026-11-12)

### Fixed
- **Hip-hop songs: every drum channel now sounds.** In Boom Bap, G-Funk, Lo-Fi and Trap, rim, shaker, cowbell, woodblock and sub 808 had their own pattern in the Drum Kit, but the Drum Kit is set to `run: false` and the Pattern Tracker never sent their notes, so they stayed silent. Each missing instrument now has its own Pattern Tracker track (**Rim**, **Shaker**, **Cowbell**, **Wood**, **Sub**) with a cable to `trigger`, with the same hits as the pattern in the kit, in the sections where the kick plays. Measured in the host over the whole song: every channel produces sound. Not listened to.
- **songs/AGENTS.md:** step 8 and the pitfalls list: check every track and every drum channel, because a channel the sequencer never drives stays silent without an error.

## 0.34.0 (2026-11-11)

### Added
- **Three drum & bass songs** in `songs/drum-and-bass/`, each in its own flavour: **Stadium Daybreak** (dancefloor, 174 BPM, A minor: supersaw hook, vocal chops, split sub and mid bass), **Amber Hours** (minimal liquid, 172 BPM, A dorian: electric-piano chords, bass guitar, flute, strings, vinyl texture) and **Iron Cathedral** (neurofunk, 174 BPM, E phrygian: morphing Neuro Bass, dry tight drums, drone and cluster, stutter fills). They use the new Neuro Bass, Transient Shaper and Stutter and the new DnB tunes. `check-song` gives exit code 0 for all three; the two heavier songs sit on the Master Chain ceiling in the drops, and the outro of Iron Cathedral was not measured. Not listened to. The style guide `songs/styles/drum-and-bass.md` lists the three flavours and the new packs.

## 0.33.0 (2026-11-11)

### Added
- **Drum & bass: three new devices and a lot of new sounds.** **Neuro Bass (1.0.0, Synths)**: a mono bass with two oscillators, FM and ring modulation, a clean mono sub under an adjustable crossover (only the highs are distorted), three waveshaper stages, a formant filter with a Morph macro, a tempo-synced LFO and a limiter; 70 tunes (Neurofunk, Detune Stack, Liquid, Jump Up, Dancefloor, Sub, Dubstep and Bass Music, Techno, Stabs and Hits). **Transient Shaper (1.0.0, Effects)**: attack and sustain up or down, independent of level, optional three bands, no latency; 35 presets. **Stutter (1.0.0, Effects)**: beat repeat on the tempo (1/4 to 1/32, triplets), gate pattern, pitch ramp, decay, tape stop and reverse; 34 presets.
- **New drum & bass tunes in 41 existing packs (about 620 tunes):** bass synths (Neurofunk, Detune Stack, Liquid, Dancefloor DnB, Jump Up, Jungle, DnB Leads), leads, keys, pads, strings and vocals (Liquid DnB, Dancefloor DnB, Neuro Pads), dark textures, risers and impacts, and drum kits with patterns (Tech Step, Liquid, Dancefloor, Neurofunk, Jump Up, Jungle, Halftime, Amen Chops). Packs go up to 1.1.0. Levels are measured and aligned per device. Not listened to.

## 0.32.0 (2026-11-11)

### Added
- **Remix (1.0.0), a new device in Tools.** Remix reads the song of a Clip Arranger, analyses key, chords, sections and hook, and puts a remix in the same Clip Arranger as an **extra song**; the first song stays and **Restore** takes the remix away. Recipes: **Hit version** and **Radio edit** (intro, verse, chorus, verse, chorus, breakdown, double chorus, outro, 3:30 at most, after a classic hit formula), **Club mix** (DJ intro with only a kick, build-ups, drops, breakdown, DJ outro), **Tempo flip** (clips and sections ×2 or ÷2 at a tempo that differs by about a factor 2, for example 68 to 138 BPM) and **New song** from a style (House, Pop, Hip-hop, Disco, Synthwave) with a key, chord progression, bass, drums and a hook from a seed, to bootstrap a song. The analysis shows the key, chords with Roman numerals, sections, hook and a hit score with checks (length, first chorus, sections of 4 bars, breakdown, outro, chords in the scale). Remix works on notes and clips and cannot listen: **not listened to**. Pack **Remix Recipes** with 21 presets, manual and screenshots in both languages.
- **Contract v1.35, §13k: reading and writing another device's state.** `host.stateOf(this, targetId)` returns a copy of another device's state, `host.setStateOf(this, targetId, state)` sets a state through that device's `setState`, only shortly after a click by the user. Optional; existing devices keep working. The validator, the tests and both contract languages are updated.

### Changed
- **Song instructions:** step 2 names a classic hit formula and points to the styles and recipes of Remix; the AGENTS.md of Clip Arranger describes how another device may read and write the song.

## 0.31.0 (2026-11-11)

### Added
- **AI Chat can adjust devices on your floor.** Ask for example for brighter high frequencies or a correction of the mastering: the AI looks at the workspace and the controls of the devices, reads in the repository what they do and proposes changes with the old and new value. **Apply** sets them, **Undo** puts them back. Nothing changes without your click.

## 0.30.25 (2026-11-11)

### Fixed
- **Pulse Drums (1.20.1): every hit sounds the same, also at 135 BPM.** At a tempo where one beat is not a whole number of 128-sample render blocks (135 BPM: 166.67 blocks), every third kick drum clicked harder than the other two, because the noise of the click sounds different when the start falls in the middle of a block. The start of each hit is now rounded up to a block boundary (at most 2.7 ms later, never earlier than planned). Measured in a real browser with the Squelch tune: the sharpest jump per hit was 0.31, 0.19 and 0.13 for the three positions and is now 0.27 for all three. Not listened to. Drum Kit, Click Synth, Latin Percussion and Drum Machine use the same construction and were not changed.

## 0.30.24 (2026-11-11)

### Changed
- **Clip Arranger (1.37.1):** less space between the ports row and the Project line, and the vertical line in the colour of the section sits further to the left, apart from the play buttons of the scenes.

## 0.30.23 (2026-11-11)

### Changed
- **Clip Arranger (1.37.0): colours with a colour picker.** Track, scene and section get a colour through a colour picker instead of a list with numbers (the pencil at the track and at the scene; Colour in the section settings). Click the name of a scene to rename it. When you choose a section, a vertical line in the colour of the section is shown to the left and right of its scenes. The cells with clip numbers in the section blocks are gone.

## 0.30.22 (2026-11-11)

### Changed
- **Clip Arranger (1.36.0): more scenes in one section.** At Scenes in the section settings you add scenes with + scene (and change the order); they play one after another, each Bars long, and the series repeats Repeats times. A clip stretched over two scenes then plays through the whole section. Songs and presets without this field sound the same.
- **The Section row under the tracks is gone** and the clip buttons in 01 are gone (they are in 02; Cut clip was added). The header of 02 now shows TRACK / SCENE / CLIP of the selected clip. The + is shown as a plain + everywhere instead of a box.

## 0.30.21 (2026-11-11)

### Changed
- **Clip Arranger (1.35.0): section 02 (Track) is now in the track header.** Click the name or the label of a track to change it, the track type is a drop-down in the header, and colour, transpose, gate, swing, velocity and Audition track (for drums also protocol, row swing and the drum rows) are behind the pencil. Live record → this clip is now in the clip editor, which has become section 02.

## 0.30.20 (2026-11-11)

### Changed
- **Clip Arranger (1.34.0): assign a clip to a scene with a drop-down list.** Every cell in the matrix has a drop-down list (▾; an empty cell shows choose clip ▾) with the clips of the library, no clip, or a new clip. The same clip may be in as many scenes as you like. An empty cell no longer creates a clip by itself.

## 0.30.19 (2026-11-11)

### Changed
- **Clip Arranger (1.33.0): the clips really are a library per track, separate from the scenes.** In 03 the clips stay in a fixed order with fixed numbers; a scene is only a row that points to one clip per track. Deleting, adding, duplicating or moving scenes no longer changes the library (in 0.30.18 the clips shifted to the back). An empty cell shows + (click makes a new clip). Take out of scene leaves the clip in 03, Delete clip completely throws it away. The same clip can be in more scenes (reference, ↻); dragging a clip from the clip bar onto a cell puts it in. Old songs and presets (including the 58 shipped ones) load and sound the same.

## 0.30.18 (2026-11-11)

### Changed
- **Clip Arranger (1.32.0): the clips are a library per track, separate from the scenes.** Taking a clip out of a scene (right-click or Delete: Take out of scene) leaves it in the clip bar (03); Delete clip completely really throws it away. The × on a scene deletes the row again (no longer just dimmed) and its clips stay in the library. A new scene (+) has empty cells; put a clip in via Reuse clip or by dragging it from the clip bar onto the cell. The library starts with 8 clips and grows up to 48. Old songs and presets sound the same. This corrects the × of 0.30.17, which only dimmed a scene.

## 0.30.17 (2026-11-11)

### Added
- **Clip Arranger (1.31.0): a stretched clip follows the song sections.** A 16-bar clip stretched over two scenes now plays section 1 and then section 2 in song mode, even if the second section does not use the scene directly below, as long as the section has no clip of its own on that track. The clip carries on where the previous section stopped, so the section lengths decide how many bars each section plays. Other tracks keep playing their own clips per section. Before, such a clip did not carry on after the first section. The song bar shows the continuation.
- **Undo and Redo per part.** The song bar, the clip matrix and the clip editor each have their own Undo and Redo buttons; they undo only the last change in that part and leave changes in other parts alone. Ctrl+Z and Ctrl+Shift+Z work for the part you clicked last. The Undo and Redo at the top still step back through everything in order.
- **Reusing a clip.** Right-click a clip: Reuse in next empty scene or in all empty scenes (or Alt-drag to another slot of the same track). The slot is a link, not a copy: a change in the clip sounds in every scene that reuses it. Make own copy detaches it again.
- **The × on a scene no longer deletes clips.** It only takes the scene out of the song sections; the row with its clips stays. **Delete empty scenes** really cleans up.

## 0.30.16