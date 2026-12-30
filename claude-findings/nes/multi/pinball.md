# Pinball (JU)

Pinball (Japan, USA) (En).nes

- MD5: d2f389dc61f3cf797e80a3672f98ce9c
- SHA1: 97d37fde75b93d4a5739843c5ac63a60eb4ba37c
- SHA256: 8db8555cb6f1e25f535a0dd8ddc1dd41e9c0d12671153f9df408797320ee88e7

Pinball (Europe, Asia) (En).nes

- MD5: 5c6e63da9381ba1d0076b45a724cd3e6
- SHA1: b8d5d180972e5b44416972563012c29282e7fd46
- SHA256: 187434a4e860862595e754e9057517c71b8bad8aa7ed05d275114b016b6adbf1

## Secrets

### Skip the title screen

This is only a small shortcut. Nothing else changes.

1. Hold **Start** on controller 1 while you switch the console on or press **Reset**.
2. A game for one player (game A) starts without the title screen.
3. Let go of Start before the ball is ready, otherwise the game pauses at once.

You can also press **Start** during the demo. The next game then starts at once, in the mode you chose last.

Confirmed: tried in the emulator. From the code, holding **Start** in the very moment a game ends should do the same. That moment was missed in our tests.

### Other secrets

No secret code was found. The names of two makers (BY S.MATSUOKA & S.IWATA) are written in the game, but they are never shown.

## Technical details

Mapper 0 (NROM), 1 x 16K PRG at `$C000` (mirrored at `$8000`), 8K CHR-ROM.
Status: **from code; tests in MesenCE are noted below.** Joypad/Reset secrets only.

**Result: no secret code and no hidden feature.** Item 1 is only an undocumented shortcut.

Buttons: `$B6` = held buttons of the last pad read (`$E046`).
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
There is no "newly pressed" variable and no separate variable for controller 2.
`$E046` reads controller 1; `$E049` reads the current player's controller (`$BE` = 0 or 1).

Normal controls:
- Title: Select steps through the 4 modes (`$014F`), Start begins.
- Table: any D-pad direction = left flippers (`$E619`, mask `0F`); A or B = right flippers
  (`$E65C`, mask `C0`).
- Launch: hold A or B to pull the plunger, release to shoot (`$EAD1`).
- Bonus screen: Left / Right move the character (`$E7E0`, `$E801`).
- Start on controller 1 pauses and resumes (`$C157`, `$C0BC`).

### 1. Hold Start to skip the title screen (shortcut)

`$C27F` prepares the title screen. Before drawing it, `$C28A-$C291` reads controller 1 and jumps
straight to the "start game" code (`$C3B7`) if Start is held: `20 46 e0 29 10 f0 03 4c b7 c3`.

- **Reset or power on with Start held on controller 1:** starts mode 0 (1 player, game A)
  without showing the title. Reset clears `$014F`, so it is always mode 0.
- **Start held as a game or the demo ends:** the next game starts at once, in the last chosen mode.
- **Start during the demo:** same path, so it starts the last chosen mode directly.
  Select during the demo goes to the title instead (`$C14C`).
- The test is for a held button, so timing is loose. Release Start before play begins (at least
  220 frames, about 3.7 seconds, `$C09F-$C0A7`), or the game pauses at once and needs another Start.
- Nothing else changes: normal lives and score.

### 2. Hidden text, not reachable by input

`$C16A-$C180` holds the ASCII text `BY S.MATSUOKA & S.IWATA`, between two routines. No code reaches
it and no pointer to it exists, so it is never displayed.

### 3. Nothing else hidden found

- Every pad use was read: six calls to `$E046`/`$E049` outside the plunger, two in the plunger,
  and six reads of `$B6`. All are single-frame tests for the functions above. There is no
  sequence table, press counter, or test that needs several buttons together.
- **Controller 2** is read only during player 2's turn in a 2-player game. In a 1-player game
  `$BE` stays 0, so it is never read. Player 2 cannot pause: that uses controller 1.
- **Reset:** the boot code clears `$00-$FF` and `$0100-$0157` before testing anything. There is no
  warm-boot signature or reset counter, and high scores are lost.
- **Pause:** only Start is tested. During the plunger pull Start is ignored.
- **Demo:** the flippers are driven by the game (`$E06B`); only Start and Select are taken from the pad.
- Only data bit 0 of each port is used, so the Famicom microphone and expansion pads do nothing.
- No sound test, level select or debug flag found.

### Coverage

A trace from reset, NMI and the 10 collision handlers reached by the one computed jump (`$CD8D`,
tables `$DB74`/`$DB7E`) covers all the code. The unreached parts are data, the text above, and two
groups of unused copy helpers (`$DDC7-$DDF0`, `$DDFA-$DE2F`) that do not touch the pad.

Not covered: the ball physics and sound code were checked for pad use but not studied in detail.
Gameplay secrets (scoring, extra ball, bonus conditions) are out of scope.

### Variation: Europe, Asia

Same result. The pad routine ($E067) also accepts expansion controllers; the checks of the buttons are the same.

Seen in MesenCE (26 December 2026): with Start held at power-on, a game starts without the title screen. During the demo Start began a new game at once in the mode chosen before (1 PLAYER GAME B, `$014F` = 1). After the end of a game the title screen came back as usual; Start held exactly at that moment was not caught.
