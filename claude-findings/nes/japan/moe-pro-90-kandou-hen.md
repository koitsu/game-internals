# Moe Pro! '90 - Kandou Hen (J)

Moe Pro! '90 - Kandou Hen (Japan).nes

- MD5: 7e97cbbce696d20b2e3c0fbd68004d47
- SHA1: 76b2c679a6e0a67650fcd767b6a1e482d0cbe4fe
- SHA256: 27679be64180abf00914964341fd7857e4eb9ec0145e938424579b0ce5dd9a77

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 18, 16x16K PRG, 16x8K CHR. NMI $C120, RESET $FE00, IRQ $C1CD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C9A7. Buttons in `$31`, `$35`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
