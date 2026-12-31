# Bomber King (J)

Bomber King (Japan).nes

- MD5: 7eef6df8c9f1516b67a85a75ae109dd4
- SHA1: d4f89c053fbe3fdc6540e02114bb7b0de347f83a
- SHA256: a6668e1c139ae6d4f79fbd7269f0ce63b8f1ea80fd9a8165ccf52d3d26985f1f

## Secrets

### Cheat mode

Your bombs and items are never used up, you can choose items you do not have, and you can walk through walls. It lasts until Reset. All of these conditions must be true at the same time during a normal stage:

1. You have exactly **62 bombs**.
2. Your energy is completely full.
3. The stage music has played through once.
4. The last enemy you destroyed was of one certain kind. (See [Robo Warrior](../../usa/p-t/robo-warrior.md), the American version, for details.)
5. Your man faces **down**.
6. Now hold **Up + Left** on controller 2.

To walk through walls in cheat mode, hold **B + Select** while you move.

Confirmed in the emulator. (The conditions were set there by hand, not reached by playing.)

### Stage select

1. Switch on the cheat mode first (see above).
2. During a stage hold exactly **Up + Left + Select** on controller 1.
3. Choose a stage.

Confirmed in the emulator: the screen opens. Choosing another stage there was not seen.

### Theme song on the title screen

No button code is needed.

1. Enter the bonus room at the end of certain stages. The first one is in stage 1-1.
2. The title screen then has a third line for the theme song, until you press Reset.

Confirmed in the emulator: the third line appears. (Its mark was set there by hand, not by entering the bonus room.)

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $CF95, RESET $C0D0.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: $CFDF. `$0E` controller 1 held, `$10` new; `$0F` controller 2 held, without Select and Start.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Robo Warrior. The same secrets are in both; see [robo-warrior.md](../../usa/p-t/robo-warrior.md) for the details of the conditions.

### Secret 1: cheat mode

During ordinary stage play **controller 2 holds Up + Left** while all of this is true ($C6D0):

- the last enemy destroyed was type 5 (`$0528` = 5)
- the stage music has played through once (`$01B9` not 0)
- energy is completely full (`$01C6` = $FF, `$01C7` = $0F)
- the player faces down (`$78` = 2)
- the player has exactly **62 bombs** (`$4C` = $3E)

`$01ED` then becomes 1 and stays so until Reset:

- bombs and items are not used up ($E162, $DDCA), and items can be chosen even with none in stock ($E870)
- holding **B + Select** while moving goes through walls ($CBFE)

### Secret 2: stage select, in cheat mode only

Hold **exactly Up + Left + Select** on controller 1 during stage play ($C390). A stage can then be chosen.

### Difference from Robo Warrior: the theme song

The title screen has a third menu item for the theme song, shown only while `$02F8` is not 0. In Robo Warrior nothing sets that flag. Here $8EB4 in bank 6 sets it when the bonus room at the end of
certain stages is entered, the first one being 1-1. The item then stays until Reset. No button code is involved.

### Reset

No button is read there. RAM is cleared, apart from a few bytes that nothing was found to use.

Seen in MesenCE (26 December 2026): with 62 bombs, full energy and the other conditions set by hand, Up + Left on controller 2 set `$01ED` = 1.

Seen in MesenCE (26 December 2026): with the cheat mode on, Up + Left + Select opened a black screen with the words OPENING STAGE; Start began the game again. Changing the number was not seen.

Seen in MesenCE (26 December 2026): with the mark `$02F8` set by hand the title menu had the lines START, CONTINUE and THEME SONG; without it only the first two.
