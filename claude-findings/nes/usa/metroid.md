# Metroid (U)

Metroid (USA).nes

- MD5: 397d10e475266ad28144a5fa6ec3c466
- SHA1: 2080059bea4563ffff7535e6c0a0f3bc2f34b194
- SHA256: 88ad02b0b53012712f3c773a62073847551cec191aeda5d3ec19b22b594640eb

## Secrets

### The strongest start

Your energy fills up at once, you have every item and every beam, and the missiles never run out.

1. On the password screen enter:

   **NARPAS SWORD0 000000 000000**

2. Start the game.

Confirmed in the emulator: the password works and the energy is refilled. The items and missiles come from reading the game's code.

### Give up and get your password

1. Press **Start** to pause.
2. Hold **Up + A** on **controller 2**.
3. The game ends at once and shows your password.

It does not work during the escape at the end.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, CHR RAM. NMI $C0D9, RESET $FFB0, IRQ $FFB0.

Status: **from code; the password and giving up with controller 2 were run in MesenCE.**

Pad routine: $C215. `$14` / `$15` controllers 1 and 2 held, `$12` / `$13` new, `$16` / `$17` with repeat.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: password NARPASSWORD00000

Enter **NARPAS SWORD0 0000** and any 8 characters after it; zeros will do.

This is the only password the game knows by name. Bank 0 $8DE3 compares the first 16 characters with the list at $8E07. If they match, the checksum is skipped and
`$69B2` is set. From then on, during play, $C931 does this on every frame:

| Address | Value | Meaning |
|---|---|---|
| `$0107` | 3 | energy is filled up again at once, so Samus cannot be killed by normal hits |
| `$6878` | $FF | she has every item and every beam |
| `$6879` | 5 | missiles never run out |

The new-game routine at $8083 clears `$69B2`.

Seen in MesenCE: with eight zeros at the end the password is accepted, the game starts and `$0107` is 3.

### Secret: give up without dying

**Press Start to pause, then hold Up + A on controller 2.** The game ends at once and shows the password.

$C9B1 runs only while the game is paused. It needs exactly those two buttons among Up and A, and it does nothing while the escape timer is running (`$010B` must be $FF).

Seen in MesenCE: the game goes straight to the PASS WORD screen.

### Passwords

24 characters. Except for the one above, everything is decided by the checksum at $8E21. Real words can therefore also be valid by chance, but the code
does not list any.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| bank 0 $8006, $90D7 | Start, Select | title, start or continue |
| bank 0 $914A to $9245 | D-pad, A, B, Start | enter the password |
| bank 0 $9394 | Start | leave the password display |
| bank 0 $9A39 | Start | after the ending: play again and keep the items |
| $C11B | Start | pause |
| $DB1C | Select | beam or missiles |
| $CC36 to $D1EE | all | play |

$C80F stores A and B in `$F0` when a game starts, but nothing uses it.

### Reset

No button is read there.
