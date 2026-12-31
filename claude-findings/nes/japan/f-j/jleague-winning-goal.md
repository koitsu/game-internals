# J.League Winning Goal (J)

J.League Winning Goal (Japan).nes

- MD5: edd1146e2bf768c531689af7068a2f21
- SHA1: 8dad51abb5a15fb2a64fd11af4d8a4f4c51ed0e4
- SHA256: 2ca40e4fdda6eaa5dad7c7082b8414600946ec1e98111ec847dc56f684f29872

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C103, RESET $FFD0, IRQ $C106.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C675. Buttons in `$00`, `$01`, `$02`, `$03`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The odd loop only fades colours. Buttons: `$04` with an index for the player.
