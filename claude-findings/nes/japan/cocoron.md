# Cocoron (J)

Cocoron (Japan).nes

- MD5: 348a3df67e2cf00d7be367223734aa3b
- SHA1: cf8f3c8b02529426750d1d1f5f8ae18253d583fa
- SHA256: f9d4c50bb6263542d8a62589b3359c9f7ec353fce0d94c3f9d36f1e1c186131b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C101, RESET $FFF2, IRQ $FFF2.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C693. Buttons in `$24`, `$20`, `$21`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
