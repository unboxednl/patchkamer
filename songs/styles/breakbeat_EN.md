# Style guide: breakbeat

*Nederlandse versie (brontekst, leidend bij verschil): [breakbeat.md](breakbeat.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Broken, syncopated drums instead of four on the floor; ghost snares and shifted kicks.
- Funky bass, filter stabs and samples or short hooks; breakbeat loops that vary slightly each bar.
- Energetic, danceable, playful.

## Tempo and time signature

- 4/4. Range 120 to 140 BPM; classic 125 to 135. Faster variants (150+) lean toward jungle.
- Swing: 0.05 to 0.2; ghost notes carry the groove.

## Key and harmony

- Minor, dorian or blues; often one or two chords.
- Example D dorian (D3 = 50): Dm7 = 50 53 57 60, G7 = 55 59 62 65; vamp `i7 IV7`.
- Bass follows the root with fifth and seventh (D2 = 38, A2 = 45, C3 = 48).

## Rhythm

Basic break:

```
kick       X.....x...x.....     (step 0, 6, 10; vel 1.0 / 0.8 / 0.85)
snare      ....X.......X...     (step 4, 12; vel 1.0)
ghost snr  .g.g..g..g.g..g.     (vel 0.25 to 0.4; alternating per bar)
hat closed x.x.x.x.x.x.x.x.     (eighths; vel 0.65 / 0.45)
hat open   ..............o.     (step 14, vel 0.5)
```

Second bar of a two-bar loop (different kicks, different snare ghost):

```
kick       X.......x.x.....     (step 0, 8, 10)
snare      ....X.......X..g     (step 4, 12; ghost step 15)
```

- Fill: every 4 bars, last bar with a snare roll at 1/32 (rising velocity) or a reversed hit pattern.
- Microtiming: ghosts 0.02 to 0.05 step late; hats slightly tilted (`humT` 0.1).
- Bass figure: `x..x..x...x..x..`, notes 38 / 38 / 45 / 48, gate 0.5; accent on the first.

## Bass

- Funky: octave jumps and fifth (38 / 50 / 45), gate 0.4 to 0.6, velocity 0.7 to 0.95; occasional glide.
- Sub line for heavier variants (note number 28 to 40).
- Pump not needed, but a light sidechain on the kick keeps the space clear.

## Chords and pads

- Filter stab on step 3 and 10 (`...x......x.....`) gate 0.25, vel 0.6 to 0.8, chord Dm7 (50 53 57 60).
- Sampled or organ-like hook; pads under a break.
- Stereo-wide background and a narrow lead in the middle.

## Melody and lead

- Short, playful hook of 4 to 6 notes from D dorian (62 64 65 67 69 72), syncopated.
- Call and response over two bars; variation by moving the last note.
- Acid or electro line possible, see [electro](electro.md).

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 8 | break and hats, filter closed |
| Build-up | 8 | bass and stab added |
| Main section A | 16 | all layers; small break variation every 4 bars |
| Break | 8 | drums out, hook or pad |
| Main section B | 16 | extra percussion, hook higher |
| Outro | 8 | winding down |

Total 64 bars; at 130 BPM approximately 2 minutes.

## Dynamics and nuance

- Recognizable: ghost snares, shifted kicks, funky bass, varying fills.
- Common mistakes: kick on every beat (becomes house); ghost snares with the same velocity as the main snare; no variation after 4 bars; hats too loud.

## Matching devices, tunes and presets

- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) (folder `Electro`, tune `Breakbeat`), [Pulse Drums](../../devices/drums/PulseDrums/AGENTS.md) (folder `Breaks` in [pulse-drums-techno](../../tunes/pulse-drums-techno.patchkamer-tunes.json)), [Loop Slicer](../../devices/samplers/LoopSlicer/AGENTS.md) (folder `Breakbeat` in [loop-slicer-styles](../../tunes/loop-slicer-styles.patchkamer-tunes.json)), [Click Synth](../../devices/drums/ClickSynth/AGENTS.md) (folder `Breakbeat`).
- Bass: [Acid Stepper](../../devices/synths/AcidStepper/AGENTS.md) (folder `Breakbeat`), [Low Bass](../../devices/synths/LowBass/AGENTS.md).
- Sequencers: [Euclidean Rhythms](../../devices/sequencers/EuclideanRhythms/AGENTS.md) (folder `Drum & Bass and Breakbeat` in [euclidean-rhythms](../../presets/euclidean-rhythms.patchkamer-presets.json)), [Pattern Playlist](../../devices/sequencers/PatternPlaylist/AGENTS.md) (folder `Bass Music`, preset `Jungle Breakbeat Roller`).
- Effects: [Filter](../../devices/effects/Filter/AGENTS.md), [Room](../../devices/effects/Room/AGENTS.md), [Grit](../../devices/effects/Grit/AGENTS.md).

## Minimal starting setup

1. Loop Slicer (tune from `Breakbeat`) or Drum Kit; BPM 130, swing 0.1.
2. Step Sequencer for the bass (note 38, `len` 16), to Acid Stepper or Low Bass.
3. Chord Sequencer (track A, `minor7`, root 50) for the stab to Chord Poly.
4. Filter and Room on the stab.
5. Mixer, Master Chain, Speakers.
