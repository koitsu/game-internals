# Karaoke Studio Senyou Cassette - Top Hit 20 Vol. 2 (J)

Karaoke Studio Senyou Cassette - Top Hit 20 Vol. 2 (Japan).nes

- MD5: 64b80675cc5969614fe3f73598fa535e
- SHA1: 26ef83bc245684e0392343172e06c1647d43f235
- SHA256: 04e4e17e1186df4712d95554ef4bd74c0cbae6d67951fc54db59940b2ac55c37

## Secrets

### Test screen for the microphone

This game came with its own microphone. A hidden screen tests it.

1. Hold **A + B** on controller 2, and nothing else on it.
2. Press **Reset**, or switch the console on, and keep the buttons held for a moment. The title does not come; the screen is black.
3. On controller 1, **A** plays a tone.
4. On the microphone of the game, one of its two buttons makes the screen red, the other one blue.
5. **B** on controller 1 starts the sound test: the screen turns yellow and flashes green when the microphone hears something. **A** ends it.

To leave, press Reset without holding anything.

Confirmed: the screen, the black and yellow colours and the way back with A were tried in the emulator, also with this cassette. The tone and the red, blue and green colours come from the code only.

## Technical details

Mapper 188, 16x16K PRG, no CHR ROM. NMI $FFFF, RESET $FFFF, IRQ $FFFF.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

The controllers are read at bank 7 `$AD38`: `$2D` new, `$2E` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

This is an extra cassette for the Karaoke Studio and works only together with it, so the program has no start of its own.

### The test screen

Reset calls $C40C (bank 7 $840C in this file), before the memory is cleared. It reads the controllers ($ED1C) and compares `$31`, all eight buttons of controller 2, with $03 (A + B). If they are equal, the test at $C416 runs for ever.

- Bits 0 and 1 of $6000 are the two buttons of the microphone, 0 when pressed. Bit 0 fills the palette with colour $16 (red), bit 1 with $12 (blue), neither with $0F (black). The colours are in the table at $C49B.
- A on controller 1 ($C442): a tone ($C4A0).
- B on controller 1 ($C44E): colour $28 (yellow); then bit 2 of $6000, the sound, is read until it changes, and the screen becomes $1B (green) for a moment. A leaves this part ($C471).

Seen in MesenCE (1 January 2027): the same as with the first cassette: `$31` was 3 at $C411, and the screen was black, then yellow after B.

The first eight banks are the same byte for byte as the whole [Karaoke Studio](karaoke-studio.md); only the other eight, with the songs, are new.
