# Mystery Quest (U)

Mystery Quest (USA).nes

- MD5: ef707ad0ba8901e2093673ea97247897
- SHA1: d7e41625f21a3c8e7f5abb00624bfbec68438519
- SHA256: 3ba23afd22ccf651fe4b374aacf7c3441e19890a57e5edd07712be0b47bb66db

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8103, RESET $8000, IRQ $8102.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $839C, bank 0 $889C. Buttons in `$66`, `$60`, `$68`, `$12`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
