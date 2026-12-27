# Tantei Jinguuji Saburou - Yokohamakou Renzoku Satsujin Jiken (J)

Tantei Jinguuji Saburou - Yokohamakou Renzoku Satsujin Jiken (Japan).nes

- MD5: f1169746eebb5d228b3ad1c4eaa3acef
- SHA1: 0fb2d1c2a355a3a14876fb4bca477934a565bd6b
- SHA256: cff1844d53e99afcd717bd3075635941098a44d605d0290fe7a30864030a0083

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C1A6, RESET $FF80, IRQ $C1CA.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C0C2. Buttons in `$18`, `$1E`, `$00`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
