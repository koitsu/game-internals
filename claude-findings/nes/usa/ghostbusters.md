# Ghostbusters (U)

Ghostbusters (USA).nes

- MD5: c81254a0119efce108e38cac31eeb0d1
- SHA1: d6668d9470e1e6951b97c444379869aa3df21d42
- SHA256: 6c553820bd9b56b60362564257336e09896bd9a76c62f6e1aed75500874ab58a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8261, RESET $B104, IRQ $82FA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $DDC6. Buttons in `$2C`, `$30`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
