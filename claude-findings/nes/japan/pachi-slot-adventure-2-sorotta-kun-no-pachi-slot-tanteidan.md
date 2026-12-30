# Pachi-Slot Adventure 2 - Sorotta-kun no Pachi-Slot Tanteidan (J)

Pachi-Slot Adventure 2 - Sorotta-kun no Pachi-Slot Tanteidan (Japan).nes

- MD5: 14169912676797c788aaa7125bf5dc36
- SHA1: 102a967a6689b8a86e6e14199b429219f39c21d9
- SHA256: aa4379cd572f46b3fcada56a270f86e355245ea68a8dd2e5e9933672e3af8a07

## Secrets

### Win a bonus whenever you like

At the slot machine hold exactly **A** or exactly **B** and start the reels with **Down**. By the code you get a bonus, one kind with A and the other with B. It does not work while a bonus is running.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C003, RESET $FFD0, IRQ $C0BB.

Status: **from code.** Nothing was run.

Buttons: `$2E` held, `$2D` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Bonus

Bank 4 $8033 (also $821B, $83EA, $8644) `lda $2E; cmp #$21` gives `$4E` = 3, `cmp #$22` gives `$4E` = 2. Which of them is the big bonus is not known.

### Leftover

A sound test at bank 2 $8508, no caller found.
