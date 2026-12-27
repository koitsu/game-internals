# Rollergames (U)

Rollergames (USA).nes

- MD5: ef5af7db2992f45cc7fc917e8146b74a
- SHA1: e6b16bba46b9315dcc0a0810da6e0462b219c52f
- SHA256: 099986c26910a80494e2bc1f9c102e4320983368a5684e75b0fa94dcc85d6582

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $F3E5, RESET $F32F, IRQ $F27C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $FA4B. Buttons in `$0370`, `$046C`, `$02`, `$04`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
