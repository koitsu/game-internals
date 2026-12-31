# Sanrio Cup - Pon Pon Volley (J)

Sanrio Cup - Pon Pon Volley (Japan).nes

- MD5: bbdf6fc57ed85b8a98914c0a533f5b39
- SHA1: 453fe0333be229778102b069e5862089d4e1ffae
- SHA256: 641f60ef0ffe1c47a614ac33622fa45ed5f94cb8a2df28bf7d634a377913891b

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $9340, RESET $8000, IRQ $939B.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $BAF5. Buttons in `$0434`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
