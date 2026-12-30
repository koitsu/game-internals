# Family Boxing (J)

Family Boxing (Japan).nes

- MD5: 0cef020ab2041047d33328ac532b64ba
- SHA1: caeea521c53560bac88e4375da529fe297fc1fe8
- SHA256: 8800d57d348af3ac48d0d373718cd571e790618652b2fe5f509e0eaf8a8313c9

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 206, 4x16K PRG, 8x8K CHR. NMI $C0C4, RESET $FFDA, IRQ $FFDA.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$0712`/`$0714` held, `$0713`/`$0715` before; $CAEC makes a number from 1 to 8 of the new button. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The menus and the fight test one button at a time through that number, or A and B (3:$CEE8). No list of buttons was found.
