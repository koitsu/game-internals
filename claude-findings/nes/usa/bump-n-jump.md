# Bump 'n' Jump (U)

Bump 'n' Jump (USA).nes

- MD5: bfa1a5409bbbbd41cd9bff2018da0341
- SHA1: 9f9f6377ca6f15f21b8560ff3f80d32ed7640f92
- SHA256: 40e45122fc9ecbda7e94a18c3b4ff6b5022675220872bbc6f02107ec842ce6a6

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $81F9, RESET $8000, IRQ $8000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $811C. Buttons in `$17`, `$1D`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
