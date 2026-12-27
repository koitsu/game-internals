# NFL (U)

NFL (USA).nes

- MD5: 08b5cc84b7979c3edcc36b9cada93e21
- SHA1: 4b45596d4234a2828de3450955b6367fca349e84
- SHA256: a99244815c733dd1847e3245e313f80489e548ec3124c2ee6d1731b5923822f5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C177, RESET $C001, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 5 $9949, bank 6 $B683. Buttons in `$00`, `$A7`, `$B7`, `$01`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
