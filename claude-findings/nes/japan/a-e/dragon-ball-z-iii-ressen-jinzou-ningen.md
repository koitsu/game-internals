# Dragon Ball Z III - Ressen Jinzou Ningen (J)

Dragon Ball Z III - Ressen Jinzou Ningen (Japan).nes

- MD5: ecc673f438bf3ce00295589fef0e3c4a
- SHA1: 451874665504660ebe3e8cfc8f396862319551af
- SHA256: d42317c3c10aa57128ecc64cbf3d7745be3daf80e2e3646799c808f015780c0d

## Secrets

### Skip a scene

While the story is told, hold **Select** and press **B**.

Not tried yet: this comes from reading the game's code.

### Hidden window

In the menu with the commands press **Select + Start** together. A window opens in which you can choose something about the fights; the password remembers it. What the choices are called is not known. One of them seems to make a certain thing never happen, another leaves it to chance.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 16, 16x16K PRG, 32x8K CHR. NMI $C64D, RESET $FFD0, IRQ $C6D9.

Status: **from code.** Nothing was run.

Buttons: `$3C`/`$3D` held, `$3E`/`$3F` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Scene: $86C7, then $879C.
- Window: bank 12 $8595 `cmp #$0C`, window $24 ($8784). The choice `$9D` is used only at bank 12 $992C: 0 chance, 1 compares the parties, 2 always no, 3 or more compares each fighter.

Leftover: bank 14 $84D8 (A + B on controller 2) has no caller.
