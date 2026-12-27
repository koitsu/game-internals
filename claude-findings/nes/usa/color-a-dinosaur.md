# Color a Dinosaur (U)

Color a Dinosaur (USA).nes

- MD5: a6759d568244e9ab9f4ebaf6f416fdd8
- SHA1: a1c3f84cc36ac70b222b18b4ec59e66ea60ec60d
- SHA256: 1e3501dc875189b8a6cc8d1adae6a7d321ba39a287497d92cf022ebf325574c6

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C161, RESET $C000, IRQ $C15F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C1C3. Buttons in `$02`, `$01`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
