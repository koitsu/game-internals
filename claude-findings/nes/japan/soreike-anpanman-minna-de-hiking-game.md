# Soreike! Anpanman - Minna de Hiking Game! (J)

Soreike! Anpanman - Minna de Hiking Game! (Japan).nes

- MD5: 0e6ef0120c2a908a164134358dfda4e0
- SHA1: f3643b64674bfeff327cf529d37f0f10e591d106
- SHA256: ade4b0de03d241043c96921de22f5fda36a002f3cafd7de07bfa1016ba3b3109

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F4DC, RESET $FE00, IRQ $FED3.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F615. Buttons in `$38`, `$30`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
