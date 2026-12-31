# Peepar Time (J)

Peepar Time (Japan).nes

- MD5: 9e3fae30370ad0c93d9613393fceb17e
- SHA1: 37f4be04d885c4483ba202d73306ac5c2dcc3498
- SHA256: 4b340e02d00016f80d8da6b101fd4dd87c8caf3f52caa184fce8e902c3326e08

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $8082, RESET $8000, IRQ $8081.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $98FC. Buttons in `$62`, `$E5`, `$09`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. `$62` and `$E5`, which the script calls buttons, also keep the direction of a figure.
