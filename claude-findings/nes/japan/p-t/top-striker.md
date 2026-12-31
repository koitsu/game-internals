# Top Striker (J)

Top Striker (Japan).nes

- MD5: 7164825f9d5fc16d6a3e37406f197a3f
- SHA1: 856576ba262f86c41a3256356019968820ddfb52
- SHA256: de698d6d06344830063166968de47e1afe2b6f2a78e92c12779e695b86315639

## Secrets

### Developer menu that cannot be opened

The makers' own menu is still in the game: a page with a table of characters, a test of the sounds and pictures, and a shortcut to the board game map. **No button opens it.** The part of the program that would switch it on is never used.

It was seen in the emulator only by changing the game itself in one place. When it is on, the title menu looks the same, but its lines lead to the test pages. In the sound and picture test:

| Button | Effect |
|---|---|
| Right / Left | number +1 / -1 |
| Up / Down | number +16 / -16 |
| A | play |
| B | stop |
| Start | leave |

No secret that a player can use was found.

## Technical details

Mapper 210, 8x16K PRG, 16x8K CHR. NMI $E343, RESET $E2C2, IRQ $E2C2.

Status: **read in the code; the leftover menu was run in MesenCE with one byte changed.**

Pad routine: bank 7 `$E1A9`. `$18` held, `$1A` newly pressed, controller 1 first. Each button also has its own variables: new / held in `$30`/`$31` Right, `$32`/`$33` Left, `$34`/`$35` Down, `$36`/`$37` Up, `$38`/`$39` Start, `$3A`/`$3B` Select, `$3C`/`$3D` B, `$3E`/`$3F` A; `$40`-`$4F` for controller 2.

### Code

- `$043E` is the switch. The title menu (bank 7, `$E4D1`) takes its next mode from the table at `$E4DF` (03 04 05 06) when it is 0, and from `$E4F6` (33 31 10 FF) when it is not. The mode goes to `$043F`.
- `$82FC` in bank 5 (it runs at `$A2FC`) writes 0 to `$043E`. The next routine, `$8304` (`$A304`), writes 1. Nothing in the ROM calls it or holds its address.
- Mode 31 is the sound and picture test: `$9A32`-`$9B51` in bank 5 (it runs at `$BA32`).

### Emulator notes

The byte at PRG offset 142FD (the 00 of `lda #$00` at `$82FC`) was changed to 01 in the emulator's memory. 1st line: mode 33, the table of characters. Training line: the board game map with its menu.
Password line: mode 31. Last line: the title again.
