# Baseball Simulator 1.000 (U)

Baseball Simulator 1.000 (USA).nes

- MD5: 8cfe109d9ca1ce97a5775876f54d5e5f
- SHA1: 15ee062b35ae4bf8135616341c9347b4942d9687
- SHA256: 9a7968574b765065279806507a98575f865d0011792293588a0f7791f6736f54

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F098, RESET $E600, IRQ $F087.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $F9D6. Buttons in `$0130`, `$0131`, `$32`, `$33`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 7 $D3A4: "  ULTRA BASE"
