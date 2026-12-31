# Dragon Ninja (J)

Dragon Ninja (Japan).nes

- MD5: 202a0006482d916c38782a23684adde5
- SHA1: 6e1a3ef4109ea423d5dfb20a21c223513a84f309
- SHA256: 2180d05535f3a7896c066851166fb0ee4cb2d72065857185c8ecfae6be47a8b7

Dragon Ninja (Japan) (Rev 1).nes

- MD5: 07905c2bfe6a133360f2315df3fecd8f
- SHA1: 6338ada9e132b1384dda7e47aacdce26faa194f3
- SHA256: 3e33797b9caa782920bdf56facfb01268dcb3d90eab30f88e0bea8459bfe1bf4

## Secrets

All three codes are entered on **controller 2**. They are the same in both versions of the game. In the American version, [Bad Dudes](../../usa/a-e/bad-dudes.md), **A** and **B** are the other way round.

### 64 lives

1. On the title screen press **A, B, Down, Up, Down, Up** on controller 2.

Confirmed: tried in the emulator.

### Double attack power

1. On the title screen press **Up, Up, Down, Down, Left, Right, Left, Right, B, A** on controller 2.

Confirmed in the emulator: the code is accepted. From the code only: your hits then count double.

### Sound test

1. Finish the game and wait for the last screen, **THE END**. Press nothing on controller 1, because **A** or **Start** there goes back to the title.
2. Press **Right, Left, Down, Up, B, B, A** on controller 2. Nothing changes on the screen.
3. Now use controller 1: **A** plays the next of six tunes. **B** stops the sound test, and THE END waits again.

Confirmed: tried in the emulator. (The ending was started by hand; the tunes were not listened to.)

### Leftover

A stage select of the developers is still in the game, but it cannot be opened.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $FFBD, RESET $FF30, IRQ $FFF2.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C4CE. `$0225`/`$0226` new, `$0221`/`$0222` held.
Bits: B=80 A=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01. A and B are swapped compared with most games.

This is the Japanese version of Bad Dudes.

All three codes are entered on **controller 2** (lists in bank 3 at $8ABF, $8AC6 and $8ACE; checked at $AA73).

### Secret: 64 lives

**Title: A, B, Down, Up, Down, Up.** `$0106` becomes $40.

### Secret: double attack power

**Title: Up, Up, Down, Down, Left, Right, Left, Right, B, A.**

### Secret: sound test

**Last screen of the game: Right, Left, Down, Up, B, B, A** on controller 2. On controller 1 A then plays the next of six tunes, B leaves (bank 3 $B203-$B246).

### Leftover: stage select

Bank 3 $825C is a stage select. Nothing calls it.

### Version: PRG1

Same result: all 20 uses of the button variables are the same.

Seen in MesenCE (26 December 2026): A, B, Down, Up, Down, Up sets `$0106` = 40 hex (64); without the code it is 3. B, A, ... does nothing.

Seen in MesenCE (26 December 2026): Up, Up, Down, Down, Left, Right, Left, Right, B, A sets bit 3 of `$0104`. With A, B at the end nothing happens. That hits then count double comes from the code only.

Seen in MesenCE (26 December 2026), sound test, first version: the ending was started by hand in the first stage (`$02B1` = $8E and `$04AC` = 1). At THE END (`$0231` = 4) Right, Left, Down, Up, B, B, A on controller 2 was accepted ($B211 ran). Three presses of A on controller 1 ran the play call $B239 three times (`$1C` = 3); A on controller 2 and Start did nothing. B ran $B246, and THE END stayed. With A, A, B at the end the code was not accepted, and A on controller 1 brought back the title.
