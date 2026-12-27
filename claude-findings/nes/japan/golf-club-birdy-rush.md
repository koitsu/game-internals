# Golf Club - Birdy Rush (J)

Golf Club - Birdy Rush (Japan).nes

- MD5: afe1fc7a7a5a871403c28574a2d192b3
- SHA1: c9c909f1f5974d8d21d172d7629817009b2fd284
- SHA256: b9e1afa7894fc01659c51cf4672330b9dc2246a9a85933349f8be7c1a8ec38b3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C116, RESET $FFB0, IRQ $C15A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D5FE. Buttons in `$27`, `$26`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
