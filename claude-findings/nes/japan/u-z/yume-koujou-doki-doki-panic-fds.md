# Yume Koujou Doki Doki Panic (J) (disk)

Yume Koujou Doki Doki Panic (Japan) (DV 1).fds

- MD5: 8bbb37133ffbc3189bef2625665956e0
- SHA1: 6f227b22c1fff3b8dd9cb20ed6dfa3e4cffb91c8
- SHA256: 937894f56890d4c90d63037b656b9aede82f913c8eb1411511b6f7d52594192a

Yume Koujou Doki Doki Panic (Japan) (DV 2).fds

- MD5: dde8a651a7a57d58f1a0e6ad576f99c5
- SHA1: 138c6821ce826efd26c04c015ca6a1463ce21d87
- SHA256: f65cc381bbf79e2034d1a67dd2cd4484df4a6622c292f69067f0c85ae1017bae

## Secrets

### Look at me

For this you need controller 2 of a real Famicom, which has a microphone.

During play, hold **A** on **controller 2** and make noise in the **microphone**. For about one second your character turns the head and looks straight at you. It does not work while you carry something.

Confirmed: tried in the emulator with the first of the four characters (the boy).

## Technical details

Status: **read in the code; confirmed in MesenCE.**

Buttons: `$F5` / `$F6` new, `$F7` / `$F8` held (controller 1 / 2). Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- File 2 $8912: when `$04FE` is 0 and bit 7 of `$F8` (A on controller 2) is set, bit 2 of $4016 is read up to 40 times. If there is noise, `$04FE` = 40 (64 frames).
- $8930: `$04FE` counts down. If `$9C` = 0 (nothing in the hands) and `$C7` is less than 3, the two sprites at `$0220` / `$0224` get the tile number at $ADA3 ($B0) and move by the number at $890B + `$8F` (the character).

In [Super Mario Bros. 2](../../usa/p-t/super-mario-bros-2.md), the American game made from this one, the microphone does not exist.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): version DV 1, chapter 1-1. With A held on controller 2 and noise, $892A ran, `$04FE` went from $40 down, and the head was drawn from the front. With noise but without A nothing changed. The same code is in DV 2, which was not run.
