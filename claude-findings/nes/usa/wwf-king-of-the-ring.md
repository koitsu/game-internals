# WWF King of the Ring (U)

WWF King of the Ring (USA).nes

- MD5: 1fdadd937e37c3e5f3a6c141b467cb77
- SHA1: 416c18e775172a76487393c8f7b0f3786596e104
- SHA256: 240c6c64bedef903ba8ebb85807f5b6bb1f06cc759b47999390a32650adb28c3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $FDD3, RESET $FDEF, IRQ $FF63.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E449. Buttons in `$90`, `$B1`, `$0202`, `$0203`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
