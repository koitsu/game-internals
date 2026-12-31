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

None found. A script looked at all button checks of the game, and the unusual places that it pointed out were read in the code. Nothing was tried in the emulator. A secret that is hidden in another way could still have been missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C086, RESET $C000, IRQ $C000.

Status: **the unusual places were read in the code, the rest was only scanned automatically; no secret found.** Nothing was run.

Pad routine: the controllers are read at bank 0 $C276, bank 0 $D01C. Buttons in `$00`, `$16`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The list of all tests of the button variables was looked through and nothing odd was seen. What each of them does in the game was not looked up. They are menus, starting and pausing.

### Version: Rev 1

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C086, RESET $C000, IRQ $C000.

The scan gives the same result as for the first ROM.

The addresses above the version sections are those of `Wild Gunman (Japan, USA) (En).nes`.
