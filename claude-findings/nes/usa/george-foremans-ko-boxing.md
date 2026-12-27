# George Foreman's KO Boxing (U)

George Foreman's KO Boxing (USA).nes

- MD5: 45aeaff4328691e6746bfcecda9ca7d7
- SHA1: caabea509aa313c6d0ce93bfe6ad71cfcb6e83bf
- SHA256: 5a8666297bf79aae138ec3b85a4f26a285d8d017104fc7b39ea0c98dd6bcc650

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 32x8K CHR. NMI $E24A, RESET $E336, IRQ $E222.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 2 $ABF0, bank 7 $FDDB. Buttons in `$00`, `$01`, `$32`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
