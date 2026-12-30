# 720 Degrees (U)

720 Degrees (USA).nes

- MD5: 7a3d0a025c2d73a42ceed45ad9e95df4
- SHA1: 267a18051a695a373fa1cf6262a9403356d6552f
- SHA256: a7feba645df8f1f81e8a2a45a1032c839aeb264fe5aef5049663eb5caf003e00

## Secrets

### Choose your class

1. On the START / CONTINUE screen move the cursor to **Continue**.
2. Hold **A + Select + Start + Left** on controller 2. The line changes from Class 1 to Class 2, 3, 4 and back to 1.
3. Let go when the class you want is shown.
4. Press **Start** on controller 1.

With the cursor on START you always begin in Class 1.

Confirmed: tried in the emulator.

### End the game

1. During play hold exactly **Select + Start** on controller 2. The game goes back to the title.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C372, RESET $C000, IRQ $E898.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $D5DD. raw `$05A4`/`$05A5`; $D60B turns the bits around: `$1F` (pad 1) / `$20` (pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: choose your class

On the START / CONTINUE screen, move the cursor to **Continue** and hold **A, Select, Start and Left on controller 2**. The line changes from Class 1 to
Class 2, 3, 4 and back to 1. Let go when the class you want is shown, and press Start on controller 1.

Bank 0 $9DEE compares controller 2 with exactly these four buttons ($D4 after the bits are turned) and adds 1 to `$020F`, up to 4.
With the cursor on START the class is set back to 1 ($9E5A). The words are in the ROM at bank 0 $A353.

Seen in MesenCE (26 December 2026): with the cursor on Continue the four buttons on controller 2 raised `$020F` to 2, and it stayed 2 after letting go. The picture was too small to read the class on the screen, and a start from that class was not compared.

Seen in MesenCE (26 December 2026): a game started this way looks different from a normal one: the ground of the park is orange instead of grey. So the choice of the class works.

### Secret 2: end the game

During play, hold **Select+Start on controller 2** (exactly those two): the game stops and goes back to the title ($C1D9).

### Reset

No reset trick.

Seen in MesenCE (26 December 2026): Select + Start on controller 2 goes back to the title.
