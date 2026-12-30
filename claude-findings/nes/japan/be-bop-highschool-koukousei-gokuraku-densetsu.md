# Be-Bop-Highschool - Koukousei Gokuraku Densetsu (J)

Be-Bop-Highschool - Koukousei Gokuraku Densetsu (Japan).nes

- MD5: d868b94084160470e3e265906b05477f
- SHA1: 68373685e2facefc23c5622ed3b7957b8d8c6500
- SHA256: 00d2d3411024ce4e05f3d2a3e67a5b6fcecb738eaa49a8fe7e47087451974cf5

## Secrets

### Another tune at the end

1. Lose the game.
2. When the last screen with the text has been drawn, you have two seconds. Press **A, B, Down, Up, Down, Up** on controller 1.
3. Another piece of music plays. Then any button starts the game again, as usual.

It gives you no help in the game.

Confirmed: tried in the emulator. The code is accepted; that the music changes comes from reading the code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C0F7, RESET $FFD0, IRQ $C15B.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $C1EC. `$82`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### A short code during one scene

In one place the game waits about two seconds and looks for **A, B, Down, Up, Down, Up** (bank 7 $EF6E, table $EF91). If you enter it in time, `$02C3` is set to 1.
Its only use is at $E787-$E793: another value goes into `$7007`, and one step (clearing `$21`) is left out. From code only I cannot say which scene this is or what you see.

### Read again in the code (26 December 2026)

The scene: $EF6E is called only at $EE74, in the screen that $E747 builds. $E747 is the last entry of the table of scenes at $E2F0, and it ends with `jmp $C098` = Reset. So it is the **last screen of a game**. `$71C8` is the part of the story that you reached: $EE6C calls the code only when it is lower than $E745[`$71B5`] = 9 or 8; from that number on another picture is used ($E81A). So the code counts when you lose, not after the real ending.

Timing: $EF6E lasts $78 = 120 frames. A new press (`$82`, held and compared with the last frame) that is wrong sets the place back to the beginning, and the wrong button itself is not counted as the first one.

Effect: `$02C3` = 1. `$7007` (number of the music) gets 9 instead of 3 ($E79E), and $E24B is skipped, which would write 0 to `$21`.

To test: lose; when the text has appeared (the program is in $EF75) enter the code; `$02C3` = 1.

Seen in MesenCE (26 December 2026): the last screen was opened by hand (every entry of the scene table at $E2B9 changed to $E747). At $EF6E the picture with the words んがっ was on the screen, before the names of the staff. The six buttons: `$02C3` = 1. With a wrong last button it stayed 0. The other tune itself was not listened to.
