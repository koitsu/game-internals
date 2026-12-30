# Mindseeker (J)

Mindseeker (Japan).nes

- MD5: 346a0b847a7ace70a7f443198ab7abfa
- SHA1: 9701830b9827b7fccaa7888452c27fdea43b38ed
- SHA256: 877719708a73026ecc4c801be740e1464c3dd9202af8aa0186fbb1ceb219202b

## Secrets

### Extra scenes near the end

1. While the title comes in, hold **Select** and tap **Up**, so that the game counts exactly ten presses. It looks only about every fifth picture, so press slowly.
2. By the code you then see extra pictures with music late in the game. What they show is not known.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $F800, RESET $E000, IRQ $E000.

Status: **from code.** Nothing was run.

Buttons: Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Extra scenes

Bank 0 $8058 `cmp #$28; inc $67`; $87EB `lda $67; cmp #$0A; jsr $AC0A`.
