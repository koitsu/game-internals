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

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 15 $D0E0. Buttons in `$27`, `$23`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: birds

Same as in the American version. Bank 13 $81F1: `lda 23; and #01; sta 0420`. `$23` has the held buttons; bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80. The star routine $8358 draws birds when `$0420` is not 0.

STAGE SELECT is a line of the continue menu.

To test: watch `$0420` = 1.

Seen in MesenCE (26 December 2026): with A held `$0420` = 1 and brown birds flew over the screen of AIRMAN; without A `$0420` = 0 and there were stars.

### Read again (31 December 2026)

The tests of `$27` (new) and `$23` (held) are ordinary: menus, password screen, d-pad, jump, shots. The pad routine also reads controller 2 into `$24` and `$28`, but no test of them was found. Two routines in bank 11 ($8B36, $8CF6, enemies or bosses) react in the very frame in which you press B, whether a shot is in the air or not.

The password (bank 13 $A3E3) is calculated: the 20 dots give `$02` and `$03`, and together they must fill all eight bits. There is no list of special passwords.
