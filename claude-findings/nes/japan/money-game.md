# The Money Game (J)

Money Game, The (Japan).nes

- MD5: 10472e36965b6e08d401ed60c6d7f9c4
- SHA1: 26f61f9e116738124bc49400dd643673a2b07ac9
- SHA256: f5b11fc474b8dd9e6751b6c4e73a9a65769e43b395620982cea1f19e54208f1f

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 155, 8x16K PRG, 4x8K CHR. NMI $FF00, RESET $C000, IRQ $FFC0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F551. Buttons in `$00`, `$01`, `$F5`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
