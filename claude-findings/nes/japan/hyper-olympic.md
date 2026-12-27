# Hyper Olympic (J)

Hyper Olympic (Japan) (Genteiban!).nes

- MD5: 428195a37efb210bf6268c209113dc2f
- SHA1: ae226cdfe00b969bcbf9fce8299e1a33ccd18f2e
- SHA256: ccaadd061c7ea81e37d068a55f783463874550ab3fdd72b6d13a207aa9fc7bbd

Hyper Olympic (Japan).nes

- MD5: 10f0220a5c12e8c01ada54d618732e5c
- SHA1: f880d23d1b55e7cecf8018fb74c03575197b32fd
- SHA256: 0ee58aa657b70e1a0fb936af3c5d167b252c5635c858bf3cddc9984855735fd7

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 87, 2x16K PRG, 2x8K CHR. NMI $8059, RESET $8011, IRQ $80C7.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $822E. Buttons in `$05`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: first release

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C058, RESET $C010, IRQ $C0B2.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Hyper Olympic (Japan) (Genteiban!).nes`.
