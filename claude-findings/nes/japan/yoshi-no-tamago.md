# Yoshi no Tamago (J)

Yoshi no Tamago (Japan).nes

- MD5: be9213c0f737aefeab9d41fb4fa2a547
- SHA1: b359987ad511b7fd37c75afd9d7446b359234a39
- SHA256: 193a62f1da8f974e340dbe01fb95125c09a428fe3a0649a27d7692129886d4a6

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $E0FD, RESET $FFDA, IRQ $E1C8.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $DBB5. Buttons in `$0249`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
