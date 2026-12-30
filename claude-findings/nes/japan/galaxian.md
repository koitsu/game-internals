# Galaxian (J)

Galaxian (Japan) (Rev 1).nes

- MD5: 0b47cd0cbdf22e48a26af892eb6b3912
- SHA1: c5194f07bb0960d12f6425fca23beb41982edd71
- SHA256: c1ea772558d1c03892b301562994f3987504a153be2ba7350a3a0f2e4490a5b2

Galaxian (Japan).nes

- MD5: a21f8b4f9153a035e78478684dfbb2fd
- SHA1: a5f7a67a40b7a0a47a48f2280938129a1335dcaa
- SHA256: 1188cedf84657769f19daef474d9a20e7c2d16f9c5c5998d5baab59f74f3613e

## Secrets

### Hidden music

The screen turns almost black and the game plays music instead of starting. To get out, switch the console off. There are two ways.

**Way 1:**

1. Switch the console on.
2. Press **Reset 45 times**. Do not switch off in between.
3. At the 45th Reset hold **A + B** on controller 2. If you do not, the count starts again from 0.

**Way 2:**

1. Switch the console on.
2. Press **Reset** exactly **10 times**.
3. Make noise into the microphone of controller 2, for example by blowing into it. How hard you must blow is not known.

Confirmed: both ways were tried in the emulator (the microphone was imitated). The game plays notes, but nobody has listened to the tune.

For other parts of the music, keep holding **A + B** on controller 2 and go on pressing Reset. The part changes at the 89th, 134th, 179th and 224th Reset. This is confirmed in the emulator from the notes that the game plays.

These steps work only with the first release. In the Rev 1 version the makers switched the secret off: the 45th or 10th Reset does nothing there. The other places where the game reads the buttons were looked at too; no button code was found.

## Technical details

Mapper 0. The header does not fit the size of the file (16400 bytes).

Status: **from code; both ways of the Reset secret were run in MesenCE.** Only the Reset part was read; other button codes were not looked for.

Pad routine: $E54D. Buttons in `$EF` (controller 1) and `$F1` (controller 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Correction: Rev 1 does not have the secret

The Rev 1 file still has the tests for 45 Resets with A+B ($FDCA) and for 10 Resets with noise ($F4B7). But at $FDDF it writes 0 to `$0101` where the first release writes 1 ($E23A). `$0101` is the switch for the music ($FDFD), and no other code sets it. So nothing happens.

### Buttons

All uses of `$EF`, `$F1` and `$4C` in the first release: Start and Select in the menu ($F676, $F76D), Start for pause ($E3A0, $E98E), the buttons for flying and firing ($E5A8, $EEC7, $EED6) and A + B in the Reset secret ($E232). There is no list of buttons and no other combination.

### Secret: hidden music, by pressing Reset 45 times or 10 times

The addresses in this section are those of `Galaxian (Japan).nes` (the 8K program is at $E000).

Way 1:
1. Power on, then press **Reset 45 times**. Do not switch off.
2. **A and B on controller 2** must be held down at the 45th Reset. If they are not, the count is thrown away and you start again from 0.

Way 2:
1. Power on, then press **Reset 10 times**.
2. **Make noise into the microphone** of controller 2 (blow into it).

Both ways set `$0101` to 1 and restart the game. From then on the normal game does not run: the screen interrupt goes to $FF0E instead.

What you get: **music on a nearly black screen**, instead of the game. The code at $FF0E reads the notes from the picture memory. The number of Resets chooses which part is read: up to 89, 90 to 134, 135 to 179, 180 to 224, and 225 or more. The way out seems to be switching off.

Seen in MesenCE (way 1): after 45 Resets with A+B held, `$0101` is 1, the screen is black apart from a few digits, and the game keeps writing notes to two sound channels. With 45 Resets and no buttons, or with 44 Resets and A+B, nothing happens. I checked the sound writes; I did not hear the tune.

Seen in MesenCE (way 2): after 10 Resets, changes of the microphone bit switch the music on. With 9 or 11 Resets, or without noise, nothing happens. The microphone was imitated by flipping bit 2 of `$4016`; how hard you must blow on a real console is not known.

How it works: the start-up code looks for the text `HARUHISA UDAGAWA` (at $E010, probably a programmer's name) in RAM at `$0105` ($E042). After power-on it is not there and `$0115` becomes 0. On a Reset it is there and `$0115` goes up by one ($E052). $E224 tests for exactly 45 and then for A+B in `$F1`. $E580 counts the changes of bit 2 of `$4016` (the microphone) in `$24`; from the fourth change on it tests for exactly 10 Resets.

### Version: first release

Mapper 0. The header does not fit the size of the file (16400 bytes).

It has the Reset secret described above.

The addresses above the version sections are those of `Galaxian (Japan) (Rev 1).nes`.

Seen in MesenCE (26 December 2026): the notes in the first 300 frames were compared, with A + B held from the 45th Reset on. 45, 70 and 88 Resets give the same notes; 89, 90 and 133 a second set; 135 a third, 180 a fourth and 225 a fifth. The counter `$0115` is one higher than the number of Resets by then, because the music itself starts with a restart.
