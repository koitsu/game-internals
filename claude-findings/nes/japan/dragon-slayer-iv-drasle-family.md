# Dragon Slayer IV - Drasle Family (J)

Dragon Slayer IV - Drasle Family (Japan).nes

- MD5: 17cba0a4d3c56aa1a4500883980feee0
- SHA1: 0562a93c783ce624e3b41605112a2b5db911c041
- SHA256: 93eb0f901d4b3d66061c0ee9cae97b58e7a664b9ef6383f20acf264c5495e4f9

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 206, 8x16K PRG, 8x8K CHR. NMI $D1FE, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CC4E. Buttons in `$20`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
