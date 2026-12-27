# Motor City Patrol (U)

Motor City Patrol (USA).nes

- MD5: cd9acd3fb1be07ddc6a4c812833654f7
- SHA1: 64d7639f7c443d1c3b72e07f5f1b63f84e1ad319
- SHA256: c597b29b689256e5cdfb5ef9f393100a7bbca532e272d6b42740998a7d9e4a1b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

The game's text contains the words SECRET. They may belong to an ordinary menu; no button code that leads to them was found.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FF21, RESET $FFAD, IRQ $FFAD.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C1DC. Buttons in `$98`, `$65`, `$97`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SECRET. They can be part of an ordinary menu; no button code that leads to them was found.
