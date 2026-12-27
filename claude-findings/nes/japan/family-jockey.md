# Family Jockey (J)

Family Jockey (Japan).nes

- MD5: cdfc533f3e89e6c5a0df4602ca55147e
- SHA1: 049ec27ab3250bad619d0bd401ae9b8eaff23467
- SHA256: dfc15e2b835f2acfd555a7c1bb88d9f7350666dc8273b8207fe153e67215c93a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 2x16K PRG, 4x8K CHR. NMI $EC42, RESET $EB59, IRQ $EB59.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $ED73, bank 1 $FE68. Buttons in `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
