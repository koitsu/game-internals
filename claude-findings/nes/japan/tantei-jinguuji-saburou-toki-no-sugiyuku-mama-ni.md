# Tantei Jinguuji Saburou - Toki no Sugiyuku Mama ni (J)

Tantei Jinguuji Saburou - Toki no Sugiyuku Mama ni (Japan).nes

- MD5: 6a0a2a66193e798179586b926f721586
- SHA1: 2b6e71ff53425778d5893aefa1478db94c41afa3
- SHA256: 23f59c107d43361515a2e17d8ca91d8e37443e076a726d96b4bc8001d71c826d

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $D196, RESET $D004, IRQ $D1F0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D184. Buttons in `$4B`, `$12`, `$1A`, `$07`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
