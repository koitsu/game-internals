# Krion Conquest, The (U)

Krion Conquest, The (USA).nes

- MD5: 98d5e0db3b4d98800ea2464dc6a85fdc
- SHA1: 9d1969cbbdfadd5ff99052fb786b0e4e1056437c
- SHA256: 74ff86e73b64855fa5953edc192f4886ec930614c5c427d50effedcbd364a6a4

## Secrets

No secret button code that works was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The game notices if **A + B + Select** are held when the title screen ends, but in this version nothing happens. It was a shortcut of the developers, and its other half was removed.

The Japanese version, [Magical Kid's Doropie](../../japan/k-o/magical-kids-doropie.md), has four working codes on the title screen, among them a stage select. Their button lists are not in this version.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E11B, RESET $E100, IRQ $E180.

Status: **from code, not yet run.**

Pad routine: $C1D8. `$16`/`$17` held, `$59` buttons, `$58` D-pad.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes that work

### Leftover: A + B + Select on the title screen

If exactly A + B + Select are held when the title screen ends, the game sets `$31` to 1 ($8155). In this version nothing reads it:
the code after the title ($E2BB) goes on as usual and `$31` is overwritten.

The cartridge also holds an older copy of the same program, left by accident in the last 16K of the graphics ROM. There the next
instruction is `lda $31`, and a value other than 0 jumps to $E49B. That sets up a screen and calls bank $0A at $BC00.
So the combination was a developer's shortcut whose other half was removed. What the screen was, I did not establish.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| Bank 1 $8319 | Left, Right, Start, A | title menu |
| Bank 2 $8EDC | Start | skip a story scene |
| Bank 2 $9160 | A, B | faster text |
| $F059 | Start | pause and weapon menu |

### Reset

The RAM is cleared. No button check.
