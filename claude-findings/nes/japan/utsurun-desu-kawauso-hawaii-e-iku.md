# Utsurun Desu - Kawauso Hawaii e Iku (J)

Utsurun Desu - Kawauso Hawaii e Iku (Japan).nes

- MD5: da9eb3677851244cd33dc879566a22bb
- SHA1: 6ce0bdc5e6f596ba60db980d28f2f07ec1cbed44
- SHA256: 8896f995c0550a8f75bb8ea429ca81bf8df1747ad5fa5beb7184f02f0da8f04b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E05D, RESET $E000, IRQ $E158.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C18F. Buttons in `$64`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
