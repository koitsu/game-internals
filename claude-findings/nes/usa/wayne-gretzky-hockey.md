# Wayne Gretzky Hockey (U)

Wayne Gretzky Hockey (USA).nes

- MD5: f5ff87b114760efd819e4efc2221a890
- SHA1: 9a9efed5e3dae3461e9e10e0b79feaeb293ab927
- SHA256: 95ff315e7ad7cda22d7b2603181f3a29c80f17d686ebd4a1d1e0bfcbc144c470

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C10A, RESET $C000, IRQ $C378.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C701. Buttons in `$5C`, `$5E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $C06A: "RAND"
