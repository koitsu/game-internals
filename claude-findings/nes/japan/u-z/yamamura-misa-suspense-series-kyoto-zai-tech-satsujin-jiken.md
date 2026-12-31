# Yamamura Misa Suspense Series - Kyoto Zai-Tech Satsujin Jiken (J)

Yamamura Misa Suspense Series - Kyoto Zai-Tech Satsujin Jiken (Japan).nes

- MD5: e0dfb6ed19bb6d1550ec1401325c4478
- SHA1: 68606734aee022b1bfd3de3610f0fca565233724
- SHA256: d40ed0cff41ab65d29881e491a4f3ae1a6ad87824f66996dfbe31e680e3efbf1

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $E000, IRQ $FFA6.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E1EE. Buttons in `$36`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
