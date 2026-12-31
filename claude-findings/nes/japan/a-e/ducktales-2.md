# DuckTales 2 (J)

DuckTales 2 (Japan).nes

- MD5: 61a3abb2c86a475261a646b7391ed129
- SHA1: c322566929904ff1fbafdd19b64dae0a28c8297e
- SHA256: 8ab01dd9987f55793bd6e00edf757be4a54b7acf84755ccc7538ec22293db62c

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C651, RESET $C088, IRQ $C088.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: read by the usual routine; see the American version. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All button uses that were found are ordinary. Leftover, the same as in the [American version](../../usa/a-e/duck-tales-2.md): a stage skip with controller 2 ($C298) and slow motion with Select ($C059). Both need `$D8`, which is never set.
