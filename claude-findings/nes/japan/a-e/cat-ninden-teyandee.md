# Cat Ninden Teyandee (J)

Cat Ninden Teyandee (Japan).nes

- MD5: 220837002c6c6d94b769e2ac15c9cebb
- SHA1: e64bc2b02a3ef8bf2fa3a642f10871ebfe271287
- SHA256: ebc74f6380a2ac879827a68d9533ade37a1534442ba16c31d7ab699bbeeafa19

## Secrets

### A harder game

1. Wait for the title screen (START / PASSWORD).
2. Hold **A + B** on controller 2 and, at the same moment, press and hold **B + Select + Start** on controller 1.
3. The game starts. From now on a hit takes twice as much energy, and enemies and bosses are stronger.

Confirmed: tried in the emulator. A hit takes twice as much energy; the stronger enemies and bosses come from reading the code.

### Sound test

1. On the title screen (START / PASSWORD) hold **A + B + Select**.
2. Press **Start**. The screen says SOUND 00.
3. **Up** or **Right** raises the number, **Down** or **Left** lowers it (00 to 51, counted with 0-9 and A-F). **A** plays, **B** stops, **Start** goes back to the title.

Confirmed: tried in the emulator. Start alone began the game.

### Change the leader in the middle of a round

You choose one of the three cats ヤッたろう, スカシー and プルルン at the start of a round. With this you can change your mind later.

1. Press **Start** for the pause.
2. Hold **A + B** on **controller 2** and press **Select** on controller 1. Each press takes the next cat.
3. Press **Start**. You go on with the new leader.

Confirmed: tried in the emulator. Without controller 2, Select did nothing.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FCCD, RESET $FF90, IRQ $FC22.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $FD79. `$16` / `$17` = held buttons of controller 1 / 2, `$1A` / `$1B` = new.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Debug switch on two controllers

Two places set the same switch `$06F6` to $80:

- when a game starts: hold **A + B on controller 2** and **B + Select + Start on controller 1** (bank 7 $C0EB),
- on the screen with `$0422` = $23: hold **A + B + Select + Start on controller 1** and **A on controller 2** (bank 3 $A17B).

With the switch on, bank 7 $D9A8 takes away 2 instead of 1 from `$3F`, $EB3B, $EBA4 and $EDC8 write other values into the object data, and $EF51 and $EF5F accept a state without the usual check. So it is not a simple "no damage"; it looks like a harder or a test mode. What you see is not known.

Seen in MesenCE (26 December 2026): on the title screen (START / PASSWORD), with all buttons pressed at the same moment, `$06F6` becomes $80 and the game starts. Nothing looked different in the opening. What it changes in play was not seen.

### Other places with more than one button

- bank 7 $C0F1: `lda 16; cmp #70; bne C0FC; lda #80; sta 06F6; lda 5D; cmp #01; bne C107` (B + Select + Start)

### Read again in the code (26 December 2026)

**What `$06F6` = $80 does:** it is a hard mode.

- Bank 7 $D9A6: a hit takes 2 instead of 1 from the energy `$3F` (10 at the start).
- $EB3B, $EBA4, $EDC8: enemies start with other values.
- $F19E, $F1F3, $F39C, $F62C: bosses fire more shots or act more often.

The second place (bank 3 $A17B, compare at $A165) runs only in the story scene with `$0422` = $23.

To test: title, buttons as above: `$06F6` = $80. Then let an enemy touch you: `$3F` goes from 10 to 8 instead of 9.

Seen in MesenCE (26 December 2026): title, the five buttons, then the first stage. The same walk into the first enemy: with the switch on `$3F` went from 10 to 8, without it from 10 to 9. (The story runs for about 100 seconds; without buttons it goes on by itself.) Stronger bosses were not seen.

### Sound test, and changing the leader

- Bank 1 $A2C4, title: when Start is new and `$16` is exactly $F0, the screen SOUND at $A2D9 opens. Number in `$0F`, 0 to $51; A plays number + 7.
- Bank 7 $CE9C, pause: `$1A` = $20 (Select) and `$17` = $C0 (A + B on controller 2): `$3A` goes 0, 1, 2, 0.
- Leftovers that nothing calls: a stage select (bank 4 $98A6, `$5D` and `$5E`), and switches on controller 2 (bank 4 $9AAC: Right fills up the energy, Left and Down change other values).

Seen in MesenCE (31 December 2026): title, A + B + Select held, Start: SOUND 00; two presses of Right: `$0F` = 2. Pause in round 1, A + B on controller 2: Select made `$3A` 1, 2, 0; the next pause showed スカシー for `$3A` = 1. Control run without controller 2: `$3A` stayed 0 and the pause showed ヤッたろう.
