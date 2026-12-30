# Nantettatte!! Baseball (J)

Nantettatte!! Baseball (Japan).nes

- MD5: d7fe1e20d275457bf870f1fee8f648a9
- SHA1: ad35f54ed6345fa0c503af4cb991bc76613661fe
- SHA256: 6ccf1215cc91bc78b3b174a2cd4da411cfde86378cb3a03795518f02efbaab29

## Secrets

### Names of the makers

1. On the title screen press **Up, Down, Left, Right, Up, Down, Left, Right, B, B, B, A**.
2. A page headed STAFF appears. After it the game starts again.

After a wrong button start the code again.

Confirmed: tried in the emulator.

## Technical details

Mapper 68, 8x16K PRG, 16x8K CHR. NMI $CE79, RESET $D1C5, IRQ $CE96.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $D03F. `$A7`, `$A8`; new `$A9`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: the names of the makers

On the title screen press **Up, Down, Left, Right, Up, Down, Left, Right, B, B, B, A** (bank 5 $93E9, table $9419). A page headed **STAFF** appears ($AE94), and after it the game starts again from the beginning.
One wrong button starts the code over.

Seen in MesenCE (26 December 2026): the code opens the STAFF page. It was entered once PUSH START was showing, about 900 frames after switching on.
