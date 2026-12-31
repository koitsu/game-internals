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

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 87, 2x16K PRG, 2x8K CHR. NMI $8059, RESET $8011, IRQ $80C7.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $822E. Buttons in `$05`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All uses of the button variables that were found are ordinary: menus, movement, pause or leaving a screen.
