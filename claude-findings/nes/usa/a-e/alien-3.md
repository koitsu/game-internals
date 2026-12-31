# Alien 3 (U)

Alien 3 (USA).nes

- MD5: 0bf678349fe2b6e8637cf6a7fadc6b1f
- SHA1: a6732e8c1c262be949a27c821eda144cb7dc1a28
- SHA256: 0d3e5af7e703c892e470edf1b19a2bb5531682dd0e01e7b9677954846c7ca2ad

## Secrets

### Skip the stage

1. Press **Start** to pause the game.
2. Press **Left, Right, Up, Down, Left, Right, A, B, A, B**, one at a time.
3. You go to the next level and keep your tries.

After a wrong button start the code again.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FE82, RESET $E000, IRQ $FE7F.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $E7E5. `$28`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: skip the stage

**Pause** the game, then press **Left, Right, Up, Down, Left, Right, A, B, A, B**, one at a time.
The game goes to the next stage (bank 6 $B3DF, table $B437: `$A8` is raised by 1). A wrong button starts the code over.

Seen in MesenCE (26 December 2026): the code works in the pause of the first stage. `$A8` went from 0 to 1 and the screen "LEVEL 2 MISSION" came, still with 3 tries. So it is a **stage skip**.

### Reset

No reset trick.
