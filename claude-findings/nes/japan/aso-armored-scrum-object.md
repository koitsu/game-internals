# ASO - Armored Scrum Object (J)

ASO - Armored Scrum Object (Japan) (En).nes

- MD5: c56a41fe3d2e278753951b85639dbfaf
- SHA1: 4e246c0937770776c0628799edf538d9eca62db5
- SHA256: d068aab50f3e26e327cab7d384946048a262e3de9e1717f2d30e664cf0ed72d9

## Secrets

### Continue after Game Over

What you get: the next game goes on in the stage where you lost, and you keep your score. Normally you start again from the beginning with 0 points.

1. Lose your last ship, so that **GAME OVER** is on the screen.
2. Now use **controller 2**: press **A, B, Up, Down, B, A, Right, Left**. You have about 8 seconds. One wrong button starts the code over.
3. Wait for the title screen and press **Start** on controller 1.

Confirmed: tried in the emulator. The score and the stage were kept. From the game's code you should also keep the armor parts you had collected; that was not checked.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $811B, RESET $8000, IRQ $8251.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 0 $823A. held `$E1` (both pads together), new `$E3` (pad 1) / `$E2` (pad 2, without Start and Select).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: continue

When **GAME OVER** is on the screen, press on **controller 2**:

**A, B, Up, Down, B, A, Right, Left**

Then start a new game from the title. You keep your score and go on from the place where you died, with the armor parts you had collected.
You have about 8 seconds (`$5B` = 2 rounds of 240 frames).

$930C compares each new press with the table at $932A. After the eighth, `$EC` becomes $80, and the next start ($82F4) skips the lines that clear the score
(`$29`, `$2A`), the place (`$D2`, `$D9`) and `$DA`. A wrong button starts the code from the beginning.

Which of these bytes is which is my reading of the code; the code and the skipping are certain.

Seen in MesenCE (26 December 2026): entered on the GAME OVER screen, the code sets `$EC` to $80. To have something to keep, `$29` = 5, `$2A` = 3, `$D9` = 1 and `$D2` = 2 were written by hand at GAME OVER. After the next start with the code `$29`, `$2A` and `$D9` were still there and the game began in other scenery; without the code all were 0 and it began in the first area. `$D2` was 0 in both. The armor parts were not checked.

### Leftover: a demo recorder

$920B writes your buttons to $CB00, where the cartridge has ROM. Nothing calls it. It was the developers' tool for recording the demo.

### Reset

No reset trick.
