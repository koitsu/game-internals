# Top Striker (J)

Top Striker (Japan).nes

- MD5: 7164825f9d5fc16d6a3e37406f197a3f
- SHA1: 856576ba262f86c41a3256356019968820ddfb52
- SHA256: de698d6d06344830063166968de47e1afe2b6f2a78e92c12779e695b86315639

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 210, 8x16K PRG, 16x8K CHR. NMI $E343, RESET $E2C2, IRQ $E2C2.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E1BA. Buttons in `$00`, `$30`, `$40`, `$41`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
