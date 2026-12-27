# Super Glove Ball (U)

Super Glove Ball (USA).nes

- MD5: 285f65c75a7f64b7d491b0cec6105b79
- SHA1: 86aca188a53bf973308446a7b636de773bcd66ce
- SHA256: 926682b20626821324b3521d403b23e4bd1f48b1d65a11758be1297fd8d5db9a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $FE03, RESET $C032, IRQ $F791.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DC74, bank 7 $DD03. Buttons in `$2B`, `$2A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $E052: "RARE"
