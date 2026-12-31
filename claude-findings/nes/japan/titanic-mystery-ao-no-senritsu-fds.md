# Titanic Mystery - Ao no Senritsu (J) (disk)

Titanic Mystery - Ao no Senritsu (Japan).fds

- MD5: 089d20e91e17a0c9c1871cad1a7bb0f4
- SHA1: 716786692cf9cba9c5b02745025d648237571c43
- SHA256: 7d934ef9cc8f4504e6d32412e94d571c22547b3b00e38ec6694b1c645a93bc8c

## Secrets

### Test mode

Hold exactly **A + B + Select + Start** on controller 1 and exactly **A + B** on controller 2 while a new game begins. By the code a number is then shown (probably that of the place where you are), and a few checks are skipped.

Not tried yet: this comes from reading the game's code.

## Technical details

Status: **read in the code.** Nothing was run.

`$11` new, `$12`/`$13` held on controllers 1 and 2. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code (file 8)

$77C4: `$12` = $F0 and `$13` = $C0 set bit 7 of `$10`.

- $903E: with it `$0602` is written as a decimal number.
- $748B: the check for `$0601` = 5 is skipped.
- $8A02: jumps past the check of `$06E9`,x and `$A2`,x.

What the player sees was not checked.
