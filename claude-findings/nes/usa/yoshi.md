# Yoshi (U)

Yoshi (USA).nes

- MD5: 84bacfe4a403062fead4876d6bd7dc84
- SHA1: 71cc02d4a005c6ad71f1fbf2b3ccd890d65056a3
- SHA256: da1aac1a8360162cc80073d167a348606931368135d26243c1499a182f25b8e5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $E122, RESET $FFDA, IRQ $E1ED.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D2E6. Buttons in `$0249`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
