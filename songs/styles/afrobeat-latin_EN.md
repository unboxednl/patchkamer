# Style guide: afrobeat and latin

*Nederlandse versie (brontekst, leidend bij verschil): [afrobeat-latin.md](afrobeat-latin.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Layers of rhythmic patterns that together form a groove: bell, shaker, congas, bass, guitar or keys ostinato.
- A core rhythm (clave pattern) or bell as rhythmic anchor; each voice has its own pattern.
- Afrobeat: long vamps, a 12/8 feel or 4/4 with syncopation; latin: built on a core rhythm (son, rumba), montuno pattern.

## Tempo and time signature

- 4/4 or 12/8 (12 steps per bar). Afrobeat 100 to 125 BPM, salsa 160 to 220, bossa nova 120 to 150, reggaeton 85 to 100.
- Swing: 0 to 0.2; often straight with syncopation instead of swing.

## Key and harmony

- Dorian, mixolydian, major and minor; often 1 or 2 chords (vamp) or a short cycle.
- Example A dorian/minor (A3 = 57): Am7 = 57 60 64 67, D7 = 50 54 57 60, Dm7 = 50 53 57 60, E7 = 52 56 59 62.
- Salsa: `i iv V i` or `ii7 V7 Imaj7`; bossa: `Imaj7 ii7 V7 Imaj7` in C (Cmaj7 Dm7 G7 Cmaj7).
- Chord 1 or 2 bars; an afrobeat vamp can stay on one chord for 8 bars.

## Rhythm

Core rhythms in 16 steps:

```
son 3-2    X..x..x...x.x...     (steps 0, 3, 6, 10, 12)
rumba 3-2  X..x...x..x.x...     (steps 0, 3, 7, 10, 12)
tresillo   X..x..x.X..x..x.     (3+3+2 twice)
```

12/8 bell (12 steps, `div` `"0.75"` in Euclidean Rhythms, or pattern length 12):

```
bell 7/12  x.xx.x.xx.x.         (12 steps; vel 0.8)
shaker     xoxoxoxoxoxo         (12 steps; vel 0.5 / 0.35)
```

- Afrobeat 4/4: kick `X..x..x...x.....`, snare `....X.......X...`, shaker `xoxoxoxoxoxoxoxo`, bell `x.x..x.x..x.x...`.
- Conga tumbao: `..x.g.x.x..g.x..` (open hit step 2/6/8/12, ghost 4/11; vel 0.3 to 0.85).
- Bass (A1 = 33): tumbao `x..x..x.x..x....`, notes 33 33 40 (root note, fifth), gate 0.5.
- Montuno piano: syncopated chords `x..x.x..x..x.x..` (steps 0, 3, 5, 8, 11, 13), gate 0.3 to 0.5.
- Microtiming: core rhythm exactly on the grid; ghost hits and shaker with `humV` 0.15.

## Bass

- Syncopated, melodic; root note and fifth; range 28 to 52.
- Afrobeat: a repetitive line that repeats every 8 bars, with small variations.
- Velocity 0.7 to 0.9, accents on the syncopations.

## Chords and pads

- Guitar or piano ostinato in 1/16 (Am7: 57 60 64 67), short notes, vel 0.5 to 0.8.
- Horns: short stabs (gate 0.3) on step 0, 3, 8 (`x..x....x.......`), small melodic motifs.
- Organ or strings as filler (vel 0.4).

## Melody and lead

- Call and response: horns or lead ask, the vocal line (or second lead) answers.
- Pentatonic or dorian (A: 69 72 74 76 79); short phrases of 2 bars, syncopated.
- Density 40 to 60 percent; leave room for the percussion.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 8 | percussion, bell, shaker |
| Vamp 1 | 16 | bass, drums, guitar ostinato |
| Horns/theme | 16 | stabs and melody |
| Solo/vamp 2 | 16 | extra layers |
| Breakdown | 8 | percussion and bass only |
| Finale | 16 | all layers, higher |
| Outro | 8 | winding down |

Total 88 bars; at 110 BPM approximately 3 minutes 12.

## Dynamics and nuance

- Recognizable: layered patterns, syncopation, no single voice playing everything, gradual build-up.
- Common mistakes: all percussion on the same beats; a core rhythm that shifts; too many chord changes; fixed velocity.
- Velocity per layer: bell 0.7, shaker 0.35 to 0.5, conga 0.3 to 0.85, bass 0.7 to 0.9.

## Matching devices, tunes and presets

- Percussion: [Latin Percussion](../../devices/drums/LatinPercussion/AGENTS.md); tunes in [latin-percussion-styles](../../tunes/latin-percussion-styles.patchkamer-tunes.json), folders `Salsa`, `Son`, `Mambo`, `Cha-Cha-Cha`, `Rumba`, `Bossa Nova`, `Samba`, `Merengue`, `Bachata`, `Cumbia`, `Reggaeton`, `Latin Jazz`, `Latin Soul`.
- Rhythm: [Euclidean Rhythms](../../devices/sequencers/EuclideanRhythms/AGENTS.md), folder `Afro & Latin` in [euclidean-rhythms](../../presets/euclidean-rhythms.patchkamer-presets.json); [Pattern Tracker](../../devices/sequencers/PatternTracker/AGENTS.md), folder `World and Latin` (`Bossa Nova Rows`, `Samba Batucada Rows`); [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md), folder `Reggae & World`.
- Bass and keys: [Basic Mono](../../devices/synths/BasicMono/AGENTS.md), [Low Bass](../../devices/synths/LowBass/AGENTS.md) (folder `Funk`), [Stage Keys](../../devices/synths/StageKeys/AGENTS.md) (folders `Funk`, `Jazz`), [Karplus String](../../devices/synths/KarplusString/AGENTS.md) (folders `World`, `Flamenco`).
- Horns: [Triple Osc Poly](../../devices/synths/TripleOscPoly/AGENTS.md) (folder `Funk`), [Chord Poly](../../devices/synths/ChordPoly/AGENTS.md), [Brass Section](../../devices/synths/BrassSection/AGENTS.md) (folder `Funk`) and [Brass Studio](../../devices/synths/BrassStudio/AGENTS.md) (tag `style/latin`) for horn stabs.
- Effects: [Room](../../devices/effects/Room/AGENTS.md).

## Minimal starting setup

1. Latin Percussion (tune from `Son` or `Rumba`) on the clock; BPM 110.
2. Euclidean Rhythms (folder `Afro & Latin`) for extra bell and shaker, to the same Latin Percussion (port `notes`) or a Drum Kit.
3. Step Sequencer: bass (note 33, tumbao), to Low Bass.
4. Chord Sequencer track A: `minor7` ostinato (`division: 1`) to Stage Keys or Karplus String.
5. Horns via Step Sequencer to Triple Osc Poly; light Room.
6. Mixer, Master Chain, Speakers.
