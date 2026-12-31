# Gyruss (J) (disk)

Gyruss (Japan).fds

- MD5: 34da9301ad2c609813d7a52501001688
- SHA1: 8f1f8a32ccd5c19302fe8842309bd16469337b76
- SHA256: 76f9ec4e606f26eaa680d28b3d49ef2d70b329da4a82c40f57711916dd6c4d0e

## Secrets

### 30 ships

1. Press **Start** during the story to get the title screen with CONTROL A and CONTROL B.
2. At once press **A, B, Right, Left, Right, Left, Down, Down, Up, Up**. Be quick: after a few seconds the title goes back to the story.
3. Press **Start**.

A wrong button does no harm; just go on with the right one. The American cartridge has the same code ([gyruss.md](../../usa/f-j/gyruss.md)).

Confirmed: tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at file 0 $B032. `$F5`/`$F6` new, `$F7`/`$F8` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: 30 ships

**On the title, when you choose CONTROL A or B, press A, B, Right, Left, Right, Left, Down, Down, Up, Up. Then press Start.**

File 0 $B119 compares each press with the list at $B24A (80 40 01 02 01 02 04 04 08 08), the Konami order played backwards. After the
last one `$20`, the number of ships, becomes 30. A wrong button does no harm; the game waits for the right one.

It is the same code as in the American cartridge ([gyruss.md](../../usa/f-j/gyruss.md)).

Seen in MesenCE (26 December 2026): the code started one second after the title appeared set `$20` to $1E (30); it stayed so in stage 1 and the row of spare ships was long. Without the code `$20` = 4. When the code was slower the title went back to the story after about three seconds and the code was lost.
