# Ice Climber (J) (disk)

Ice Climber (Japan) (Disk Writer).fds

- MD5: d37083c78918ce561b1f9bc5e840a8e9
- SHA1: 80b6d16825519979923520eda4ace87f41bb67c2
- SHA256: 9d87b035c5798bb3ddc1a84d124d14ba5f545f3b9127a12214b84bb259e5d6f4

## Secrets

### More lives

The screen shows nothing while you do this.

1. On the title screen press **A**: once for 3, twice for 4, three times for 6. A fourth press goes back to the normal 2.
2. Press **Start**.

Confirmed: tried in the emulator. (The numbers are those that the game stores; whether it counts the life you are playing was not checked.)

The cartridge version does not have this.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$14`/`$16` held, `$15`/`$17` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

File 2 $75FC steps `$079B` through 0 to 3. At Start $75DD reads the lives `$20`/`$21` from the table $7593 (02, 03, 04, 06).

Leftover: a display CREDIT / FREE PLAY at $7641 with no caller.

Seen in MesenCE: three presses gave `$20` = 6.
