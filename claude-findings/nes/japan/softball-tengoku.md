# Softball Tengoku (J)

Softball Tengoku (Japan).nes

- MD5: 570a844d730e144fb32d9aed50941815
- SHA1: f4ad3e7c950de17e54a51d0871128d394b2fef5c
- SHA256: 683f4fef7757fa7f90919331b546dc88ca26ba6b2139df1450e00e22d1565a40

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $D397, RESET $C001, IRQ $D558.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E545. Buttons in `$43`, `$41`, `$2F`, `$44`, `$9B`, `$2E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
