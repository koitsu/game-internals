# Dragon Ball - Daimaou Fukkatsu (J)

Dragon Ball - Daimaou Fukkatsu (Japan).nes

- MD5: 98a8d5fd527dc9a851d5e43220c8b94a
- SHA1: ff9a24473dcccd96d9f8ad38e3004e674b8c87c9
- SHA256: f516ac16a90968aaef77858b6c38911ce15ec3620c2e8d15af53c91bfb2872af

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 16, 8x16K PRG, 16x8K CHR. NMI $C37A, RESET $C200, IRQ $C408.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C8F5, bank 7 $C977. Buttons in `$3F`, `$3E`, `$40`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
