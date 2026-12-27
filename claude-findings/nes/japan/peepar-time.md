# Peepar Time (J)

Peepar Time (Japan).nes

- MD5: 9e3fae30370ad0c93d9613393fceb17e
- SHA1: 37f4be04d885c4483ba202d73306ac5c2dcc3498
- SHA256: 4b340e02d00016f80d8da6b101fd4dd87c8caf3f52caa184fce8e902c3326e08

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 2x8K CHR. NMI $8082, RESET $8000, IRQ $8081.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $98FC. Buttons in `$62`, `$E5`, `$09`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
