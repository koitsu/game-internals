# Golgo 13 - Daiisshou - Kamigami no Tasogare (J)

Golgo 13 - Daiisshou - Kamigami no Tasogare (Japan).nes

- MD5: 381d71d5ae9f5da6d48b8836a810952f
- SHA1: 40f3232a261d5706ce83900b56d372ede41a1c0b
- SHA256: e4ecead80d93509c5593380f9d62ba4906c82e26c702f0ab8636b6033b52c8b3

## Secrets

### Choose the act (two controllers)

1. Wait for the fourth picture of the opening, **Golgo 13's eyes** (about 42 seconds after switching on), and press **Start** there. The title screen opens.
2. On controller 2 hold **A + B + Up + Left**.
3. On controller 1 hold **A + B + Up** and press **Start**. Keep everything held on both controllers.
4. A number appears. **Up** and **Down** on controller 1 change it, **A** starts there.

Confirmed: tried in the emulator. (32 was tried.)

### Something with the microphone

On one long screen (about four minutes) the game counts how often you make noise into the microphone of controller 2. At the end it shows a line of text if you did it at least 20 times. Which screen this is, and what the text says, is not known yet. In the American version this part is switched off.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C081, RESET $C000, IRQ $C081.

Status: **from code, compared with the American version, and run in MesenCE.**

Pad routine: the controllers are read at bank 1 $811B, bank 7 $C2F9. Buttons in `$010B`, `$08`, `$71`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Pad routine details and the act numbers: see the [American version](../../usa/f-j/golgo-13-top-secret-episode.md). The check is at the same place, bank 7 $FD7E: `$012A` = 3, controller 1 $1B, controller 2 $53.

Microphone: bank 1 $8101 counts changes of bit 2 of $4016 in `$0552` (up to 200) on every second frame. $83D8 sets the time `$0550`/`$0551` to $34/$34. When it runs out, $8084 calls $85BB: with `$0552` at 20 or more it prepares a number and text pointer $92AB. The American version calls an empty routine there. The code does not run during the opening (counted in the emulator).

Seen in MesenCE (26 December 2026): act select: number 32 shown, and A began at another place.
