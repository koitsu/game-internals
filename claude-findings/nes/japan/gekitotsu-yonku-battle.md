# Gekitotsu Yonku Battle (J)

Gekitotsu Yonku Battle (Japan).nes

- MD5: 0d88b65053711215b62d176133477385
- SHA1: 33d58b67cb161a2a3a2f2193745444499645de17
- SHA256: 878d4e9175d71c225dc1863231a883f5f385e3581b479b10295f4dd7bbda66b6

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0A0, RESET $C02F, IRQ $C02F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DBD3. Buttons in `$0682`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
