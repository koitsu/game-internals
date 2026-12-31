# Shin Jinrui - The New Type (J)

Shin Jinrui - The New Type (Japan).nes

- MD5: fbbf5268e88b00c8ce5f139263fe6424
- SHA1: 54dd7b18517c57df6336e576ef8da46c238598c8
- SHA256: a98a097b37a43ed34801bea39d002b8d4cdcb6cbf077fe487cf0b01673b3c1ea

## Secrets

### Continue after GAME OVER

When GAME OVER is on the screen, hold any **direction** and press **Start**. You go on from the start of the section in which you died. Your score goes back to 0.

Start without a direction, or waiting, leads to the title screen, and the next game begins at the first stage.

Confirmed: tried in the emulator with Up and with Left. The stage and the last life were set by hand.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8093, RESET $8000, IRQ $FFF9.

Status: **read in the code; tried in MesenCE.**

Pad routine: bank 0 `$83CA`. `$05` / `$06` = controllers 1 and 2 held; `$AFE5` gives the newly pressed buttons.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- `$AF44`: the GAME OVER screen. It waits for Start (`$AF68`-`$AF6D`). At `$AF7D` it tests the held buttons with `lda $05 / and #$0F`: with no direction it jumps to `$AECC` (title), with one it returns.
- `$862C`-`$8640`: calls that screen and, when it returns, sets the lives in `$7D` to 2 and takes the starting point from the table at `$882C` with the section number `$48`.
- If nothing is pressed, the counter `$90` runs out and the game goes to `$AECC` too.

### Emulator notes

`$48` = 3, `$8A` = 1 and `$7D` = 0 set by hand, then GAME OVER. Up + Start and Left + Start: `$48` = 2, `$7D` = 2, and the game goes on in the cave section.
Start alone: title, and the next game starts with `$48` = 0.

### Reset

`$8480` looks for the mark 41, 93 in `$86`, `$87`, so the high score survives a Reset. No button is read there.
