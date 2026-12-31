# Valkyrie no Bouken - Toki no Kagi Densetsu (J)

Valkyrie no Bouken - Toki no Kagi Densetsu (Japan).nes

- MD5: 414830dda0377f1e1d9dac3017e438d4
- SHA1: 4374adefaa1d96597b26f9af6a9f39f4f09bc75c
- SHA256: ebc7d8a42e374c77770165cca941baaa5cf18933140a516c787e08adba323789

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 206, 2x16K PRG, 4x8K CHR. NMI $FBF5, RESET $FD5E, IRQ $FD5E.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 1 $FCF3, bank 1 $FE88. Buttons in `$26`, `$24`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The counting at bank 1 $E944 is the choice of the next thing that you carry.
