# Daikoukai Jidai (J)

Daikoukai Jidai (Japan).nes

- MD5: 7520f16bf80a58cab28f1c6aadfa9c57
- SHA1: 30ed5fe0b37043da75e9b7b52c8a824dda57e7cb
- SHA256: 75a518f0499c75c3843f5b32e67e6509090ba225818e90d15bf2a429d82f48e1

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 5, 32x16K PRG, 16x8K CHR. NMI $F64C, RESET $F500, IRQ $FF3E.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 31 $FA06. Buttons in `$9C`, `$9D`, `$9E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
