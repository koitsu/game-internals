# Tao (J)

Tao (Japan).nes

- MD5: b2fc73e72e98ff8cd652664e7830c6f8
- SHA1: da3caf6b8a2747ad5d0cafdceee734fcf2e4f2bd
- SHA256: 48d4f2267558b64fb7d9fcc6ee125a16222bdc207cc7b8090a30359c7677884c

## Secrets

No secret was found. The places where the game looks at the buttons were read by hand. On the title, Select changes between start and continue, and Start begins.

Nothing was tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C000, RESET $FFD9, IRQ $FFD9.

Status: **read in the code; no secret found.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The names and passwords, if the game has any, were not read for special words. Nothing was run.

Pad routine: bank 7 $CA1F. Buttons in `$0328` (held) and `$032A` (new); controller 2 in `$0329`, which nothing uses.

### Buttons, read by hand

Correction: the button variables are known now. The controllers are read at bank 7 $CA1F: `$0328`/`$0329`, new presses `$032A`. The microphone of controller 2 is also read (it sets the Select bit of controller 2, $CA4D), but nothing uses it. Title: bank 7 $C240-$C341.
