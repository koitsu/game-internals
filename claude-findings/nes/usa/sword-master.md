# Sword Master (U)

Sword Master (USA).nes

- MD5: 28a3862845c33c970cbd9acab48aee66
- SHA1: 64639b5affc1ee0d940c6b9bf833d2432c3ef5a1
- SHA256: 04c6e6214c5457f07b8a99b00bac59e21322c60db221bf587c4bc32e7489c95b

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E100, RESET $E000, IRQ $E175.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E3C4. Buttons in `$73`, `$72`, `$6E`, `$6F`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
