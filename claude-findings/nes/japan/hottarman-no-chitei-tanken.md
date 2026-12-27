# Hottarman no Chitei Tanken (J)

Hottarman no Chitei Tanken (Japan).nes

- MD5: 657d0313ae5218113db44af91472ffa2
- SHA1: b3d596f67fcea410514b10c66946315e9d5e3934
- SHA256: 447648befd348469bcc0a0055f6a9b9070cd784770c816cbb7f9db78d90b314a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8070, RESET $8004, IRQ $807F.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $9417. Buttons in `$15`, `$14`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
