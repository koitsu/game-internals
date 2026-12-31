# Tenka no Goikenban - Mito Koumon (J)

Tenka no Goikenban - Mito Koumon (Japan).nes

- MD5: 7be4c5ae193d686448c075fe5b7c6af8
- SHA1: 1494548ea526fe07b4423f3c5952b3bb3fc6f5ae
- SHA256: 23e7a9317f3ca6ab5de26972c6d96e8c4e26539ae888320ab3368316a08d3d99

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

The program still contains two test functions of the makers. They are switched off in the game itself, so no button can start them.

## Technical details

Mapper 89, 8x16K PRG, 16x8K CHR. NMI $C1E0, RESET $C12A, IRQ $FFDF.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D921. Buttons in `$00`, `$01`, `$3C`, `$3E`, `$02`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

7:$CC24 and 7:$CC36 are test functions of the makers. They work only with the bits that are set in the ROM byte $FFD0, and this byte is 00, so no button can start them. One adds 1 to `$C3` (0 to 6) and restarts at that number ($CC73), the other (Down) sets nine bytes from `$04E0` on to 5.
