# Bio Miracle Bokutte Upa (J)

Bio Miracle Bokutte Upa (Japan).nes

- MD5: 265b565b598ef79e047326132a3e6930
- SHA1: e1c7d975e6964f9860b58d5d9530ed7e2a24b376
- SHA256: bb5a9ceaf6000c13a6ed8047cc57dea716db69cc3f7bc4f26816eec0886eae4a

## Secrets

### Stage select

1. On the title screen hold **A + Select + Up** on controller 1 and **B + Down** on controller 2.
2. The number 1-1 appears under EASY / NORMAL.
3. Each press of **A** raises it: 1-2, 1-3, 2-1 and so on. (**Select** changes between EASY and NORMAL.)
4. Press **Start**.

Confirmed: tried in the emulator. (Stage 2-2 was tried.)

## Technical details

Mapper 25, 8x16K PRG, 16x8K CHR. NMI $F606, RESET $F5A6, IRQ $F885.

Status: **from code, compared with the disk version, and run in MesenCE.**

Pad routine: the controllers are read at bank 6 $A269. Buttons in `$F5`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Bank 4 $8532: `$F7` = $A8 and `$F8` = $44 set `$1D` to 1. Bank 6 $A2EE: with `$1D` set, A raises the stage number `$22`, up to 20 and then back to 0. On the [disk](bio-miracle-bokutte-upa-fds.md) Select does this.

Seen in MesenCE (26 December 2026): 1-1 appeared, four presses of A gave 2-2, and the game began in WORLD 2-2.
