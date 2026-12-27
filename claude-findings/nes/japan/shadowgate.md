# Shadowgate (J)

Shadowgate (Japan).nes

- MD5: 714536f0d0fd13b00e1752880e5d792a
- SHA1: d81dfa2c75fa57eb8785d1f9c803f39bff84491b
- SHA256: 3129ab7450dd7900a1edbc0b907dfdd17739a83f7fe853931511f877806f0965

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $ECA3, RESET $E800, IRQ $EB49.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EB83. Buttons in `$1C`, `$F5`, `$1D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
