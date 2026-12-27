# F-1 Sensation (J)

F-1 Sensation (Japan) (En).nes

- MD5: 4d72edcb705859c45d6699d6a76ceaa3
- SHA1: fd3f581e9be6d53449366566b13f48d41b7139c5
- SHA256: cdd591beadb564911486a1b64f5167d3563321a59bb211e119ee234788f18cb2

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FB99, RESET $FA95, IRQ $00E3.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 7 $D304. Buttons in `$0C`, `$0D`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
