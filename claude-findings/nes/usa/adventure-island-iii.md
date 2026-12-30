# Adventure Island III (U)

Adventure Island 3 (USA).nes

- MD5: 708b6d6e89441562975020ebd53c17af
- SHA1: dae249756b7a511ba31bbb6f1a6c9c1f0b96a7c5
- SHA256: 4d232816c6f47e99466e8debbb00ccc81e76df8064a3bd59bde662ffffae8472

## Secrets

### Stage select

You also start with one of each of the eight items.

1. On the title screen wait until START is shown.
2. Press **Down, Up, Left, Right, B, A, B, A** on controller 1 within about 8 seconds. These must be the first eight buttons you press.
3. The STAGE SELECT menu with stages 1 to 8 appears. Move with the **directions** and press **A** or **Start**.

After a wrong button wait until the title screen comes again.

Confirmed: tried in the emulator.

## Technical details

Mapper 4 (MMC3), 8x16K PRG, 16x8K CHR, same engine as Adventure Island II. Fixed banks 14/15 at $C000/$E000.
NMI $E0E3, RESET $FFAE -> $E010, IRQ $E17F.

Status: **from code; the title screen code was run in MesenCE.**

Bank numbers below are 8K banks (`work/advisl3_8k`). Banks 10 and 11 run at $A000.

Pad routine $E28D (bank 15): new `$65`, held `$67` for pad 1. Pad 2 (`$66`/`$68`) is read but
nothing uses it.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: stage select code

On the title screen, once START is showing, press on pad 1:

**Down, Up, Left, Right, B, A, B, A**

A menu of stages 1 to 8 appears. **Directions** move, **A or Start** begins that stage.
You also start with **one of each of the eight items**.

- $A447 (bank 10) stores every non-zero `$65` in `$0330-$0337`, count `$033F`.
- After the eighth press $A60E compares them with the table at $A622:
  `04 08 02 01 40 80 40 80`.
- A match sets step `$71`=$0E -> $A52D-$A58A, the menu.
- $A57D writes 1 to all eight item counts `$0380-$0387`.
- $A590 copies the cursor (0-7) to the stage number `$D0`.

Limits:

- Only the **first eight** presses count. The check runs once, then `$033F` becomes 9 and
  nothing more is recorded until the title is set up again ($A401).
- During the title animation any button just skips ahead ($A2D9) and is not recorded.
- The title gives way to the demo after about 8 seconds ($A438-$A444).
- It also works on the START/CONTINUE title after a game over; nothing checks for that.

Seen in MesenCE: the menu is headed STAGE SELECT. Down and Right move to stage 6, A begins there, and the item counts are 1.

### Reset

$E010: same 00..0F signature at `$07F0-$07FF` as Adventure Island II. If it is wrong,
$0700-$07EF is filled with $FF. Reset presses are not counted and no button is read.

### Unused

`$07DA` is a leftover debug byte: bit 0 stops certain checks in play ($B74C, $AC7B and others),
bit 1 switches on demo recording ($F373). The only write to it stores 0 ($A0C0).

### Other button use

Pause ($EF05, $F0DD), item grid before a stage ($AFD3-$B0A4), skip on result screens
($B60D, $BB3E, $B8ED), and normal player control (bank 13).

### Not covered

Hidden eggs, bonus rooms and other gameplay secrets.
