# Zoids - Chuuou Tairiku no Tatakai (J)

Zoids - Chuuou Tairiku no Tatakai (Japan) (Rev 1).nes

- MD5: a68fdf4910ce689ab358004834b2fa6c
- SHA1: 7bfec9158e1e45bb343d01cdcd211998d075b903
- SHA256: 141e75aa110476695745c516b8b7c4040b270c4ff10557f98d5a5f4cc01080a0

Zoids - Chuuou Tairiku no Tatakai (Japan).nes

- MD5: 0cb6d8a926e84f20290851974585e46a
- SHA1: 781d44ebdee0b2428f2bbd8c1e52c609efca1fba
- SHA256: 2bc33775d37ba4c83fbd9eedc6747972b0f43da196a43c35f767d7e669dd8f18

## Secrets

### Major Turner

Type the name **たーなー**. The game greets you as a major: the president is waiting for Major Turner. You start much stronger than with another name.

Confirmed: tried in the emulator. The emulator showed the higher numbers after the name; with another name they were 0.

### The name じょー

The game also looks for the name **じょー**. It then sets one number to 5, but nothing in the game ever looks at this number. The greeting and the start are the same as with an ordinary name. It is probably a leftover.

Confirmed: tried in the emulator, up to the first fight. The name was written into the memory there.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C079, RESET $C008, IRQ $61E3.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 7 $C23F. Buttons in `$4E`, `$36`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 7 $C9D3 compares the name (`$CF`) with 33 56 38 56 7F at $C7D3 (たーなー). Then `$F1` = FF.
- $F5F2: when `$F1` is not 0, `$EC` and `$C3` = 07, `$F6` = 18, `$C1` = 0F, `$B7` and `$B8` = 1F (all hex), and the text at bank 2 $9E78 is shown (たーなーしょうさ, だいとうりょうも おまちかねです).
- $C9E8: 60 54 56 7F at $C7D8 (じょー) sets `$F2` = 5. No instruction reads `$F2`, in both versions.

### Seen in MesenCE

たーなー was typed with the buttons: `$EC` = 07, `$C3` = 07, `$F6` = 18, `$C1` = 0F, `$B7` = `$B8` = 1F. With たゃ all were 0. This was Rev 1.

Seen in MesenCE (31 December 2026): Rev 1, with じょー written to `$CF` at $C9E6: $C9F2 ran, the text was じょー さん よくおいでになりました, as with the name 0. `$F2` was not read once from there to the first fight.
