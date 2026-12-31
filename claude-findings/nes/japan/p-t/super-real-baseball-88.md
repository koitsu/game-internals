# Super Real Baseball '88 (J)

Super Real Baseball '88 (Japan).nes

- MD5: ec8b7bbed9baa4d48e5e1e663267c871
- SHA1: 8f33bd1d582c0fd07c4b76b36c272186a8d118fe
- SHA256: 8ea837034ee5a3ce8e0f49f27356603b87757ed7d44ccc1eca5ec3835ab1364b

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C01E, RESET $FF80, IRQ $FFFF.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C54E. Buttons in `$2D`, `$30`, `$2F`, `$2E`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
