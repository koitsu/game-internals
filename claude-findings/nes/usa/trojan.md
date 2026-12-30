# Trojan (U)

Trojan (USA).nes

- MD5: 1c378fb8d78877c997437dc2b25d475a
- SHA1: 365c47b2b057691ce341c3d3259a4426980e1e2f
- SHA256: 5c5bafb93051609c0ad56c5903c60c139c51e227517b8117ffdf68787004327a

## Secrets

### Continue

1. After a game over, on the title screen, hold **Up** and press **Start**.
2. The game begins at the stage where you died. Score and lives start over.

- Stages belong together in pairs. If you die in the second one of a pair, you start at the first one.
- With two players, player 2 must hold **Up** on controller 2 at the same moment, to continue too. Controller 1 presses Start.
- You can use it as often as you like, until Reset or until you finish the game.

Confirmed: tried in the emulator. (The stages were set there by hand.)

## Technical details

Mapper 2, 8 x 16K PRG, bank 7 fixed at $C000. Status: **from code; the continue was run in MesenCE.**

Buttons: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
`$07F4/$07F5` = held P1/P2, `$07F6/$07F7` = previous frame, `$07F8/$07F9` = current player's
held/previous.

### Secret: continue after game over

After a game over, on the title screen **hold Up and press Start**. The new game begins at the
stage where you died instead of stage 1. Score and lives start fresh.

```
C9FE  lda $07F4
CA01  and #$08      ; pad 1 Up held?
CA03  beq $CA0A     ; no: A = 0, first stage
CA05  lda $03E5     ; yes: the saved stage
CA08  and #$0F
CA0A  sta $03E1     ; starting stage
```

- **Two players taking turns:** each player has their own saved stage, and player 2 must hold
  Up on **pad 2** at the same moment ($CA23-$CA2F, `$03F5`). Pad 1 still presses Start.
- **What is saved:** on each death $CBAE stores the stage number with the lowest bit cleared.
  Stages are stored in pairs, so dying in the second half of a pair restarts at its first half.
- **No limit** on how many times it can be used.
- **Lost by** Reset or power-off (RAM is cleared), and after finishing the game ($CDCA
  clears it when `$03A1` is set).
- Before any death in this session, holding Up does nothing: the saved stage is 0.

Seen in MesenCE: with the saved stage set to 4 by hand, Up + Start begins in stage 4 and Start alone in stage 0. In the two-player game, with Up held on
both pads, each player gets their own saved stage (4 and 6, set by hand).

### Nothing else found

- Title: Select moves between 3 choices ($A356), Start begins ($A37B).
- Select also leaves the demo ($C806); Start on pad 1 pauses ($C1F0).
- $B1BB reads both pads for the versus mode.
- $D303-$E974 and bank 4 $A3B5: normal movement and attacks.

**Reset:** $C0F5 clears RAM. No Reset counter.

### Not covered

Secrets that do not depend on buttons.
