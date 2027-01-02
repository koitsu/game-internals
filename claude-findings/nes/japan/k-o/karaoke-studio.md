# Karaoke Studio (J)

Karaoke Studio (Japan).nes

- MD5: 8419ed18c937a437a5da5bb1f5f1fdb6
- SHA1: c666dd2df23a2d70948fee0434bd243e8b2c87ff
- SHA256: d478c1262dae3079ee34574d61b6ceb55ac7093f358af2b4e2bdd6a9ce950b01

## Secrets

### Test screen for the microphone

This game came with its own microphone. A hidden screen tests it.

1. Hold **A + B** on controller 2, and nothing else on it.
2. Press **Reset**, or switch the console on, and keep the buttons held for a moment. The title does not come; the screen is black.
3. On controller 1, **A** plays a tone.
4. On the microphone of the game, one of its two buttons makes the screen red, the other one blue.
5. **B** on controller 1 starts the sound test: the screen turns yellow and flashes green when the microphone hears something. **A** ends it.

To leave, press Reset without holding anything.

Confirmed: the screen, the black and yellow colours and the way back with A were tried in the emulator. The tone and the red, blue and green colours come from the code only.

## Technical details

Mapper 188, 8x16K PRG, no CHR ROM. NMI $C2DC, RESET $C1BA, IRQ $C311.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $ED1C. Controller 1: `$2E` held, `$2D` new; the two buttons of the microphone count as Select and Start. Controller 2: `$31`, used only by the test screen and bank 5 $B31F.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### The test screen

Reset calls bank 7 $C40C, before the memory is cleared. It reads the controllers ($ED1C) and compares `$31`, all eight buttons of controller 2, with $03 (A + B). If they are equal, the test at $C416 runs for ever.

- Bits 0 and 1 of $6000 are the two buttons of the microphone, 0 when pressed. Bit 0 fills the palette with colour $16 (red), bit 1 with $12 (blue), neither with $0F (black). The colours are in the table at $C49B.
- A on controller 1 ($C442): a tone ($C4A0).
- B on controller 1 ($C44E): colour $28 (yellow); then bit 2 of $6000, the sound, is read until it changes, and the screen becomes $1B (green) for a moment. A leaves this part ($C471).

Seen in MesenCE (1 January 2027): with A + B held on controller 2 at Reset `$31` was 3 at $C411 and the screen was black; B made it yellow, A black again. Control without the buttons: `$31` was 0 and the title came.

The other uses are ordinary: choosing a song and its settings (bank 7 $C8BB to $D514), the pages with the songs ($D9F1 to $E26E), and Start ($C335 and $C340).
