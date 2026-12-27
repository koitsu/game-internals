# Gotcha! - The Sport! (U)

Gotcha! - The Sport! (USA).nes

- MD5: 3afa21be5032ffb73c846d7050ec6ad9
- SHA1: 4a2fd5ccbc49ca0797fe93812a0bcf11fb1215fa
- SHA256: 89e6da5377e35103a87909fb80ab7077a391f342795f198618112690126bd117

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $B48B, RESET $8000, IRQ $8000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9533, bank 0 $B32C. Buttons in `$63`, `$69`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
