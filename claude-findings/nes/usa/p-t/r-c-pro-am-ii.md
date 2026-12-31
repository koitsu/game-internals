# R.C. Pro-Am II (U)

R.C. Pro-Am II (USA).nes

- MD5: 9d30fdf79c6e5f128f609c5b07f8381e
- SHA1: d536d1a6d87fa2c9d32f58f76c9545cc506fea8f
- SHA256: 2965f53490601f48cf1202ec64949b4c57662fafedda6325a49cdfb32a45cb1e

## Secrets

### Special initials

1. On the screen ENTER INITIALS enter one of these. **Left** and **Right** choose a letter, **A** accepts it, **B** goes back.

| Initials | What you get |
|---|---|
| **DMG** | 3 continues instead of 2 |
| **NES** | you start with 500 dollars instead of nothing |

Each player can use one of the two.

Confirmed: tried in the emulator.

### Take a continue from another player

For two or more players. The continue screen appears after a race, from the second track on, when a player comes in last.

1. If you have **no continues left**, hold **Start** on that screen.
2. While you hold it, press **A** or **B** as fast as you can, as long as the countdown shows 10 to 6. That is about 7 seconds.
3. With enough presses the game takes a continue from the player who has the most, and uses it for you.

You need 36 presses on the second track, and about 55 on a late one. The other player must have at least 2 continues; nobody loses the last one.

Confirmed: tried in the emulator on the second track. (The last place and the number of continues were set there by hand, and a slightly changed copy of the game was used so that controller 2 worked.)

## Technical details

Mapper 7, 16x16K PRG, CHR RAM. NMI $FF89, RESET $FF80, IRQ $FF80.

Status: **from code; the two initials codes and taking a continue were run in MesenCE.**

Pad routine: bank 1 $8F38, four controllers. Held $06E5-$06E8, new presses $06E9-$06EC. $8ED5 recognises a four-player adapter.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: two sets of initials

On the ENTER INITIALS screen (Left/Right choose a letter, A accepts it, B goes back), two entries are special (bank 12 $90D3-$911C):

| Initials | Effect |
|---|---|
| **DMG** | 3 continues instead of 2 ($0771,x) |
| **NES** | You start with $500 instead of nothing ($075F,x and $075B,x) |

The check runs once, when everybody has finished. Each player is checked separately, so each can use one of the two.

Seen in MesenCE: DMG gives 3 continues, NES gives 500. The initials the game fills in by itself give 2 and nothing.

### Secret: take a continue from another player

For two or more players. The continue screen appears after a race, from the second track on, when a player and not a computer car comes
in last (bank 0 $B925). On that screen (countdown from 10), a player who has **no continues left** can take one:

1. Hold **Start**.
2. While holding it, press **A** or **B** as fast as you can while the countdown shows 10 to 6. Presses after that do not count.
3. When there are more than **35 + half the track number** presses, the game takes a continue away from another player and uses it for you.

The continue is taken from the player still in the race who has the most. That player must have at least 2; nobody's last continue is taken. If there is a tie, one is picked at random.

How the code does it (bank 8):

- $8143 counts new A/B presses in $0554,x for each player, only with Start held and only while the countdown $0431 is 6 or more.
- $8295 runs for players whose state $05EA is 2 (no continues, set at $8468). It compares the count with `$0750 / 2 + $23`, where $0750 is the track number, counted from 0.
- $82AB looks for a player with $10 continues, then $0F, and so on down to 2. $8300 takes one away.

The countdown goes down once in about 85 frames, so there are about 7 seconds. The second track needs 36 presses, a late one about 55.

Seen in MesenCE, on the second track with two players: 36 presses take a continue (player 2 went from 5 to 4) and player 1 goes on to the shop.
35 presses do nothing, and a player with only one continue keeps it. I set the last place and the number of continues by hand. MesenCE
plugs in a four-player adapter for this game, so I ran a copy with one unused byte changed, where controller 2 works.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| Bank 0 $B73E, $B75C | Start | Pause; only the player who paused can end it |
| Bank 8 $8282 | Start | Uses your own continue |
| Bank 8 $A184 | all | Shop |
| Bank 12 $8EE1, $8FE8 | all | Joining and entering initials |

### Reset

$FF80 starts over. No warm-boot check on the buttons.
