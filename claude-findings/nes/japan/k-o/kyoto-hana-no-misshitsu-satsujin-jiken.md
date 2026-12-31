# Kyoto Hana no Misshitsu Satsujin Jiken (J)

Kyoto Hana no Misshitsu Satsujin Jiken (Japan).nes

- MD5: 043a089faa9280e64b4d1e020caf326b
- SHA1: 5a4e9b6457339223cd3956e218f59a9fef77436b
- SHA256: 161a77407905ca22a5e53db56641436f4bc1d2376417c6bdb1d5aaaf7098988c

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C100, RESET $E100, IRQ $E791.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E2CC. Buttons in `$00`, `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

7:$CC81 moves through a list with Right and Left; 7:$F23A copies text until a mark.
