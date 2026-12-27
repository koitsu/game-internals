# Famista '89 - Kaimaku Ban!! (J)

Famista '89 - Kaimaku Ban!! (Japan).nes

- MD5: 52c733942bc7b8bce7e0ccaacba13386
- SHA1: 425ffb883939d754634a9f7d7b3de6621c805fba
- SHA256: c91684a219a51d44036b5a75be6f548635546b313b4c031b20a01eaab1dfe9b3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $F06C, RESET $F000, IRQ $F000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FA25. Buttons in `$01C6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
