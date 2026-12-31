# Ice Hockey (U)

Ice Hockey (USA).nes

- MD5: f8673e834286bc4c4d08fa6a8517896e
- SHA1: 3f732edbabdcc06dbb15e246c4438e6e53e90ac4
- SHA256: 060bc325ea401c65df3fcaa4ffd1f28b5b643b66099f3f8053c440258e61b1a8

## Secrets

Both secrets need **two controllers**. You can use both in the same game.

### No goalkeepers

1. On the title screen hold **A + B** on both controllers.
2. Press **Start** on controller 1. Both goals are now empty.

Confirmed: tried in the emulator.

### The puck hardly slows down

1. On the menu after the title screen (the choice of teams) hold **A + B** on both controllers.
2. Press **Start** on controller 1.

The puck slides much further and loses no speed when it bounces.

Confirmed in the emulator: the game accepts the code. What it does to the puck comes from reading the game's code and matches a description that the user found.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $805A, RESET $8000.

Status: **from code; both codes were run in MesenCE. Both effects match a description that the user found.**

Pad routine: $82F9. `$0F` controller 1, `$10` controller 2; held or new, depending on `$14`.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

Both secrets need **two controllers** and use the same test, $853C: controller 1 is exactly A+B+Start and controller 2
is exactly A+B.

### Secret 1: no goalkeepers

**On the title screen hold A+B on both controllers, then press Start on controller 1.** The goalkeepers are gone.

$8532 raises `$058F`. The routine that handles the goalkeepers, $A9E7, then returns at once.

Seen in MesenCE: with the code both goals are empty. Without it there is a goalkeeper in each.

### Secret 2: the puck is not slowed down by friction

**On the menu after the title screen (the team selection) hold A+B on both controllers, then press Start on controller 1.**

$8807 raises `$0590`.

- $8B97: what the puck loses in speed each frame (`$04AC`/`$04AB`, taken off at $C6B7) is set to 8. Normally it is 153 to 257, depending on the menu (table
  $DC7D).
- $C993: the puck also loses no speed when it bounces off something.

You can use both secrets in the same game. Seen in MesenCE: both counters are raised, and the normal friction value is 153 ($99). I did not measure the puck's
speed on the ice with the second code.

### Reset

RESET recognises a warm start by a signature in `$0100`-`$0103`. No button check, no Reset counter. A test branch at
RESET depends on the ROM byte $FFE0 and is never taken in this version.
