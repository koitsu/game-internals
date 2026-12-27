# Fisher-Price - Perfect Fit (U)

Fisher-Price - Perfect Fit (USA).nes

- MD5: cd77c06a572a5f2f51c4d4b3fefd87ba
- SHA1: ce42274aa7835a2ed72874a844d122e621c0c045
- SHA256: 247f6ab1ae276b0ab38d5b10d7c2437046eb939a6631be4bac4588c96e36c4a3

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $AC89, RESET $9100, IRQ $AC8C.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $ABBD. Buttons in `$0309`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
