# Sangokushi II - Haou no Tairiku (J)

Sangokushi II - Haou no Tairiku (Japan).nes

- MD5: 7c1e5642d923dabe70756bdc42571d27
- SHA1: 3d680aaa357885beda73b324aa6c9683aff1af7d
- SHA256: c339a2f5e76eb098063e4e622a3813a60e1c1aeac673222570a4b9e458091d2a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 19, 16x16K PRG, 32x8K CHR. NMI $F800, RESET $E000, IRQ $FB2D.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $E6DE, bank 15 $F3E2. Buttons in `$81`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
