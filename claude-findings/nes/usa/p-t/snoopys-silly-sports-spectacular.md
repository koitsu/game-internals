# Snoopy's Silly Sports Spectacular! (U)

Snoopy's Silly Sports Spectacular! (USA).nes

- MD5: 0c5f61b252f5cd026f8ff2ac619295f4
- SHA1: 087147fcf8873544ea62131243fb838e0b9928d0
- SHA256: 70fc39c1a2c6a24ec39733f087f363777a9868f46ad63caf6f6bf0fd4f769b57

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E8E9, RESET $E800, IRQ $F219.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 1 $B353, bank 7 $F253. Buttons in `$1C`, `$F5`, `$1D`, `$10`, `$11`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The comparison that the script found belongs to the fading of the colours, not to a name.
