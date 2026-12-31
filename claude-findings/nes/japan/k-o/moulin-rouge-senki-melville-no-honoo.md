# Moulin Rouge Senki - Melville no Honoo (J)

Moulin Rouge Senki - Melville no Honoo (Japan).nes

- MD5: 11ffd31de89848f14998fa362ac1f581
- SHA1: 045d479752f989c8bbbd7517a30614bb00ed0aaf
- SHA256: e9a1beebb185344234703fd5476356121d2a6983b916398965e2ad637eace6ee

## Secrets

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FDDA, RESET $FDF3, IRQ $FC8E.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F147. Buttons in `$02`, `$00`, `$03`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

"RAM part test" at bank 7 $D215 is the mark of the save RAM, kept three times.
