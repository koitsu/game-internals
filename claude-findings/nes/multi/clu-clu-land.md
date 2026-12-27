# Clu Clu Land (World)

Clu Clu Land (World).nes

- MD5: 0050f76b0c51be46bdf5af19569ea253
- SHA1: 834ad06071c165f06edace7bfddd7c031919a15d
- SHA256: 24f7acf10224fe9e3a068ed4f23ab861d8a2c1888149224806c35b9e3ebfec02

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C1F1, RESET $C196, IRQ $C196.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $F5C1. Buttons in `$06`, `$44`, `$00`, `$46`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
