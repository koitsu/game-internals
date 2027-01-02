# Sangokushi II - Haou no Tairiku (J)

Sangokushi II - Haou no Tairiku (Japan).nes

- MD5: 7c1e5642d923dabe70756bdc42571d27
- SHA1: 3d680aaa357885beda73b324aa6c9683aff1af7d
- SHA256: c339a2f5e76eb098063e4e622a3813a60e1c1aeac673222570a4b9e458091d2a

## Secrets

"Hold" means: keep this button down during the whole code and let go only after the last press.

### Sound test

1. On the title, wait for the menu with 1人プレイ, 2人プレイ and つづきをよむ.
2. Hold **A** and press **Up, Down, Left, Right**.
3. SOUND TEST appears next to the menu. **Left** and **Right** change the number, **A** or **B** plays it.

Confirmed: tried in the emulator.

### See the ending

1. Go to the same menu.
2. Hold **B** and press **Left, Right, Right, Left, Down, Up, Up, Down**.

The ending starts.

Confirmed: tried in the emulator.

### A very rich first city for player 1

1. Choose the number of players and the level. The page with the seven rulers comes, and the game asks player 1 to choose one.
2. Do not press A yet. Hold **Select** (or Start) and press **Up, Down, Up, Down, Left, Right, Left, Right**. You hear a sound.
3. Choose your ruler and begin.

Your city has 9999 gold, 9999 rice, 999 for land and industry and 999900 people. Without the code Ryuubi has 190 gold and 280 rice.

Confirmed: tried in the emulator with Select.

### A very rich first city for player 2

1. Start a game for two. Player 1 chooses a ruler. Now the game asks player 2.
2. On **controller 1**, hold **Select** (or Start) and press **Up, Left, Down, Right, Left, Up, Right, Down**. You hear a sound.
3. Player 2 chooses a ruler with controller 2.

Confirmed: tried in the emulator with Select.

### Everybody with closed eyes

When the game asks player 1 for a ruler, hold **Select** and press **Right, Right, Down, Down, Up, Down, Up, Down**. In the game the faces now have their eyes shut. We saw no other effect.

Confirmed: tried in the emulator; we looked at one face.

### Everybody with a sad face

When the game asks player 1 for a ruler, hold **Start** and press **Up, Right, Down, Left, Up, Left, Down, Right**. In the game the faces now look sad.

Confirmed: tried in the emulator; we looked at one face.

### Only one order left

1. When the game asks which city you want to give orders to, press **Select** for the map with the roads.
2. Hold **Start + Up** and press **Select** to leave it.

If you had two or more orders left this month, you now have one. This helps only if you want the month to end sooner.

Confirmed: tried in the emulator; 3 orders became 1.

## Technical details

Mapper 19, 16x16K PRG, 32x8K CHR. NMI $F800, RESET $E000, IRQ $FB2D.

Status: **the codes below were read in the code and tried in MesenCE;** the rest of the game was not read line by line. Most other tests are single buttons in menus.

Pad routine: bank 15 $E6C6. Controller 1: held `$83`, new `$81`; controller 2: held `$85`, new `$82`. When it is the turn of player 2 (`$6F44`), $FAA9 exchanges the two, so the code for player 2 is pressed on controller 1. $F3BD, which runs at Reset, sends 70 bits to port $4016 and compares them with what comes back at $4017; this looks like a test for the factory.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 12 $8390 looks up a character in a list of names. The other tests are single buttons in menus.

### The codes

Each code has a list of buttons to hold and a list of new presses. A right press goes on to the next step, a wrong one is ignored, and letting go of the held button starts again. Sound $62 says that it worked.

| Where | When | Hold | Steps | Effect |
|---|---|---|---|---|
| Bank 5 $BD79 | title menu | A | in the program | `$0546` = $81, sound test at $BDC7 |
| Bank 5 $BF4C | title menu | B | $BF88 | `$0541` = 6, `$007A` = $0D: the ending |
| Bank 4 $BB10 | `$0541` = 1 | Select or Start | $BB5A | `$6FEA` bit 0 |
| Bank 4 $BB62 | `$0541` = 3 | Select or Start | $BBAC | `$6FEA` bit 1 |
| Bank 4 $BBB4 | page with the rulers | Select | $BBF7 | `$6FEA` bit 2 |
| Bank 4 $BBFF | page with the rulers | Start | $BC42 | `$6FEA` bit 3 |

Bank 4 $BC4A looks for the city of player 1 or 2 and copies 15 bytes from $BCC5 into it. Bank 13 $8E1F draws the faces: bit 2 puts 3 and bit 3 puts 4 into `$A4`, the number of the expression.

Bank 14 $BD45 leaves the map with Select from either controller. If exactly $1C (Up + Start + Select) is held on controller 1, $BDF1 puts 1 into `$6F05`, the orders that are left, if there were two or more.

Seen in MesenCE (1 January 2027): 

- Each code had its effect on the screen. The code for the ending did nothing when its last press was missing.
- Controls without the codes: gold 190 and rice 280, no city with 9999, normal faces, and 3 orders left. Leaving the map with Start + Select alone also left 3.
- The code for player 2 did nothing with Select and the directions on controller 2.
