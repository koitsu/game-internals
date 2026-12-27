# Meikyuu Kumikyoku - Milon no Daibouken (J)

Meikyuu Kumikyoku - Milon no Daibouken (Japan).nes

- MD5: 453374ebe5fc6319efd11641339a6148
- SHA1: c63cde73f561f207b7c3497930609883140bbcdc
- SHA256: 0653c13f4f70961a3241dfe8f8bd7ea1c822f99dcebbebfb6123c6ad436142dc

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $819F, RESET $8000, IRQ $FFF9.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $81E5. Buttons in `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
