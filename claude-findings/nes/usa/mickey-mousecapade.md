# Mickey Mousecapade (U)

Mickey Mousecapade (USA).nes

- MD5: d634a9b11b464bc2a6c452baf5a57f3e
- SHA1: c37aa6acfcd64eb51e93e77881babc8c06779bee
- SHA256: 9fd557ada52750339c10c47347bb8a2d460efa1a4fd724ae08707275808883c5

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8003, RESET $8000, IRQ $8078.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $804F. Buttons in `$57`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
