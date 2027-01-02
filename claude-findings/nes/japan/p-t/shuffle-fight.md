# Shuffle Fight (J)

Shuffle Fight (Japan).nes

- MD5: d508799719262a54a039aa1431f036da
- SHA1: b7217fd5d570afec12d3e46855537444c98935b1
- SHA256: 87e16063915733886138ea57ddc49b810ce8d3233f0d657a84daff9d7d30dba4

## Secrets

None found. The button tests were read in the code. Nothing was tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, no CHR ROM. NMI $CD0F, RESET $FD0E, IRQ $D65F.

Status: **read in the code; no secret found;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line. Nothing was run.

The controllers are read at bank 15 `$C2AB`: `$1E` new, `$1F` held. Controller 2 is read by itself at `$C2C9`: `$20` new, `$21` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

- Bank 15 $E072 is the map: A chooses, B shows or does something for the chosen command, Start opens the menu ($EFA7), Select goes to $F115.
- Bank 15 $C9A2, bank 13 $9DB5, $A153 and $B7A7: Start skips a waiting time.
- Bank 15 $C3A3 and $C3DA wait until A or B, or any button, is pressed on one of the controllers.
- Bank 14 $A2FF, $A9EE, $AFFD and $B6E1: the fight with cards. For two players, controller 2 is used for the second one ($A336, $AA34, $B716).
- All other places are menus with Up, Down and A.
