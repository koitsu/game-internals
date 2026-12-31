# Dragon Ball Z III - Ressen Jinzou Ningen (J)

Dragon Ball Z III - Ressen Jinzou Ningen (Japan).nes

- MD5: ecc673f438bf3ce00295589fef0e3c4a
- SHA1: 451874665504660ebe3e8cfc8f396862319551af
- SHA256: d42317c3c10aa57128ecc64cbf3d7745be3daf80e2e3646799c808f015780c0d

## Secrets

### Skip a scene

While the story is told, hold **Select** and press **B**.

Confirmed: tried in the emulator.

### Hidden window: the battle mode

On the map, in the menu with the commands (いどう, メニュー, マップ), press **Select + Start** together. The hand must be on the menu, not on a card or on the map; **B** goes back to the menu. A window with the title バトルモード きりかえ せってい (change the battle mode) opens. Choose with the directions and **A**:

- ぜんぶ2D: all fights in 2D. They take place on the map, with small figures.
- よわいテキは2D: weak enemies in 2D (this is the normal setting)
- ぜんぶ3D: all fights in 3D, with the big fight scene
- ピンチだけ 3D: 3D only when you are in trouble

The password remembers the choice.

Confirmed: tried in the emulator. The window opened in ordinary play, after the first scenes. A fight with "all 2D" stayed on the map, and fights with "all 3D" and "only in trouble" showed the big scene. In the very first fight, against Freeza, Select + Start does nothing. That the password remembers the choice comes from reading the code.

## Technical details

Mapper 16, 16x16K PRG, 32x8K CHR. NMI $C64D, RESET $FFD0, IRQ $C6D9.

Status: **from code; run in MesenCE.**

Buttons: `$3C`/`$3D` held, `$3E`/`$3F` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Scene: $86C7, then $879C.
- Window: bank 12 $8595 `cmp #$0C`, window $24 ($8784). The choice `$9D` is used only at bank 12 $992C: 0 chance, 1 compares the parties, 2 always no, 3 or more compares each fighter.

Seen in MesenCE (30 December 2026): the first fight has `$31` = 1 and does not use the menu of bank 12. With `$31` = 6, `$32` = 0 and `$33` = 0 written by hand there, Select + Start opened the window. The choices are `$9D` = 0 (all 2D), 1 (weak enemies 2D; the value at the start), 2 (all 3D) and 3 (3D in trouble).

Later the same day, by playing: on the map `$31` = 6. With `$32` = $0A (moving) the buttons do nothing; B twice gives `$32` = 1, and then Select + Start opened the window (`$32` = 9, choice in `$68`). For the fights `$9D` was set by hand to 0, 2 and 3; $992C ran once in each.

Leftover: bank 14 $84D8 (A + B on controller 2) has no caller.
