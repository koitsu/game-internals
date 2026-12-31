# Mashin Eiyuuden Wataru Gaiden (J)

Mashin Eiyuuden Wataru Gaiden (Japan).nes

- MD5: 8feccfd599e87dcbeac878ae65b7816b
- SHA1: 7284a87e3c8145ed8bdfaf9850996afa09deb037
- SHA256: aaa4e2d6acc6c81f7af74b0a02c673cd2291b8726152b6035b70945748b4652b

## Secrets

None found. The places where the game uses the buttons were read in its code. Nothing was tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $FFD0, IRQ $C006.

Status: **the button checks were read in the code; no secret found.** Nothing was run.

Buttons: `$AF`-`$B2` raw, `$0328` held, `$032C` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

The two comparisons with `$6801` (bank 14 $BDAB, bank 15 $D886) look for marks in the saved game that the game itself writes. All other tests are single buttons in menus and play.
