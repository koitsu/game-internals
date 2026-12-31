# Hyokkori Hyoutan-jima - Nazo no Kaizokusen (J)

Hyokkori Hyoutan-jima - Nazo no Kaizokusen (Japan).nes

- MD5: b735cf3b1ac5f34e7392ceef8bb4ce41
- SHA1: 5554ba4fa4ff10dfd3116172f6d1cf07eb73d64e
- SHA256: 78aaace92d3ffc334d19c959ea9fdd385105df82f42ebdd7469b710939e7ef07

## Secrets

### Sound test on the password screen

On the password screen (あいことば) press **A**: the game plays a sound. The first two letters of the password that stands there decide which one. **B** stops it.

Not tried yet: this comes from reading the game's code.

### Passwords

These four words are in the game; they start it at a later chapter: a blank and then うしはあかいよ, きんのねじはなし, らいおんがんばる, はらはらどきどき.

Not tried yet: this comes from reading the game's code. They are probably the ordinary passwords that the game gives you.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E0E5, RESET $FFD8, IRQ $C0C0.

Status: **read in the code.** Nothing was run.

Pad routine: the controllers are read at bank 7 $E73F. Buttons in `$26`, `$28`, `$05EA`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 7 $D585: A plays the sound (first letter and 0F) x 10 + second letter - 48, B stops it.
- The four words are at $D63C, 8 letters each. They set `$81` to 16, 2D, 46 or 5E.
