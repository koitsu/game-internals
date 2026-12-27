# Dragon Quest (J)

Dragon Quest (Japan).nes

- MD5: 6890874f55ecc9c1d58c0e91aa87042d
- SHA1: 5b7c80c3404b93523577521927f7c99ab4a7ad57
- SHA256: f3973016ecc113ec89b8b20f49072a2ff677d6b581920683d9c72acc4b667a3e

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $AB18, RESET $C77F, IRQ $F2BB.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $B8DE. Buttons in `$47`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
