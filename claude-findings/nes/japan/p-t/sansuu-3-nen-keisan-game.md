# Sansuu 3 Nen - Keisan Game (J)

Sansuu 3 Nen - Keisan Game (Japan).nes

- MD5: c445c214796045ad0953fc6de530d48f
- SHA1: 41f39803504e53349a0e52e46f343365f840a276
- SHA256: a730b723bf33bb797a66fb2acabd657d399422150ce98f8b4c4f52d91f1ae6e6

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $8755, RESET $8000, IRQ $805E.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $8A0E. Buttons in `$6D`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
