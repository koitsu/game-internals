# Meimon! Daisan Yakyuubu (J)

Meimon! Daisan Yakyuubu (Japan).nes

- MD5: 7b80643b9d08de4f924c21aabefc5860
- SHA1: fc1c79436db5dc28436821057dbb2bf6fffa61cb
- SHA256: f9bea8b10ad022ea1160359954a3736774bc3f063e19f7aec5ba7eadf97de632

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 16, 8x16K PRG, 16x8K CHR. NMI $FB15, RESET $F9E2, IRQ $FE65.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C29A. Buttons in `$0415`, `$1B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
