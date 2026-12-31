# Power Blazer (J)

Power Blazer (Japan).nes

- MD5: cd1a68abbfbe90e021e3f307a1bf57cd
- SHA1: 69a688091193577953b02f57aa684193a94d4034
- SHA256: 58f357e8826e48f96ebc0f5b0c2d5d689ec3fb1e42a527affe1bbb7fee65554a

## Secrets

### Start with all power-ups

1. On the title screen press **Left, Up, Right, Down, Up, Up, B, A, B, A**.
2. Start the game. The P bar is full in the first stage.

The American version, Power Blade, does not have this code.

Confirmed: tried in the emulator.

### Sound test

1. On the title screen hold **A + B + Left** on controller 2.
2. Press **Start** on controller 1.
3. The screen SOUND MODE opens. **Start** and **Select** do not leave it.

Confirmed: tried in the emulator.

## Technical details

Mapper 33, 8x16K PRG, 16x8K CHR. NMI $C10B, RESET $C0B5, IRQ $C165.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $C231. `$48`/`$49` new, `$4A`/`$4B` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Power Blade.

### Secret: full power-ups

**On the title press Left, Up, Right, Down, Up, Up, B, A, B, A** ($C32E, list at $C355).

**What it does: you start with all power-ups.** `$5D` becomes 1 and `$5E` becomes 3. The American version does not have this code.

Seen in MesenCE: `$5D` is 1 and `$5E` is 3, and the P bar is full in the first stage. It is about a quarter full without the code.

### Secret: sound test

**On the title hold A+B+Left on controller 2 and press Start on controller 1** ($C302). It is the same as in the American version.

Seen in MesenCE: the screen is headed SOUND MODE. Start and Select do not leave it.
