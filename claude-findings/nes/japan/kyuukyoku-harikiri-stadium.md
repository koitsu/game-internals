# Kyuukyoku Harikiri Stadium (J)

Kyuukyoku Harikiri Stadium (Japan).nes

- MD5: 9ec9e0b9938998b719c9dab4a07d0785
- SHA1: 244968b87e56ea40794be4cafc53d73856adffb5
- SHA256: 02054ad883d7ae0879790d1f9d17233b69b713f186f44afbe7a36efd1b990ced

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 80, 8x16K PRG, 16x8K CHR. NMI $E4F3, RESET $F71C, IRQ $E5C5.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F22B. Buttons in `$06`, `$6E`, `$02`, `$00`, `$09`, `$12`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
