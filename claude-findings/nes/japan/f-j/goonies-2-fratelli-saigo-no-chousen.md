# Goonies 2 - Fratelli Saigo no Chousen (J)

Goonies 2 - Fratelli Saigo no Chousen (Japan).nes

- MD5: 2cad59bad6950aef63c044045a3f5b37
- SHA1: 3e82d15d5a66b053e8139e2989c0a7d49937e37a
- SHA256: 5e4c732b6388e0aa6cec5bdb79bd8e4692771d7b0d252c836827b4878aa60fd1

## Secrets

### Self-test of the cartridge

1. Hold **A + B** while you switch the console on or press **Reset**.
2. After about 5 seconds the screen says GOONIES2 ONE for a moment. Then the game starts normally.

It is a factory test and changes nothing in the game.

Confirmed: tried in the emulator.

### Leftover

Other messages from the transceiver, for a button code on controller 2, are still in the game, but they cannot be reached.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C07C, RESET $C008, IRQ $C0C9.

Status: **read in the code; the self-test was run in MesenCE.**

Pad routine: bank 7 $D0E4. Buttons: `$04` new, `$06` held, `$05`/`$07` the same for controller 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 7 $CB24: A + B held after a reset. The game adds up all bytes of the ROM and compares the sum with the value at $CBC2.
- Bank 1 $9571: A + B + Down on controller 2 when the transceiver is used takes one of 16 messages at random (list at $95E2, 13 different ones). Controller 2 is read separately only when bit 2 of `$09` is set ($D11E). `$09` is loaded from $D3A7 by `$0E` ($D364), and that code runs only after START, when `$0E` is 0. That gives 1, and both controllers are joined into one.

The [American version](../../usa/f-j/goonies-ii-the.md) has the same self-test and the same leftover. Its list has only two different messages.
