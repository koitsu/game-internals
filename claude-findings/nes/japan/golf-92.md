# The Golf '92 (J)

Golf '92, The (Japan).nes

- MD5: 0d0f84d45140c510bfcab11f65990496
- SHA1: f6939513e5109b6b9da380055307e470a1f13db1
- SHA256: 445b090b16a7c8d4fe89cf8216ff7eaf4b66471b7f2503a2384d9151796470a0

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C05C, RESET $FFD0, IRQ $C0A5.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D577. Buttons in `$30`, `$82`, `$08`, `$09`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
