# Style guide: synthwave

*Nederlandse versie (brontekst, leidend bij verschil): [synthwave.md](synthwave.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Nocturnal, nostalgic electronic pop-rock from the 1980s. Gated reverb on the snare, pulsing eighth-note bass, wide pads, arpeggios.
- Melodies are singable and emotional, often in minor.
- Retro drum machines, walking bass and long hall reverb.

## Tempo and time signature

- 4/4. Range 80 to 120 BPM; typically 96 to 112. Half-time variants around 80.
- Swing: 0 to 0.1.

## Key and harmony

- Natural minor, sometimes major. Simple progressions.
- Example A minor (A3 = 57): `i VI III VII` = Am F C G (57 60 64 / 53 57 60 / 48 52 55 / 55 59 62), each chord 1 bar (cycle of 4) or 2 bars.
- Alternatives: `i VII VI VII`, `i iv VI V`.
- Bass plays the root notes (A1 = 33, F1 = 29, C2 = 36, G1 = 31) in eighth notes.

## Rhythm

```
kick       X...x...X...x...     (step 0,4,8,12; vel 1.0 / 0.8)
snare      ....X.......X...     (step 4, 12; vel 1.0, with gated reverb)
hat closed x.x.x.x.x.x.x.x.     (eighths; vel 0.6 / 0.45)
tom fill   ............xoxo     (last bar of 4: toms 1/16, vel 0.7)
```

- Bass figure (eighth notes): `x.x.x.x.x.x.x.x.` with all notes on the root note (A1 = 33), gate 0.5, accent on step 0 and 8; or octave-pulsing 33 / 45 / 33 / 45.
- Arpeggio 1/16 over the chord, `up`, gate 0.4, vel 0.55 to 0.75, accent on the first.
- Microtiming: no swing; at most `humV` 0.1.
- Fill: tom roll or snare roll in the last bar of every 4 or 8 bars.

## Bass

- Mono, note number 28 to 45. Pulsing on eighth notes with saw or pulse, gate 0.5, velocity 0.8; or walking bass.
- Follows chord root notes (A, F, C, G), chord change on beat 1.
- Octave jump on step 4 and 12 for movement.

## Chords and pads

- Wide polyphonic pad (Am: 57 60 64) in long notes (gate 1), vel 0.5, with chorus.
- Stabs: Am on step 0 and 6 for rhythm; string-like tone.
- Arpeggios alongside the pad: the same chord tones in 1/16.

## Melody and lead

- Singable lead, 4 to 8 notes per phrase, minor pentatonic plus the major sixth (A: 69 72 74 76 79 81).
- Long notes (2 to 4 steps) alternated with short ones; climax in the chorus lead (+12).
- Density 40 to 60 percent; echo/delay on the lead.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 8 | pad and arpeggio; hats |
| Verse | 16 | kick, bass, snare, pad; arp softer |
| Chorus | 16 | all layers, lead, arp louder |
| Verse 2 | 16 | like verse with extra arp |
| Chorus 2 | 16 | like chorus, lead +12 |
| Bridge | 8 | only pad, arp and lead |
| Chorus 3 | 16 | all layers, extra tom fills |
| Outro | 8 | winding down |

Total 104 bars; at 108 BPM approximately 3 minutes 51.

## Dynamics and nuance

- Recognizable: gated snare, pulsing bass, wide pads, slow filter opening.
- Common mistakes: too much swing; pads too short; bass that doesn't follow the root notes; no chord change per bar; too many high frequencies in the pad.
- Velocity: pad 0.5, arp 0.6, lead 0.7 to 0.85.

## Matching devices, tunes and presets

- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) and [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md) (folder `Synthwave`, tunes `Retro Drive` and `Night Ride`).
- Bass: [Sub Line](../../devices/synths/SubLine/AGENTS.md) (folder `Synthwave`), [Basic Mono](../../devices/synths/BasicMono/AGENTS.md) (folder `Synthwave`), [Low Bass](../../devices/synths/LowBass/AGENTS.md) (folder `Synthwave`), [Acid Stepper](../../devices/synths/AcidStepper/AGENTS.md) (folder `Synthwave`).
- Pads and leads: [Poly Chorus](../../devices/synths/PolyChorus/AGENTS.md) (folder `Synthwave`), [Supersaw Swarm](../../devices/synths/SupersawSwarm/AGENTS.md) (folder `Synthwave`), [Triple Osc Poly](../../devices/synths/TripleOscPoly/AGENTS.md) (folder `Synthwave`), [Four-Operator FM](../../devices/synths/FourOperatorFM/AGENTS.md) (folder `Synthwave`), [Bowed Ensemble](../../devices/synths/BowedEnsemble/AGENTS.md) (folder `Synthwave`).
- Sequencers: [Chord Sequencer](../../devices/sequencers/ChordSequencer/AGENTS.md) (folder `Synthwave` in [chord-sequencer](../../presets/chord-sequencer.patchkamer-presets.json)), [Scale Arpeggiator](../../devices/sequencers/ScaleArpeggiator/AGENTS.md) (folder `Synthwave and Retro`), [Step Sequencer](../../devices/sequencers/StepSequencer/AGENTS.md) (folder `Melodic Hooks`, including `Synthwave Lead`), [Clip Arranger](../../devices/sequencers/ClipArranger/AGENTS.md) (folder `Retro & Game`, `Synthwave Night Drive`).
- Effects: [Chorus](../../devices/effects/Chorus/AGENTS.md), [Room](../../devices/effects/Room/AGENTS.md), [Phaser](../../devices/effects/Phaser/AGENTS.md), [Gate](../../devices/effects/Gate/AGENTS.md) (preset "Gated Tail" in [gate](../../presets/gate.patchkamer-presets.json)) for gated reverb on the snare.

## Minimal starting setup

1. Drum Kit (folder `Synthwave`), BPM 104, swing 0.
2. Step Sequencer: bass in eighth notes (note 33), to Sub Line.
3. Chord Sequencer: track A pad (`fifth` or `minor`, root 57, progression `[0,-4,3,-2]` with `fifth`), to Poly Chorus.
4. Scale Arpeggiator on the pad chords, to a second synth (Triple Osc Poly).
5. Room (long hall) on the snare and lead, Chorus on the pad.
6. Mixer, Master Chain, Speakers.
