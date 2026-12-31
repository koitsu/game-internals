# Space Invaders (J)

Space Invaders (Japan).nes

- MD5: 3855a49039c032fcde060deaf789a600
- SHA1: 5f37a5dcac8724a12ec4d1eed3c395db98ebac7b
- SHA256: 8a85878dd6bd24627c052edaf236f0ac4ae830a485c4e6aca2e53debd173c1f6

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $83B1, RESET $8000, IRQ $843C.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C640. Buttons in `$F2`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. Start and Select on the title choose and start the game (`$C2D1`-`$C2E5`), and Start pauses (`$C43D`).
