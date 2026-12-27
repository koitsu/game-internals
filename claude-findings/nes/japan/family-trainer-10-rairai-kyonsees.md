# Family Trainer 10 - Rairai Kyonsees (J)

Family Trainer 10 - Rairai Kyonsees (Japan).nes

- MD5: 5411b2497701e1a6027dd866fd2436e8
- SHA1: 7d40fc8cfbf9c61737beddbc65b75598c84cad7d
- SHA256: 5f74790ba02d8886d2b641e166f6f2e8bd76c5d936bd80139869cb45379bae7b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8068, RESET $8000, IRQ $812C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $BA4E, bank 1 $C0A6. Buttons in `$80`, `$81`, `$82`, `$83`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
