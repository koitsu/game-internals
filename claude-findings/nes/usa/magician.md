# Magician (U)

Magician (USA).nes

- MD5: 1183deeac6cc1b4874a055e7de6debce
- SHA1: 6549607ee165fd6f21a7106308bae502ca5f5bec
- SHA256: d211c668fa57245827b0b4092d1aae7daee8ac918f3889d9a1fd24af36c24606

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR, battery RAM. NMI $F9AB, RESET $F9C1, IRQ $F9B3.

Status: **from code, not yet run.**

Pad routine: $F12D, one controller, read until two readings agree. It splits the pad into one flag per button:
`$2E` left/right, `$2F` up/down, `$30` Start, `$31` Select, `$32` B, `$33` A (held); `$34` to `$39` the same, new.

### Result: no secret codes found

I followed every use of these flags. None looks at a button sequence, an unusual combination or a second controller.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $8382 | Start, Select | title: start, or go to "game restore" |
| $80F6 | Up, Down, Start | choose the saved game |
| $8DD0 to $8E65 | A, B, Start, Select | attack or spell, change, pause, menu |
| $E7AE to $E8A0 | D-pad, A, B, Start, Select | put a spell together from syllables |
| $E480, bank 3 $ACDC | D-pad, A, B | menus and shops |

The game has no passwords. It saves inside the cartridge instead.

### Reset

RAM is cleared and no button is read.
