# Style guide: trap

*Nederlandse versie (brontekst, leidend bij verschil): [trap.md](trap.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper. See also [hip-hop_EN.md](hip-hop_EN.md).

## Characteristics

- Half-time beat: the snare or clap falls on beat 3 (step 8), the hats roll in 1/16, 1/32 and triplets.
- Deep, gliding sub-bass (long notes with glide) and dark melody lines.
- Sparse, spacious production: lots of silence, short hooks.

## Tempo and time signature

- Written in 4/4, 130 to 170 BPM, felt as half-time (65 to 85). Typically 140 to 150.
- Swing: 0; the rhythm comes from rolls and triplets.

## Key and harmony

- Minor, phrygian or harmonic minor; one root note or two chords.
- Example F minor (F2 = 41): Fm = 53 56 60, Db = 49 53 56, Eb = 51 55 58, C = 48 52 55.
- Progression `i VI VII` or `i bII` (Fm Gb); every 2 to 4 bars.
- Bass follows the root notes (F1 = 29, Db1 = 25, Eb1 = 27).

## Rhythm

```
kick       X.........x.....     (steps 0 and 10; vel 1.0 / 0.85)
snare      ........X.......     (step 8; vel 1.0)
hat closed xxxxxxxxxxxxxxxx     (1/16; vel varies 0.4 to 0.8)
open hat   ..............o.     (step 14; vel 0.5)
```

Hat roll (last 4 steps of a bar at 1/32, `res` 32):

```
roll 1/32  ................xxxxxxxxxxxxxxxx   (res 32: 32 steps = 1 bar; the last 16 = beats 3 and 4; vel rises 0.3 to 1.0)
```

- Hat pattern: 1/16 with missing steps and accent (vel 0.8 on steps 0, 4, 8, 12; 0.45 in between); triplet roll via Wanderer `div` `"1.5"` or Step Sequencer `res` 32.
- Bass figure (F1 = 29): long note on step 0 (`ln` 8), short note on step 10 (`ln` 2); glide to the next note.
- Microtiming: hats with `humV` 0.2 for a human feel; no swing.
- Fill: every 4 bars the last bar with a snare roll at 1/32.

## Bass

- Sine sub, note number 24 to 36; long notes (gate 1 to 1.5) with glide between notes.
- Velocity 0.9 to 1; occasionally a short pitch-slide sound.
- The kick must not mask the sub: short kick sound or sidechain via Pump.

## Chords and pads

- Dark pad or strings (Fm: 53 56 60), vel 0.4 to 0.6, long notes.
- Piano or bell-like line in the high octaves with lots of reverb.
- Few chords; space for the vocal and the hats.

## Melody and lead

- Short motif (3 to 5 notes), often repeated with one note varying; minor pentatonic (F: 77 80 82 84 87).
- Bell, flute or pluck; lots of space, delay.
- Density 20 to 40 percent; velocity 0.6 to 0.85.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 8 | melody and hats |
| Verse | 16 | kick, snare, sub, hat pattern; space for vocal |
| Pre-chorus | 4 | roll, riser |
| Chorus (drop) | 8 | full beat, extra melody |
| Verse 2 | 16 | like verse 1 |
| Chorus | 8 | like before |
| Outro | 8 | winding down |

Total 68 bars; at 144 BPM approximately 1 minute 53.

## Dynamics and nuance

- Recognizable: snare on beat 3, hat rolls with rising velocity, long gliding sub.
- Common mistakes: snare on 2 and 4 (turns into regular hip-hop at 140); hats with equal velocity; sub not mono; too many melodies at once.
- 1 beat of silence before the drop.

## Matching devices, tunes and presets

- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) and [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md) (folder `Hip-hop`, tune `Trap`), [Loop Slicer](../../devices/samplers/LoopSlicer/AGENTS.md) (folder `Trap`), [Samplebank](../../devices/samplers/Samplebank/AGENTS.md) (folder `Trap`).
- Bass: [Low Bass](../../devices/synths/LowBass/AGENTS.md) (folder `Trap`, `Heavy Trap Sub`, `Glide Trap Bass`).
- Sequencers: [Wanderer](../../devices/sequencers/Wanderer/AGENTS.md) (folder `Rolls and Ratchets`, preset `Trap Style Rolls` in [wanderer](../../presets/wanderer.patchkamer-presets.json)), [Euclidean Rhythms](../../devices/sequencers/EuclideanRhythms/AGENTS.md) (folder `Fills and Rolls`), [Step Sequencer](../../devices/sequencers/StepSequencer/AGENTS.md) (`res` 32 for rolls).
- Melody: [Four-Operator FM](../../devices/synths/FourOperatorFM/AGENTS.md), [Karplus String](../../devices/synths/KarplusString/AGENTS.md), [Stage Keys](../../devices/synths/StageKeys/AGENTS.md).
- Effects: [Room](../../devices/effects/Room/AGENTS.md), [Pump](../../devices/effects/Pump/AGENTS.md), [Grit](../../devices/effects/Grit/AGENTS.md).

## Minimal starting setup

1. Drum Kit (tune `Trap`), BPM 144, swing 0.
2. Step Sequencer for the bass (note 29, long notes), to Low Bass.
3. Step Sequencer or Wanderer (`res` 32 or `div` `"1.5"`) for the hat rolls, to the hat of the drum machine.
4. A melody via Chord Sequencer or Step Sequencer to Four-Operator FM, with Room.
5. Mixer, Master Chain, Speakers.
