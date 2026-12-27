# Millipede - Kyodai Konchuu no Gyakushuu (J)

Millipede - Kyodai Konchuu no Gyakushuu (Japan).nes

- MD5: d9af87d289bd1210824e8e4bba933db3
- SHA1: e978ba5dc26a38dfcbc4d9301954717a888573f4
- SHA256: d54ca5f1b76587c54470e1390ba713db4eb912571ec2584c3438a31a0d612d18

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C7EB, RESET $C735, IRQ $FFF0.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $F08F. Buttons in `$74`, `$00`, `$0A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
