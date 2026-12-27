# J.League Winning Goal (J)

J.League Winning Goal (Japan).nes

- MD5: edd1146e2bf768c531689af7068a2f21
- SHA1: 8dad51abb5a15fb2a64fd11af4d8a4f4c51ed0e4
- SHA256: 2ca40e4fdda6eaa5dad7c7082b8414600946ec1e98111ec847dc56f684f29872

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C103, RESET $FFD0, IRQ $C106.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $C675. Buttons in `$00`, `$01`, `$02`, `$03`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
