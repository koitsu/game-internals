# Shadowgate (U)

Shadowgate (USA).nes

- MD5: ca60f59a09052fca55daccdd4268c435
- SHA1: 6e1252412a86f164b1fbda09cbfed8621c314ee8
- SHA256: 02f1ff3229135bf8e49e9bcaa27a6d354ba4b84be2903948b951ef735317903f

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $ECA3, RESET $E800, IRQ $EB49.
Status: **from code, not yet run.**

Pad routine: bank 7 $EB77/$EB53. New presses in $F5/$F6, held buttons in $F7/$F8.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

The buttons only move the cursor and work the menus.

### Other checks

| Where | What |
|---|---|
| Bank 6 $A2A5-$A2F2 | Cursor movement, A, B, Select and Start in play |
| Bank 6 $A4E1 | Menu: directions choose, A and B act |

### Reset

No reset counter and no reset trick found.
