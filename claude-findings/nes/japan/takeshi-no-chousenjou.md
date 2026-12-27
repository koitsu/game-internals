# Takeshi no Chousenjou (J)

Takeshi no Chousenjou (Japan).nes

- MD5: 985bd941ff509e724daba62c966032c8
- SHA1: 39feaebb6bbbedb4011d9cd6baccd40bfae4bfa3
- SHA256: ce3b7b0528d098bf0873f8c3f89699845c5b3abb3b442faf6a68cc3191120d45

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C056, RESET $FC4F, IRQ $FFEA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C0C8, bank 7 $C22B. Buttons in `$00`, `$01`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
