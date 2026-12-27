# The Simpsons - Bart vs. the World (U)

Simpsons, The - Bart vs. the World (USA).nes

- MD5: ddbf9726e9ef8ee1e976d6954e9282d3
- SHA1: c28043255655d32e2347be85b834bfaf801b9220
- SHA256: 7c5f6f47851d31f503fdb8a6b61e68236cb1491a4fdd07b23742edfba19dd88e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $D0D7, RESET $FFDB, IRQ $D153.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $D49A. Buttons in `$0474`, `$F4`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
