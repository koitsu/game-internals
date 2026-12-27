# Crazy Climber (J)

Crazy Climber (Japan).nes

- MD5: 8398bff2f584ffd75352f9944a05d2d9
- SHA1: d48810f9009b17136ac083d8e81b83b7be88180a
- SHA256: f956016be2cec66deb181688b2e8a1200eca64d9ce57b90ee8a4921b8cdf1e23

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 180, 8x16K PRG, no CHR ROM. NMI $8500, RESET $8000, IRQ $8000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 5 $A11B. Buttons in `$3A`, `$0730`, `$3B`, `$073C`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 0 $80F3: "ERIKO"
