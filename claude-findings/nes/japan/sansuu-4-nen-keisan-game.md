# Sansuu 4 Nen - Keisan Game (J)

Sansuu 4 Nen - Keisan Game (Japan).nes

- MD5: 9a97842a91620fe64d2207c47e10c4fc
- SHA1: ef4ff85488424a3d5e45a7014c8af2cfb3ff13e3
- SHA256: 6dd77fbd4023d3367d48650330733267458370a31fa193c8c72f5968653ab9ca

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $D776, RESET $8000, IRQ $8062.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $DA35. Buttons in `$59`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
