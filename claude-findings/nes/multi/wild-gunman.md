# Wild Gunman (Japan, USA)

Wild Gunman (Japan, USA) (En).nes

- MD5: ed2ba36582ee7e98b1f8948e3ecf5211
- SHA1: 04372173766b7195f92fd0c5fb8f6f87547fbedb
- SHA256: 463c3c3b5b0e5e5cfcf970f92df28b5ca3581f7033e3e9401c249a460197314e

Wild Gunman (World) (Rev 1).nes

- MD5: d09e81a0f9258fb21d9a5de9085f02bc
- SHA1: 667ddd3958f540896f633cb93264b62ba516c5ea
- SHA256: 631379e13a43e326b3681244ea5bd09a764b481e7b3735b701c9ede32cde3277

## Secrets

None found, but the game was only checked by a script; nobody read its code in depth and nothing was tried in the emulator. The script saw only ordinary controls. There may still be a secret that it missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C086, RESET $C000, IRQ $C000.

Status: **scanned automatically, not read in depth.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C276, bank 0 $D01C. Buttons in `$00`, `$16`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Version: Rev 1

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C086, RESET $C000, IRQ $C000.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Wild Gunman (Japan, USA) (En).nes`.
