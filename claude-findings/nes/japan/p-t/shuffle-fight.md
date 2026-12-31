# Shuffle Fight (J)

Shuffle Fight (Japan).nes

- MD5: d508799719262a54a039aa1431f036da
- SHA1: b7217fd5d570afec12d3e46855537444c98935b1
- SHA256: 87e16063915733886138ea57ddc49b810ce8d3233f0d657a84daff9d7d30dba4

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 16x16K PRG, no CHR ROM. NMI $CD0F, RESET $FD0E, IRQ $D65F.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

The controllers are read at bank 15 `$C2AB`: `$1E` new, `$1F` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
