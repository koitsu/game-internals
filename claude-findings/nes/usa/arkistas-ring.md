# Arkista's Ring (U)

Arkista's Ring (USA).nes

- MD5: ea41acaf9ca98678fd60944f57119c6d
- SHA1: e1bed1f943db9bf9de45e7f19c3935a321da6593
- SHA256: 5effdb67ed253c4d71ef4c0369b468d5fd4d4066554b856c68ba9596aba734ce

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

You have 10 continues. The number beside CONTINUE on the title screen goes down after each game over. When none are left, CONTINUE starts a new game.

## Technical details

Mapper 3 (CNROM), PRG 2x16K, CHR 4x8K. NMI $8057, RESET $8004, IRQ $80F2.

Status: **from code, not yet run.**

Pad routine $80D3 (in the NMI): held `$14`. Pad 1 only; $4017 is never read.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

All 12 places that read `$14` were checked. None compares input with a sequence, counts presses or
needs a special combination. There is no password, sound test or stage select.

### Input checks

- Title $8363: Up, Down or Select moves the cursor; A or Start confirms.
- Before a stage $859B-$85BE: Select opens the status screen, A or B skips the wait.
- Leaving the status screen $88D4-$88DD: any of A, B, Select, Start.
- $92C6 / $92CF: wait for A pressed / released.
- In play $93F6: the pad is copied to `$16`. A fires, directions move.
- In play $9417 -> $9C10: B or Start opens item selection. Left/Right choose, A uses, B or Start
  closes ($9C27-$9C80).

### Continue

A new game sets `$31` = 11 ($8533). Each game over lowers it and shows it beside CONTINUE
($BC4D, $8216), so there are 10 continues. CONTINUE is refused when none are left ($8523-$852C);
it then starts a new game. This is ordinary title menu behaviour, not a code.

### Reset

$BCE5 clears RAM, including the continue count. There is no Reset trick.
