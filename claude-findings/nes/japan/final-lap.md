# Final Lap (J)

Final Lap (Japan).nes

- MD5: 159938394cf49d7159ddc8fdd0d3e8be
- SHA1: fbc5e206484de679baa9621043af3e778ad28e9e
- SHA256: 3041ee41b5639f2178c0726dc0a0721c1ce3524dd949901e932052f548bb57f2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $F000, RESET $FF00, IRQ $0670.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F451. Buttons in `$0F`, `$8B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $FE19: "final lap"
