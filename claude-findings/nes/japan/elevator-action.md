# Elevator Action (J)

Elevator Action (Japan) (Rev 1).nes

- MD5: 51f411c2a5ad0f27789c1906dea44e2d
- SHA1: 79440999a80f1a04814ac34847e676e684092920
- SHA256: d66e498d89c722f77d7a959c020a2c5e7868138f6b64630a9ca1df2108343e9d

Elevator Action (Japan).nes

- MD5: 354cd6da640ef47a3d7fa0bf404a0d09
- SHA1: d6823cada35047a4028e75be834f9e256aff3cfe
- SHA256: 5bbaab837086f602f26c3b80a69122e8b2ce332ab20341c182f7e14d296f9202

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8081, RESET $8000, IRQ $8000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $81FA. Buttons in `$96`, `$0300`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8081, RESET $8000, IRQ $8000.

Scanned in the same way. Buttons in `$0300`, `$96`. The addresses can be different from the first ROM.

The addresses above the version sections are those of `Elevator Action (Japan) (Rev 1).nes`.
