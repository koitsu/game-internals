# Base Wars - Cyber Stadium Series (U)

Cyber Stadium Series - Base Wars (USA).nes

- MD5: 4af259949661e4f37eb15d3ed3d2f313
- SHA1: 20cd6e0e64f1c91e453aec26bfd9461e1fc6587b
- SHA256: bd99383aa369ec4c5ce9f6cb4fdef2a1173496939905dd87cefa6abd65aa0cc4

## Secrets

### Start the season again

Careful: this erases all results of the league, and the game does not ask first.

1. Choose Pennant Mode, then PLAY BALL in the league menu. You see the table with every team's results against every other team.
2. Press **Start + Select** together on controller 1, both in the same moment.
3. The results are gone and all games can be played again. Other statistics of the league stay.

Confirmed: tried in the emulator, and by the user by hand.

### Sound test and music

These are in the main menu, so they are not really secret:

- **SOUND MODE** (third line): **Up** and **Down** choose BGM, EFFECT or VOICE, **Left** and **Right** the number, **B** plays, **A** stops, **Start** leaves.
- **BGM ON**: **Select** switches the music on or off, and the line changes to BGM OFF. The game does not tell you that Select does it.

Confirmed: both were tried in the emulator.

## Technical details

Mapper 4 (MMC3), PRG 8x16K, CHR 16x8K, battery RAM. NMI $F95E, RESET $F830, IRQ $FABA.

Status: **from code; the Start+Select wipe was run in MesenCE and confirmed by the user, by hand.**

Pad routine $C38E: held `$F4`/`$F5`, new `$F6`/`$F7` (pad 1 / pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: wipe the league's results (Start+Select)

Where: Pennant Mode, league menu, PLAY BALL: the grid that shows every team's results against every
other team. Controller 1.

Input: press **Start and Select together**. $9EC9 (bank 2) is `lda $F6 / cmp #$30 / beq $9E8F`, so both
must register as new presses in the same frame, with no other new press.

Effect ($9E8F): clears `$6358`-`$63B7` in battery RAM, updates the save checksum ($CB74) and redraws the
grid ($34 = 0). That table holds the head-to-head wins: $A4DC adds to it after a game, $9F5C refuses a
matchup already played `$6108` (season length) times, and $A613 ends the season when every pair has
reached that number. So all matchups become playable again and the season starts over.

There is no confirmation. The routine clears only this table; the other league statistics in
save RAM are left alone. The screen's own text (screen $0C) does not mention the buttons.

Seen in MesenCE, on the grid of a new three-team league: I put four test values into the results table by hand. Pressing Start and Select in the same frame
set all four to 0. Pressing Select one frame before Start left all four as they were.

Confirmed by the user: after playing a whole season, pressing Start+Select by hand on the grid erased all the scores. So a person can press
both closely enough together.

### On the main menu, so not secret

- **SOUND MODE** (third row, $C7DD): sound test in bank 6 ($8000). Up/Down picks BGM / EFFECT / VOICE,
  Left/Right the number, B plays, A stops, Start leaves.
- **BGM ON**: Select ($C7A8-$C81F) switches it on or off (`$04B7`). When off, $8B87 (bank 0) skips
  music $25. The setting returns to ON each time the main menu is set up ($C784) and on entering SOUND MODE.
  The menu prints "BGM ON" but not that Select changes it.

### Leftover, not reachable

Bank 1 $809D-$8103: a viewer controlled by the pad (A and B step two picture numbers `$04EB` / `$04E9`, directions move
sprites). Its bank's state table ($800C) has no entry for it, the code before it ends in `rts`, and no
reference to it was found. Probably a developer tool.

### Other checks

Menus use single buttons; Start on either pad pauses ($F6F5); Start or Select skips the intro ($FE6D,
bank 6 $A48C, $A5E2). No stored button sequence and no special team or player name was found.

### Reset

$F830 clears $0000-$07FF, then checks the save signature ($6040-$604F) and checksums and formats the
save if they fail. No press counter or warm-boot trick.

Seen in MesenCE (26 December 2026): SOUND MODE opens the SOUND CHECK MODE screen. Select on the main menu changes BGM ON to BGM OFF (`$04B7` = 1) and back.
