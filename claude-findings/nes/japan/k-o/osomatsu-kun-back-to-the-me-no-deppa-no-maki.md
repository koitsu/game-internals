# Osomatsu-kun - Back to the Me no Deppa no Maki (J)

Osomatsu-kun - Back to the Me no Deppa no Maki (Japan).nes

- MD5: cbc8c03798ad8648c5e99562eb09fc47
- SHA1: c7e3edd01d7212231147fe73456aae96391554c6
- SHA256: 39b160b30fa2b9c4899ffd03b060e6d91d685abd93b21b9d1cf9e663ab53f231

## Secrets

No secret that you can use was found. All places where the game looks at the buttons were read in the code. A few test functions of the makers are left over, but a switch in the cartridge turns them off.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C97B, RESET $FFB0, IRQ $CA3B.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $C5EC. `$2D` / `$30` = held buttons of controller 1 / 2, `$2F` / `$32` = new.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The counting at bank 6 $9E86 makes the cursor move at an even speed. The word that the script found is the mark of the save RAM or of the RAM after Reset.

### Test functions that are switched off

The ROM has a switch at bank 7 $FFD8. It is $FF, which means off.

- $C76B: Left held and B pressed on controller 2 would flip bit 7 of `$4C`. $C783: B on controller 2 would set `$4B` = $8B, which ends the scene. Nothing that calls these two was found.
- Bank 6 $9975 would ask for B on controller 1.
- $F4E9 would set `$94` = 1, which nothing reads.

Seen in MesenCE (31 December 2026): with the switch changed to 0 in the emulator's memory `$94` became 1, but Left + B and B on controller 2 still did nothing. So these two really are not called.

Read again on 31 December 2026: the other places are play, the shops, the menus and the talk, each for one button. Reset ($FFB0) looks at no buttons.
