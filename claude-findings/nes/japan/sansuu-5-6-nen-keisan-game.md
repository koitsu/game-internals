# Sansuu 5 & 6 Nen - Keisan Game (J)

Sansuu 5 & 6 Nen - Keisan Game (Japan).nes

- MD5: 736fc9d73e9b93254a193993730d1523
- SHA1: b12ce30d521003d8c8e57476964defb33fb3fbf1
- SHA256: b6481582ea86f24e8a10112367a89c60e23d83c799e6c3d1c179c02a9bdde000

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $88C5, RESET $8000, IRQ $8054.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8B8B. Buttons in `$6F`, `$70`, `$06`, `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
