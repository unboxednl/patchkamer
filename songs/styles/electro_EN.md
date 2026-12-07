# Style guide: electro

*Nederlandse versie (brontekst, leidend bij verschil): [electro.md](electro.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Robotic, tight, cool. Syncopated kick, clap or snare on 2 and 4, short synth bleeps.
- Bass as the rhythmic lead voice; vocoder or robot voice optional.
- Futuristic and mechanical, no swing.

## Tempo and time signature

- 4/4. Range 110 to 135 BPM; typically 120 to 128.
- Swing: 0 to 0.05.

## Key and harmony

- Minor or phrygian, often one root note; minor third and fifth.
- Example C minor (C2 = 36): Cm = 48 51 55, Gm = 55 58 62, Ab = 56 60 63, Bb = 58 62 65.
- Progression `i bVI bVII` (Cm Ab Bb: 48 51 55 / 56 60 63 / 58 62 65) or `i iv` (Cm Fm).

## Rhythm

```
kick       X..x..x...x.x...     (step 0, 3, 6, 10, 12; vel 1.0 / 0.8)
snare/clap ....X.......X...     (step 4, 12; vel 0.9)
hat closed x.x.x.x.x.x.x.x.     (eighths; vel 0.6 / 0.4)
hat open   ......o.......o.     (step 6, 14; vel 0.5)
perc       ..g...g..g...g..     (rimshot/conga, vel 0.3)
```

- Kick with the Euclidean 5/16 structure: `x...x..x..x..x..` ([Euclidean Rhythms](../../devices/sequencers/EuclideanRhythms/AGENTS.md) steps 16, pulses 5).
- Bass figure (C2 = 36, 16 steps): `x..x..x...x..x..` with notes 36 36 39 36 43, gate 0.5, accent on the first; 1/16 arpeggio (36 43 36 39) for a sequencer pulse.
- Microtiming: none; but ghost percussion with `humV` 0.1.
- Fill: a quick tom roll at 1/32 or a bleep run (short notes, ascending).

## Bass

- Mono, note number 24 to 48. Short notes (gate 0.3 to 0.5) or a pulsing 1/16 (all steps, vel 0.6, accents on 0, 6, 12).
- Sawtooth or pulse with filter and fast envelope; occasional slide.
- Light sidechain (Pump) or none.

## Chords and pads

- Cool pad (Cm: 60 63 67) or tight stab on step 0 and 10; gate 0.25 to 0.5; vel 0.6.
- Strings or choir-like tone for the background. Chorus on the pad.
- Vocoder: voice as a sawtooth chord, see [Vocoder](../../devices/effects/Vocoder/AGENTS.md).

## Melody and lead

- Bleep lead: 2 to 5 notes, minor pentatonic (C: 72 75 77 79 82), gate 0.3, short rests.
- Density 30 to 50 percent, call and response between lead and bass.
- Pitch slides or small jumps; reverb and delay.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 8 | kick and hats, bleep |
| Build-up | 8 | bass added, perc added |
| Main section A | 16 | all layers |
| Break | 8 | drums and bass out, pad and bleep |
| Main section B | 16 | all layers, lead higher |
| Outro | 8 | layers out |

Total 64 bars; at 124 BPM approximately 2 minutes 4.

## Dynamics and nuance

- Recognizable: syncopated kick, short notes, cold pad, small velocity differences.
- Common mistakes: adding swing (loses tightness); too many chords; long notes instead of short ones; bass and kick on the same hits without sidechain.

## Matching devices, tunes and presets

- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md), [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md) (folder `Electro`, tunes `Breakbeat` and `Robot`), [Click Synth](../../devices/drums/ClickSynth/AGENTS.md) (folder `Electro`), [Pulse Drums](../../devices/drums/PulseDrums/AGENTS.md) (folder `Electro`).
- Bass: [Duofone](../../devices/synths/Duofone/AGENTS.md) (folder `Electro`), [Basic Mono](../../devices/synths/BasicMono/AGENTS.md) (folder `Electro`), [Sub Line](../../devices/synths/SubLine/AGENTS.md) (folder `Electro`), [Acid Stepper](../../devices/synths/AcidStepper/AGENTS.md) (folder `Electro`), [Cross Mod Mono](../../devices/synths/CrossModMono/AGENTS.md) (folder `Electro`).
- Pads and stabs: [Chord Poly](../../devices/synths/ChordPoly/AGENTS.md) (folder `Electro`), [Triple Osc Poly](../../devices/synths/TripleOscPoly/AGENTS.md) (folder `Electro`), [Poly Chorus](../../devices/synths/PolyChorus/AGENTS.md) (folder `Electro`).
- Sequencers: [Euclidean Rhythms](../../devices/sequencers/EuclideanRhythms/AGENTS.md) ([presets](../../presets/euclidean-rhythms.patchkamer-presets.json)), [Step Sequencer](../../devices/sequencers/StepSequencer/AGENTS.md) (folder `Bass Lines`).
- Effects: [Vocoder](../../devices/effects/Vocoder/AGENTS.md), [Chorus](../../devices/effects/Chorus/AGENTS.md), [Room](../../devices/effects/Room/AGENTS.md).

## Minimal starting setup

1. Drum Machine or Drum Kit (folder `Electro`), BPM 124, swing 0.
2. Step Sequencer: bass (note 36, short notes) to Duofone or Basic Mono.
3. Step Sequencer 2 or Wanderer (`minor pentatonic`, root 72) for the bleep lead.
4. Chorus and Room on the pad.
5. Mixer, Master Chain, Speakers.

## Additional notes

- Keep all patterns on the grid; variation comes from omitted hits and velocity.
- Give the bleep lead and the bass each their own register (72 to 84 and 24 to 48).
- Check that the kick does not coincide with the bass without sidechain.
