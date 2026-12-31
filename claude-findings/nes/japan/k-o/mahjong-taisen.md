# Mahjong Taisen (J)

Mahjong Taisen (Japan).nes

- MD5: f89b470045ba41b081386a6442113a67
- SHA1: 00d7177a7fcffc70f6284773ec2bddb0e4c13718
- SHA256: 39e1957049b6b1b14364a8b70ccf35f7fdfbb0cff774206260c8076ddb38f0ab

## Secrets

### Sound test

1. Hold exactly **B + Select + Down** while you switch the console on or press **Reset**. The screen stays black.
2. **Down** plays the next sound, **Up** the one before. **Select** goes to the title.

Confirmed in the emulator: the number of the sound goes up and down.

### Clear the records

Choose the first line of the main menu with **A** or **Start** while exactly **B + Start + Right** are held. By the code this clears the records.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $E002, RESET $E743, IRQ $E16C.

Status: **from code; checked in MesenCE on 2026-12-26.**

Buttons: `$48` new, `$4A` held, `$4D` controller 2 held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Sound test

$E919 `lda $4A; cmp #$26`, then bank 3 $AEB4; number `$A9`. Left / Right play the fixed sounds $7B / $7C.

Seen in MesenCE (2026-12-26): `$A9` 0, 1, 2 with Down and 1 with Up.

### Records

$CB83, `cmp #$8A`, then $C4E9 clears `$6673`-`$6696`. A + B + Right on controller 2 ($CBCE `cmp #$83`) skips the opening scenes of this mode.
