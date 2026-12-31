# Bubble Bobble (U)

Bubble Bobble (USA).nes

- MD5: 9f08eff58f4727d0d172ca008d3894e2
- SHA1: b220cb06a7e23c55a982fd75b32554d0bf511b7b
- SHA256: e34901acf6917495890ef79ddb33e4641ea309a803d777a27a198e8802c9b4a0

## Secrets

### Bring in player 2, or share a life

If one player has no lives and the other has at least 2, a life moves from one to the other. So you can bring player 2 into a game for one player, at the cost of one life.

1. Press **Start** on controller 1 to pause.
2. Press **Select** on controller 1.
3. Press **Start** to go on.

Confirmed: tried in the emulator.

### Super mode

1. On the password screen enter **BBAJI**.
2. The menu says SUPER BUBBLE BOBBLE. The rounds and the ending are different.

Confirmed: tried in the emulator.

### Go to round 112 or any other round

1. On the password screen enter **EECFG** and press **Start**. You are in super mode.
2. Choose 1P CONTINUE or 2P CONTINUE and press **Start**. The number B2 appears; this is round 112.
3. **B** makes the number smaller, **A** makes it bigger. Press **Start** to play that round.

The game writes rounds from 100 on with a letter: A0 is 100, B0 is 110.

Confirmed: tried in the emulator. Rounds 1, 50 and 112 were tried with 1P CONTINUE.

### Sound test after the super ending

1. Enter the password **EECFG** and choose 2P CONTINUE (round 112).
2. Finish the round and beat the boss while **both players still have lives**.
3. Wait until PUSH START BUTTON appears after the credits, and press **Start**.
4. SOUND SELECT opens: **A** next number, **B** previous number, **Start** play.

To leave it, press **Reset**.

Confirmed: tried in the emulator. (The enemies and the boss were removed there by hand.)

## Technical details

Mapper 1, PRG 8x16K, CHR 4x8K. NMI `$CE07`, RESET `$E882`, IRQ `$CE61`.
Status: **from code; all three secrets were run in MesenCE.**

Pad routine `$F7F2`-`$F83C`: new presses `$F5` (pad 1) / `$F6` (pad 2), held `$F7` / `$F8`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### 1. Select while paused moves a life between players

Pause loop `$C7E6`-`$C846` (controller 1). Start unpauses. Select does this:

- Player 1 has 0 lives (`$2E`) and player 2 (`$42`) has 2 or more: player 2 loses one, player 1 gets one.
- Otherwise, player 2 has 0 lives and player 1 has 2 or more: player 1 loses one, player 2 gets one.

`$C85F` gives the life and sets that player up again. The test only looks at the life counts,
not at the mode chosen on the title screen. In a 1-player game player 2 has 0 lives, so
**Start, Select, Start brings player 2 into a 1-player game**, at the cost of one life.
Seen in MesenCE: player 1 goes from 3 lives to 2, player 2 from 0 to 1, and controller 2 moves the new player.
The boss fight uses the same pause routine (`$81A3`).

### 2. Super mode password: BBAJI

The normal good ending's credits print `PASS WORD` and `BBAJI` (`$8BDE`, text at `$8BFA`).
It decodes to round 1 with the super flag `$046C` = 1. The flag puts "SUPER" on the menu, and
changes the round data (`$C581`, `$D08D`) and the ending.
Seen in MesenCE: after BBAJI, `$046C` is 1 and the menu says SUPER BUBBLE BOBBLE.

### 3. Sound select after the super-mode ending

At the end of the credits, pressing Start (alone) normally restarts the game (`$8B23`).
With `$046C` set it jumps to `$98E3` instead, a `SOUND SELECT` screen: A = next, B = previous
(0-40), Start = play. There is no exit; use Reset.

This needs the best super-mode ending (`$94D9`): **both players still have lives** when the boss is beaten, super mode is on,
and `$049A` is 2. Password EECFG gives the last two. So the shortest way is: EECFG, 2P CONTINUE (round 112), finish the
round, beat the boss with both players alive, wait for PUSH START BUTTON after the credits, press Start.

Seen in MesenCE: Start after the credits opens SOUND SELECT at 00; three presses of A give 03, B then gives 02. With the super flag
cleared, the credits show PASSWORD BBAJI and Start goes back to the title screen. The enemies of round 112 and the boss were
removed by changing memory. I did not listen to the sounds.

### Passwords

Entry `$FDCA`, check `$FEF3`-`$FF8B`. Five letters A-J. They hold the highest round, the super
flag and an ending flag `$049A` (set by an item in bank 6, `$9C2C`), plus a checksum.
`tools/bubble_pw.py` is a copy of the decoder; it accepts 2,868 words. No word is special-cased.

The bad ending (text at `$9180`) prints one of these:

| Password | Round | Super | `$049A` |
|---|---|---|---|
| GEJJJ | 99 | no | 0 |
| GEJAJ | 99 | yes | 1 |
| EECJJ | 112 | no | 1 |
| EECFG | 112 | yes | 2 |

After entry, Continue offers any round up to the stored one (`$CA88`). In super mode, EECFG
therefore gives access to every round.

`$C698`: at round 99 the game goes to the final boss unless the ending flag allows rounds 100+.

### Other checks

| Where | What |
|---|---|
| `$FE32` | password screen buttons, one table entry per button |
| `$C9A6`, `$CA6C` | title menu and round select |
| `$82E7` | game-over menu |
| `$C27C`, `$FCC7`, `$8AFD`, `$8B1D` | Start waits |

Reset `$E882`: no button check and no warm-boot signature seen.

Seen in MesenCE (26 December 2026): after EECFG, `$046C` = 1, `$049A` = 2 and `$049C` = $70. 1P CONTINUE offers round $70 (112, shown as B2) in `$86`; B counts down and A counts up. Start then gave rounds 1, 50 and 112 in `$0401`. Without a password only round 1 is offered and A does not raise it. The made-up word BCDEF is not accepted.
