# Style guide: trance

*Nederlandse versie (brontekst, leidend bij verschil): [trance.md](trance.md).*

This file is for AI agents composing a song in this style. It belongs with [../AGENTS.md](../AGENTS.md) (Dutch) and the music theory layer ([NL](../MUSIC-THEORY.md) · [EN](../MUSIC-THEORY_EN.md)); read those first. Reading rule for rhythm grids: `X` strong (0.95 to 1), `x` normal (0.7 to 0.85), `o` weak (0.45 to 0.6), `g` ghost (0.25 to 0.4), `.` rest; 16 characters are one bar in 1/16. You cannot listen to this; everything below has been checked on paper.

## Characteristics

- Euphoric and building. Long build-ups, a break with melody and a drop with the supersaw lead.
- Rolling offbeat bass, 1/16 arpeggios or gated pads, big chords.
- Emotional minor progression; climax in the break.

## Tempo and time signature

- 4/4. Range 128 to 140 BPM; uplifting 136 to 140, progressive 126 to 132.
- Swing: 0 (straight). Gate effects give the rhythm.

## Key and harmony

- Natural minor; also phrygian or harmonic minor for tension.
- Example A minor (A3 = 57): `i VI III VII` = Am F C G (57 60 64 / 53 57 60 / 48 52 55 / 55 59 62), each chord 1 bar (4-bar cycle) or 2 bars (8-bar cycle).
- Alternative: `i VII VI VII` (Am G F G) or `i iv VI V` (Am Dm F E; E major = 52 56 59).
- Keep the chords close together (voice leading), use 1st and 2nd inversion.

## Rhythm

```
kick       X...X...X...X...     (steps 0,4,8,12; vel 1.0 / 0.95)
clap       ....X.......X...     (vel 0.85) + extra layers in the drop
hat open   ..X...X...X...X.     (offbeat; vel 0.85; gate 0.5)
hat closed o.o.o.o.o.o.o.o.     (eighths; vel 0.45)
```

- Bass (A1 = 33): rolling offbeat `.xxx.xxx.xxx.xxx` (the kicks stay free, three notes between the kicks), note 33, gate 0.4, vel 0.8; accent 1.0 on the first note after the kick.
- Gate pad: one chord (Am 57 60 64) in 1/16, pattern `xx.xx.xx.xx.xx.x` with gate 0.3 for the "gated" effect.
- Arpeggio (1/16): Am ascending 57 60 64 69, or via [Scale Arpeggiator](../../devices/sequencers/ScaleArpeggiator/AGENTS.md) `up`, `rate` 1, `gate` 0.3, accent on the first of every four.
- Build-up fill: snare roll on 1/16 → 1/32, velocity 0.3 → 1.0 over 4 to 8 bars.

## Bass

- Mono, note number 33 to 45, rolling on the sixteenths between the kicks (see above).
- Follows the chord roots: A (33), F (29), C (36), G (31) — only let the bass change on the first beat of the bar.
- [Pump](../../devices/effects/Pump/AGENTS.md) creates room for the kick.

## Chords and pads

- Supersaw chords (wide), long notes for the pad: 1 bar (16 steps) per chord, vel 0.5 to 0.6.
- Stabs on the offbeat: gate 0.3, vel 0.7.
- Pad and chord thicker in the break, thinner in the drop so the lead stays on top.

## Melody and lead

- The hook motif sits in the break and returns in the drop. 8 to 16 notes, minor pentatonic plus the seventh (A: 69 72 74 76 79 81).
- Rising phrases with a leap to the fifth, a climax (octave) and a descent. Gate 0.8 to 1.
- Lead one octave higher in the last repetition (+12).
- Arpeggio hook: 1/16 over the chord tones with accent on the strong beat.

## Arrangement and song structure

| Section | Bars | What's added / removed |
|---|---|---|
| Intro | 16 | kick, hats; bass after 8 bars |
| Build-up 1 | 16 | arpeggio and pad added, filter opens |
| Break | 16 | no drums or bass; chords, pad and hook; riser and snare roll in last 4 bars |
| Drop | 32 | all layers: kick, bass, hats, clap, lead |
| Break 2 | 16 | like break but one octave higher |
| Drop 2 | 32 | extra layers, lead +12 |
| Outro | 16 | fading out |

Total 144 bars, at 138 BPM about 4 minutes 10.

## Dynamics and nuance

- Recognizable: one tension arc per break; velocity rises in the build-up; offbeat bass always present.
- Common mistakes: too little contrast between break and drop; hook too early; bass playing over the kick without sidechain; no riser.
- Filter and reverb automation over the build-up (see [Multi-Segment Envelope](../../devices/modulators/Mseg/AGENTS.md)).

## Progressive: long build-up

Progressive trance uses the same devices and harmony as above, but with a much slower rate of change: layers are added one at a time, not every 8 or 16 bars but every 16 to 32 bars.

- Keep each filter movement or extra layer going for 16 to 32 bars (see [MUSIC-THEORY.md](../MUSIC-THEORY.md) §9 and §10 for the general build-up theory); automate with [Multi-Segment Envelope](../../devices/modulators/Mseg/AGENTS.md) or [Drift](../../devices/modulators/Drift/AGENTS.md) over that length.
- Chords: [Chord Poly](../../devices/synths/ChordPoly/AGENTS.md), map `Progressive Trance` in [chord-poly-styles](../../tunes/chord-poly-styles.patchkamer-tunes.json).
- Tempo slightly lower than uplifting trance (126 to 132 BPM); otherwise the same rhythm and bass structure as above.
- Example: [slow-horizon](../progressive/slow-horizon.patchkamer-song.json) (songmap `progressive`), 224 bars, two peaks after a long build-up.

## Matching devices, tunes and presets

- Drums: [Drum Kit](../../devices/drums/DrumKit/AGENTS.md) and [Drum Machine](../../devices/drums/DrumMachine/AGENTS.md), map `Trance` in [drum-kit-styles](../../tunes/drum-kit-styles.patchkamer-tunes.json) and [drum-machine-styles](../../tunes/drum-machine-styles.patchkamer-tunes.json).
- Lead and pads: [Supersaw Swarm](../../devices/synths/SupersawSwarm/AGENTS.md), map `Trance` in [supersaw-swarm-styles](../../tunes/supersaw-swarm-styles.patchkamer-tunes.json); [Triple Osc Poly](../../devices/synths/TripleOscPoly/AGENTS.md) (map `Trance`); [Chord Poly](../../devices/synths/ChordPoly/AGENTS.md) (maps `Trance`, `Progressive Trance`).
- Bass: [Basic Mono](../../devices/synths/BasicMono/AGENTS.md) (map `Trance`), [Sub Line](../../devices/synths/SubLine/AGENTS.md) (map `Trance`), [Acid Stepper](../../devices/synths/AcidStepper/AGENTS.md) (map `Trance`).
- Sequencers: [Chord Sequencer](../../devices/sequencers/ChordSequencer/AGENTS.md) (presets map `Trance` in [chord-sequencer](../../presets/chord-sequencer.patchkamer-presets.json)), [Scale Arpeggiator](../../devices/sequencers/ScaleArpeggiator/AGENTS.md) (map `Trance and Dance`), [Wanderer](../../devices/sequencers/Wanderer/AGENTS.md) (map `Genre Starters`, including a trance lead).
- Effects and mastering: [Pump](../../devices/effects/Pump/AGENTS.md), [Room](../../devices/effects/Room/AGENTS.md); [Master Director](../../devices/mastering/MasterDirector/AGENTS.md) (lists trance as a style; see also [balance-eq](../../presets/balance-eq.patchkamer-presets.json), map `Festival`).

## Minimal starting setup

1. Drum Kit (map `Trance`), BPM 138, swing 0.
2. Basic Mono or Sub Line with Step Sequencer (note 33, rolling pattern).
3. Chord Sequencer (track A, `minor` or `fifth`, progression `[0,-4,3,-2]` (Am F C G with `fifth`) or write out the chords in `notes`) to Supersaw Swarm.
4. Scale Arpeggiator for the arpeggio on the same chords.
5. Pump on bass and pad; Room on the lead.
6. Mixer, Master Chain, Speakers; build sections via mute/solo or via Pattern Playlist.
