# Fire Emblem Gaiden (J)

Fire Emblem Gaiden (Japan).nes

- MD5: 7dee7324cad643eb2d3e652500e4962d
- SHA1: cdead23d0114eec572d0aeadca415445bdae6602
- SHA256: d03ae65bef342c20787e9ab096e4686a3d9b2526510efb4c314e232b93115d4f

## Secrets

### Sound test

There are two ways to open it.

**On the title screen:**

1. Press **Up, Down, Left, Right, Up**. After a wrong direction start again.

**After the ending:**

1. On the last picture press **Up, Down, Left, Right, Up, A**.

In the sound test **Up** and **Down** choose a number from 0 to 95, **A** plays it and **B** stops.

Confirmed: both ways work in the emulator. (The last step of the ending was set there by hand.)

## Technical details

Mapper 10, 16x16K PRG, 16x8K CHR. NMI $C163, RESET $C075, IRQ $C075.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $C2E5. new `$1A`, held `$1E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test

- On the title screen press **Up, Down, Left, Right, Up** (bank 4 $9770, table $9798). Any wrong direction starts the code over.
- After the ending, on the last picture, press **Up, Down, Left, Right, Up, A** (bank 11 $ABE2, table $AC02).

Both open the same **sound test** ($AC54): Up and Down choose a number from 0 to 95, **A** plays it, **B** stops.

Seen in MesenCE (26 December 2026): the way from the title screen opens the sound test. For the way after the ending the last step was set by hand on the title screen (`$05AF` = $0A, `$29` = 1, `$2B` = 3): Up, Down, Left, Right, Up, A then opened SOUND TEST MODE (`$05AF` = $0C).
