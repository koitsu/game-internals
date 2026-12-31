# Tetris 2 + Bombliss (J)

Tetris 2 + Bombliss (Japan) (Rev 1).nes

- MD5: e00ae4799c8cfce0bc66fa238d7eb1d9
- SHA1: 596a7074a9a53bdeca61276dfe7ead890b448baf
- SHA256: 716bf64b1bff1af957d67283fa770c33212bbd26a59328cb7b2197909921436d

Tetris 2 + Bombliss (Japan).nes

- MD5: 08eb6ebffca40859ffb80f8130e42063
- SHA1: 7d29802903f3eaf94f14c547bcda2d5e4a994c80
- SHA256: 485e2df5729f0a225fd42b9ac56c54fc3806d932d508fd183da96b91c74d9259

## Secrets

### Clear the whole memory

This deletes all names and records from the battery memory at once. **It cannot be undone.**

1. You need at least one name. On the screen Select Player, choose **Eliminate Name**. The screen turns red.
2. Hold **A + B + Down** on **controller 2**.
3. Press **B** on controller 1.
4. A box says MEMORY CLEAR. Choose **OK** with Right and press **A**. With CANCEL nothing is deleted.

Confirmed: tried in the emulator.

### Back to the title screen

Hold **A + B + Select + Start** on controller 1. The game starts again, as with Reset.

Confirmed: tried in the emulator, on the screen Select Player.

## Technical details

Mapper 1, 8x16K PRG, no CHR ROM. NMI $C8E9, RESET $FFD8, IRQ $CF2C.

Status: **read in the code; tried in MesenCE.**

Pad routine: bank 7 $CE98. Buttons: `$14` controller 1, `$15` controller 2. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code (Rev 1)

- Bank 4 $A515: the Eliminate Name screen. B, or A on Exit with no name marked, goes to $A542. There the pads are read again and `$15` (controller 2) must have bits $23 set: A + B + Down.
- Bank 4 $A919 draws the box. $A92A makes the same test and draws MEMORY CLEAR (text at $AA5F) instead of ELIMINATION; `$05` = $FF marks the full clear. So the code also works when names are marked and A is pressed on the last line.
- Bank 4 $A97F: OK destroys the signature at $6000 and $7F54, so that the game sets up the memory again.
- Bank 7 $C976: in the interrupt, the first four buttons (A, B, Select, Start) held together jump through the reset vector.

Seen in MesenCE: the box appears, and after OK the name AAA is gone (Rev 1). The box also appears in the first release. The restart was seen in the first release.

### Version: first release

The same code; the two tests are at bank 4 $A53C and $A921.
