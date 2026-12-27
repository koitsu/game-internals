# Solstice - Sanjigen Meikyuu no Kyoujuu (J)

Solstice - Sanjigen Meikyuu no Kyoujuu (Japan).nes

- MD5: e4087b8bce8fe0efd3ea7cd02e2ed343
- SHA1: ed374c7f0c409640481041ac3a74217d6f620e09
- SHA256: 2748f01f9dd4cd7912acb7a5a1afb178580e869c7a151efcfbc9ee3d4cdae08b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 7, 8x16K PRG, no CHR ROM. NMI $07FD, RESET $FE25, IRQ $FE4B.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $B843. Buttons in `$0A`, `$0B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
