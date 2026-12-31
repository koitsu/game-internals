# Spy vs Spy (J)

Spy vs Spy (Japan).nes

- MD5: 7786c3ee39adf0dce438480a158e650f
- SHA1: 465c5f4373a525f918b34adf8a2bc2737adb9c12
- SHA256: 36d280cbe89b4e4fd1cae5f9634f3366878a381a661a0d019d470637d4d5608c

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $8092, RESET $8000, IRQ $FEED.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $80E6. Buttons in `$09`, `$0A`, `$0B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.

The American version was read too and has no secret either (`usa/p-t/spy-vs-spy.md`).
