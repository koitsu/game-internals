# Legend of Zelda 2, The - Link no Bouken (disk)

Link no Bouken - The Legend of Zelda 2 (Japan) (Rev 1).fds

- MD5: a99893a9d42c1ffad8cce5c03018c2a8
- SHA1: dd9d64c6d1f65572c74737b7bec34138b57f2444
- SHA256: 7def19fa9ecff2a8de5d59767f4ed93f61d45a6d98418530bab2aa0fa083419e

## Secrets

### Save without dying

1. Press **Start** for the pause screen.
2. Hold exactly **Up + A** on controller 2.
3. The game goes straight to the screen where you can continue or save.

It is the same as in the American version.

Confirmed: tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the disk system BIOS reads the controllers. `$F5`/`$F6` new, `$F7`/`$F8` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese disk version of Zelda II.

### Secret: save without dying

**Press Start for the pause screen, then hold exactly Up+A on controller 2** (file 0 $712B, $7163).

The game goes straight to the screen where you can continue or save. It is the same as in the American version.

Seen in MesenCE (26 December 2026): on the pause screen the buttons led to CONTINUE / SAVE.
