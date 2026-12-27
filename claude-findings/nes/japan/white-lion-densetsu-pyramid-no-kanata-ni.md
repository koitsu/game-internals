# White Lion Densetsu - Pyramid no Kanata ni (J)

White Lion Densetsu - Pyramid no Kanata ni (Japan).nes

- MD5: 8e948535197f5b517c11edbecc320ce2
- SHA1: 83b293601812c61c749db347c02edff6f6ae38e4
- SHA256: eb835cf2466839d947566893bd223b0819de084a5fea997c52e48664399d8f0c

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $EE69, RESET $ED80, IRQ $F70C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F7CF. Buttons in `$F5`, `$1C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
