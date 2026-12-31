# Downtown Special - Kunio-kun no Jidaigeki Dayo Zenin Shuugou! (J)

Downtown Special - Kunio-kun no Jidaigeki Da yo Zenin Shuugou! (Japan).nes

- MD5: 244ea67ed19e870081491ebb00aa4d03
- SHA1: 1969d1ade58dae232d3778f2be048ea7a06924d4
- SHA256: 350ea6727980842ca98afcb2dfc0cb19dc435e276c035cee1e2d20caf5e89456

## Secrets

All three are chosen on the screen げーむ もーど (game mode). Put the cursor on the third row, the one with the two heroes.

### The computer plays both heroes

Hold **B + Down** and press **Start**. The computer plays a hero whenever you do not touch the buttons for a short time.

Confirmed: tried in the emulator.

### Up to four players

1. Hold **B + Left** or **B + Right** and press **Start**. A game for two players starts.
2. When enemies come into view, **controllers 3 and 4** play them. The computer no longer moves these two.

So two friends play the heroes and two others play the gang members.

Confirmed: tried in the emulator. (The enemies were called by hand, and controller 2 was wired to the place of controller 3 and then 4. That they also play the bosses is from the code.)

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $FF6B, RESET $FF92, IRQ $ED64.

Status: **from code; all three combinations were run in MesenCE; so was the third mode.**

Pad routine: the controllers are read at bank 7 $FE83. `$EC` new, `$E8` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: the third row of the mode screen

**On the mode screen (bank 2 $BE45) put the cursor on the third row and press Start while holding B and a direction.** Start alone does
nothing on this row.

| Buttons | What it does |
|---|---|
| **B + Down + Start** | Starts a third mode in which **the computer can play both heroes** |
| **B + Left + Start** or **B + Right + Start** | Starts the two-player mode, but **controllers 3 and 4 play the two enemies on the screen**, so up to four people play |

How the four-player mode works: `$7834` becomes $FF. Then controllers 3 and 4 are no longer joined with 1 and 2 ($FE52). As soon as an enemy
(character 3 or 4, set up at bank 4 $8588) is on the screen, he stops being played by the computer (bank 4 $8848: `$76AF` goes from $C0 to $40), and his moves
come from the controller with his own number (bank 5 $805D, $AF0C, `$E8,x`).

Seen in MesenCE: the screen is headed げーむ もーど (game mode). The rows are:

1. 1P と COM (one player and the computer)
2. 1P と 2P (two players)
3. the two heroes; A swaps them. The bottom line offers きょうりょく (together) and たいせん (against each other)

B + Down + Start on row 3 starts a game with `$88` = 2, B + Left + Start one with `$88` = 1 and `$7834` = $FF. Start alone does nothing there. In the third mode the computer has both heroes ($BE3D, $BE40). As soon as you
press a button hero 1 is yours, and when you do nothing for a short time the computer takes him back (bank 4 $B5C3).

Seen in MesenCE: hero 1's computer flag (`$76AF` = $80) is set while no button is pressed, goes to 0 when I walk, and comes back afterwards. In the normal mode it
stays 0. Both heroes only stood still in the first scene, where there was nobody to fight.

### Read again in the code (26 December 2026)

Nothing new was found; the three combinations are confirmed.

### Controllers 3 and 4 play enemies (26 December 2026)

In `$76AF,x` bit 7 means "played by the computer" and bit 6 "on the side of the enemy" (bank 2 $AEBE uses it to decide which hits count). Characters 3 and 4 only ever get $C0 (bank 4 $814F, $83C3, $84A4, $8502). $8848 makes it $40: still an enemy, but no longer the computer's. Held buttons are in `$E8` to `$EB`, new ones in `$EC` to `$EF`, for controllers 1 to 4; $FE6F reads 3 and 4 from bit 1 of `$4016` and `$4017`.

Seen in MesenCE: the read routine was changed so that controller 2 counts as controller 3 (bank 7 $FE8B = $0A, $FE91 = $0B), and a gang was put on the first screen (`$7A30` = 1, `$7A32` to `$7A34` = 0). With B + Left + Start: `$7834` = $FF, `$76B1` and `$76B2` = $40. The enemy stood still, went right with Right (`$86` from $A9 to $C9) and back with Left. As controller 4 the other enemy moved. In the normal two-player game both values stayed $C0 and the enemies attacked by themselves.
