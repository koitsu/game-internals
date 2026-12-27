# Championship Bowling (J)

Championship Bowling (Japan).nes

- MD5: 2ebf4cde26e17846e5f2ea27e4496d33
- SHA1: 43498009d63b9ff0d75aa20a91e79c9dc7a5e1bf
- SHA256: 94a7f8b4a55fd4e63c64ae5cbf9c7e10e4ef252f11f4eb18d44a210240c9166a

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $F260, RESET $F22A, IRQ $F22A.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 1 $F83A. Buttons in `$17`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
