# Karaoke Studio Senyou Cassette - Top Hit 20 Vol. 1 (J)

Karaoke Studio Senyou Cassette - Top Hit 20 Vol. 1 (Japan).nes

- MD5: 6f1221a85642691a43d53f3332d118c1
- SHA1: 2ff6aa21cd76bc0f88d1bf21abeb7ea349e51468
- SHA256: 8f8ebabfc4a59da07b294d70b368076f8671557cbc1596a0166a3f92f82bfde3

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
