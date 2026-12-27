# Garry Kitchen's Battletank (U)

Garry Kitchen's Battletank (USA).nes

- MD5: 40de94d9e9d0c858209a6d8cf8a5bf1b
- SHA1: df5ce82ba2679283eede334e52c28e7f20bf1d63
- SHA256: 51f1667829fb374422716b6bd04eac487d083a4b0b7038d52c55c75bf4f837c8

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $E00B, RESET $8000, IRQ $F567.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $BEB6. Buttons in `$49`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
