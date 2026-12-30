# Ninjara Hoi! (J)

Ninjara Hoi! (Japan).nes

- MD5: a1a0e129f1c3574b072681a1d58d9221
- SHA1: 1278385c2bf1905062a5a08e46618b565baf3a89
- SHA256: a3b27a790e98aa22000242d93e08f9d22b03bb268672566ec37df5ef7affb2f3

## Secrets

### Erase the saved data

**Warning: this destroys the saved data on the cartridge.**

Hold exactly **Select + Start** on controller 1 while you switch the console on or press **Reset**.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 32x16K PRG, no CHR ROM. NMI $F280, RESET $FFB0, IRQ $F280.

Status: **from code.** Nothing was run.

Buttons: `$F0` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Erase

Bank 31 $C08B `lda $F0; cmp #$0C`: clears $6800-$6FFF.
