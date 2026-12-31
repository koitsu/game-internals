# Mashou (J)

Mashou (Japan).nes

- MD5: 356f9b8ec08c84efd0d112fe2565ceee
- SHA1: 2f5cd17fe7895a88866058bc9e2989aef92bbab2
- SHA256: 60b5a4ec96cf76ed7dac75eff5881307ae6e8ab17651f6559a047fdda516fa67

## Secrets

### Test screens of the developers

This needs the Family BASIC keyboard.

1. Hold exactly **A + B** on controller 1 and one of these keys on the keyboard while you press **Reset**: **M** test picture, **C** colours, **S** sounds, **T** a timer during play, **L** check of the cartridge.
2. The test screens can only be left with **Reset**.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 34, 8x16K PRG, no CHR ROM. NMI $FD61, RESET $FCFA, IRQ $FCFA.

Status: **from code.** Nothing was run.

Buttons: `$0A` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Test menu

Bank 4 $8159 `lda $0A; cmp #$03`, key in `$1B`; timer $83FB; end loop $84F0. The names of the keys come from the usual layout of the keyboard.

The same code is in [Deadly Towers](../../usa/a-e/deadly-towers.md).
