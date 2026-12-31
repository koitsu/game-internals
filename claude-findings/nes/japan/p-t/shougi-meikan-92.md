# Shougi Meikan '92 (J)

Shougi Meikan '92 (Japan).nes

- MD5: b4abfbaa6c145fefe9350f131279c016
- SHA1: 52ddddea64a9d27214ccaafda330075a97244074
- SHA256: 7f9bdeeffb4dd176390bb84fb353e3ac041987d6224a66825a9201307bcc2217

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 16x16K PRG, no CHR ROM. NMI $A100, RESET $E100, IRQ $A21D.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 14 $A4A2. Buttons in `$00`, `$18`, `$01`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up.
