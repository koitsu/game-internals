# Super Black Onyx (J)

Super Black Onyx (Japan).nes

- MD5: d4374dd100c815fd17044de91748ba25
- SHA1: 0fb01f3a70886c868b1c0f7fdcefc28bd29e7a30
- SHA256: 74614b33a702f6ccf1beece1118bdd52d501980d109edefdf5d6bacf17cfa0ad

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C004, RESET $C000, IRQ $C003.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 15 $FFD5. Buttons in `$37`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The comparison at bank 5 $9335 updates bytes on the screen. The places where the main bank reads the controller ($FFBD, called ten times) are single tests of a button.
