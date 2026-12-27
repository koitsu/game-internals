# Flappy (J)

Flappy (Japan).nes

- MD5: b00bf480be85fe2b252dd5afcd72685f
- SHA1: c48c63305afcd6c7bf3cf6868626767d9fcf7855
- SHA256: e46adc5b0157f6c117c0ce1e31ff052ca3f7cae0265cb4c959f487ea2a360f3b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8003, RESET $8007, IRQ $8006.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $A25B. Buttons in `$28`, `$27`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
