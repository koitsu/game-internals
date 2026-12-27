# Musashi no Bouken (J)

Musashi no Bouken (Japan).nes

- MD5: 661c3ab77d5e8445f950976c6ad6be48
- SHA1: e0cd904fa7cad0f93c9086f5c1dd4914b8a386b2
- SHA256: 191fa411d3d653a22fa04903e96a1e3e99c54af051faed123e6086bbc80ddf91

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $74D0, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 3 $BCD3. Buttons in `$6B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
