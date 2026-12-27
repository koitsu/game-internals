# Circus Caper (U)

Circus Caper (USA).nes

- MD5: 2eddb5965b71b4da9fd5dd67e0cd51aa
- SHA1: 636d40ebdf410a6b68a1541534b32c8e8bfc4b56
- SHA256: 36310ba639f8f0a2544d2f8e9410d56e40d057002656e24581e0d191b3958060

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $FFD0, IRQ $C006.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $B43B, bank 7 $FD0F. Buttons in `$B5`, `$B4`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
