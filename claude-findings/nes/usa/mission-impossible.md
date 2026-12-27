# Mission - Impossible (U)

Mission - Impossible (USA).nes

- MD5: 924a83d19a3866e41f9e51bf681c374c
- SHA1: 0b20f78e6ffaaedf54af72bd82071863c47ce8dc
- SHA256: 92b441d70ad56a40bf377d9903a5ae3c1190046c5f666279104af57b4d23adf3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FE91, RESET $FE39, IRQ $03E0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FFBB. Buttons in `$0A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
