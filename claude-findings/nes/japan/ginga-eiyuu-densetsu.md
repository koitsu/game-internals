# Ginga Eiyuu Densetsu (J)

Ginga Eiyuu Densetsu (Japan).nes

- MD5: d53dc94a88e0162a9efb3b0fdaca7537
- SHA1: 9f99e2a1edff7b9ee71ffa9335043614c52abe7a
- SHA256: 37fa4c0db9fbfabcf95b18120585ff5f36b27722efc5ab0c237324dbdcc3297f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E8E9, RESET $E800, IRQ $F153.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F18D. Buttons in `$F5`, `$1C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
