# Rockman 2 - Dr. Wily no Nazo (J)

Rockman 2 - Dr. Wily no Nazo (Japan).nes

- MD5: 4c992bbddcc0702e531eb8c9dad78e53
- SHA1: 883ccf8256558b783bd3ac85492f9001cfdaa54d
- SHA256: c6742f79d0665e12a2687bed8a32118e77a7320c9e6c152ca6cbe2471768918f

## Secrets

### Birds instead of stars

When you choose a boss, he lands on a screen full of stars. You can turn the stars into flapping birds.

1. On the stage select screen move to a boss.
2. Hold **A**, press **Start** and keep holding **A** until the boss has landed.

Confirmed: tried in the emulator.

STAGE SELECT is a line of the ordinary menu after game over, not a secret.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $CFED, RESET $FFE0, IRQ $FFE0.

Status: **from code, not yet run.** The parts at the end were read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 15 $D0E0. Buttons in `$27`, `$23`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret button code found

Correction: this was the result of the script only. A secret was found later by reading the code; see the end of this file.

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: STAGE SELECT. They can be part of an ordinary menu; no button code that leads to them was found.

### Secret: birds

Same as in the American version. Bank 13 $81F1: `lda 23; and #01; sta 0420`. `$23` has the held buttons; bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80. The star routine $8358 draws birds when `$0420` is not 0.

STAGE SELECT is a line of the continue menu.

To test: watch `$0420` = 1.

Seen in MesenCE (26 December 2026): with A held `$0420` = 1 and brown birds flew over the screen of AIRMAN; without A `$0420` = 0 and there were stars.
