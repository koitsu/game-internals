# Little Mermaid - Ningyo Hime (J)

Little Mermaid - Ningyo Hime (Japan).nes

- MD5: 37f953efe66f3853e6cff65338bb4394
- SHA1: b80684d223289bdc9920a0b5b13c577215fd14f7
- SHA256: c964567bba155dc199c77fd76ca72838c2ce998c6e7e7e17426f3044a2cc9c7c

## Secrets

### No damage

1. On the title screen hold exactly **A + B + Right** on controller 2.
2. Press **Start** on controller 1.
3. A menu appears: NORMAL and NO DAMAGE. Choose with **Left** and **Right**, and press **Start**.

The menu and the choice are confirmed in the emulator. That hits really do nothing afterwards was not tested.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C000, RESET $FEC0, IRQ $C000.

Status: **read in the code; tried in MesenCE.**

`$14` new, `$17` held on controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Bank 7 $F3A7: with Start new in `$14`, `$17` is compared with $C1; if it is equal, the menu at bank 6 $AC00 follows. The choice is in `$BB` (1 = NO DAMAGE).

The American and the Japanese version have the same code at different addresses.

### Test notes

Seen in both versions: the menu, and `$BB` = 1 after choosing NO DAMAGE.
