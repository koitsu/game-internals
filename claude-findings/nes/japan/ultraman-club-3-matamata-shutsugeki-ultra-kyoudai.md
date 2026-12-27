# Ultraman Club 3 - Matamata Shutsugeki!! Ultra Kyoudai (J)

Ultraman Club 3 - Matamata Shutsugeki!! Ultra Kyoudai (Japan).nes

- MD5: 25cd707a6cf845bb4d2df34b2cca6254
- SHA1: 9e62b53b1f4d15c9e5be9751f057d862ecd34001
- SHA256: 7477c3e014094269a50b5477012461ab6b932dacbee087031a1e4764e70291af

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $C096, RESET $FF88, IRQ $C0FF.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C205. Buttons in `$02`, `$03`, `$05D7`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
