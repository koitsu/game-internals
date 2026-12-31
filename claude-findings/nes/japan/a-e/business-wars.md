# Business Wars (J)

Business Wars (Japan).nes

- MD5: 0cb1e0e51794a91c2f3577a137a1e010
- SHA1: d7810420988ce3f2cd8d0ac4451055eb432a20b3
- SHA256: 107ea738724723569c4a01b27e7b32b248cad0a507acb7fdfd0603c0398462a0

## Secrets

### Hidden pictures

You need two controllers.

1. Start a new game and press A through the story until the menu with six commands appears at the right (look, think, talk and so on; the first time is at the swimming pool). Choose nothing. Press on **controller 2**: **Up, Up, Down, Down, A, B, A**.
2. On controller 2, **B** now shows the next place (16 in all) and **A** the next person (24 in all). **Up** and **Down** move the line between the picture and the text, which can make the screen look broken.

Controller 1 still works, and the game goes on as usual.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, no CHR ROM. NMI $A100, RESET $E100, IRQ $A181.

Status: **from code; run in MesenCE.**

Buttons: `$17`/`$18` new, `$19`/`$1A` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 15 $EFC8, table $FC83, step `$0425`; then `$0424` = 9. Viewer at $FED5: `$A0` (0-15), `$9E` (0-23), `$DB` (the line where the screen is split).

### Emulator notes

Nothing was set in RAM. New game, A about 29 times until `$29` = $67 (the command menu, the only state that calls $EFC8). The code gave `$0424` = 9 and `$0425` = 8. B changed the background (house, street, plane), A changed the portrait and the name under it. Down made `$DB` larger, Up smaller. A on controller 1 then used the menu normally. The code does not work while $29 is $72 (choosing what to look at) or $60 (text).
