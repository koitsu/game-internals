# Xevious (J) (disk)

Xevious (Japan) (Disk Writer).fds

- MD5: 2dcbacb387c70c18ed393cbd2808203a
- SHA1: 44182e95b92ab32c4649e53e8a211b3bf9b7870a
- SHA256: a0c0caadb4dad2b9351492fc7d5b0bfe274e2efb9701414a852ef160ee2b274e

## Secrets

### Hidden settings, with invincibility

Everything here is done on **controller 2**, on the title screen.

1. Hold **A** the whole time. (**B** works too.)
2. Press **Right** 9 times, **Up** 2 times, **Left** 2 times and **Down** 9 times. After a wrong press start again.
3. Eight digits, all 0, appear at the top. Let go of A.
4. **Left** and **Right** choose a digit, **A** or **B** changes it between 0 and 1.
5. Press **Reset**. The game only takes over the settings then. Do not switch the console off; that forgets them.

What the digits do, from the left:

- **Digit 1**: 1 = nothing can hurt you.
- **Digits 7 and 8**: lives. 00 = 3, 01 = 1, 10 = 2, 11 = 5.
- **Digits 2 to 4** (probably the points for a bonus ship) and **5 and 6** (probably how hard the game is) were not worked out.

Confirmed: the digits appeared in the emulator. That the settings survive Reset in the disk version comes from reading the code and is less certain.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$06` held, `$09` new; controller 2 `$0A` held, `$0D` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

The list of presses is at file address $DF64, compared at $DD14; `$ED` counts, and `$E8` = 0 when it is done. Editor: $B937, value in `$63`, cursor `$64`. At the start $DC3F spreads `$63`: digit 1 to `$EE` (0 = the hit flag `$3B` is cleared all the time), digits 7 and 8 to `$5F`, 2 to 4 to `$53`-`$56`, 5 and 6 to `$40`/`$66`.

Seen in MesenCE: the digits appeared.
