# Dragon Warrior IV (U)

Dragon Warrior IV (USA).nes

- MD5: 33690b361265c840fda965418adf3143
- SHA1: 993a171a99d29805d6634cf40190de138b4a99b9
- SHA256: 373be958cb33651fe599a6b282d2a232eb3b99559c258b2c70b53df0fa31e34a

## Secrets

### Poker statistics

Shows how often you had each poker hand, and how many coins you bet and won. It changes nothing.

1. In the casino go to the poker table, to the screen "Please place your wager".
2. Hold **B + Select + Start** together. Do not press A.
3. Press any button to close the page.

Confirmed: tried in the emulator. (The table was opened there by hand.)

### Leftover

Test functions of the developers (walking through walls, choosing the chapter) are still in the game, but they are switched off, and no button can turn them on.

## Technical details

Mapper 1, 32x16K PRG, no CHR ROM. NMI $0502 (RAM), RESET $FFD8.

Status: **from code; the poker page, the chapter selector and walking through walls were run in MesenCE.**

Pad routine: bank 31 $C8EC. Held buttons are in `$14` (controller 1) and `$15` (controller 2):
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80. `$0529` collects extra controller 1 A presses.

### Secret: poker statistics page in the casino

**On the casino poker table's bet screen, where Up and Down change the bet, hold B + Select + Start together
(and do not touch A).** The game opens a statistics page. Press any button to close it, and the bet screen comes back.

- Bet loop: bank 23 $8AFD. It reads the pad ($8B15), handles Up/Down ($8B3E), A ($8BA0), then runs the check:

```
8B32  lda $14
8B34  and #$0E        ; B, Select, Start
8B36  cmp #$0E        ; all three held
8B38  bne $8B3D
8B3A  jsr $83CD       ; show the page
```

- The order does not matter: B, Select and Start do nothing on their own on this screen.
- $83CD fades out, prints the page, waits for a button ($C8CC) and fades back in.
- The page lists how often each poker hand has been won (`$62B0` up, increased at $80D0 after every winning
  hand), then two totals: coins bet (`$62C6`-`$62C8`, increased at $8BB7) and coins won
  (`$62C9`-`$62CB`, increased at $897D).
- It is a viewer only. It changes nothing.

Seen in MesenCE: on the screen "Please place your wager", the three buttons open the page. It lists Royal Flush down to 2 Pairs, then Top Score of Double Up,
Top Takes of Double Up, Total Bets and Total Takes, all 0 in a new game. A brings the bet screen back, and the game goes on as usual. To get to the table without playing up to a
casino, I changed the program in the emulator's memory so that the menu button opens the poker game, and set the coins by hand.

### Cut-off: developer switches in ROM byte $C000

Byte $C000 of bank 31 is $FF. Several routines test its bits, and a 0 bit turns a test feature on. With $FF they
are all off, so none of this can be reached with a controller on a normal cartridge.

| Code | Bit that must be 0 | Effect |
|---|---|---|
| Bank 31 $CFBE, $D09B | 7 ($80) | Hold B while walking to pass through anything |
| Bank 30 $A35B | 3 ($08) | Opens a chapter selector ($F104): Left/Right move over five entries, A starts that chapter; **B starts chapter 5 with the full party** ($F198 returns 6) |
| Bank 31 $CEA9 | 6 ($40) | A per-step call runs only while Start is held (its purpose was not traced) |
| Bank 16 $94DC, bank 24 $A1F8 | 4, 5 | Change values in shared routines; not traced |
| Bank 23 $9C9F, $A059, $A094 and others | whole byte 0 | Different timing and outcome handling in another casino game |

Seen in MesenCE with the byte changed to $77 in the emulator's memory: after the name, sex and message speed, a box with the numbers 1 to 5 appears.
Choosing 3 starts chapter 3, in Lakanaba.

Pressing **B** in that box instead starts chapter 5 with eight characters at level 1: the hero, Cris, Nara, Mara, Brey, Talo, Ragn and Alen. The hero
shows 999 HP and 999 MP, the others have normal values.

Holding B lets the hero of chapter 1 walk through the castle walls and stand on the water. With bit 7 left at 1, the walls stop him. For this the byte has to be
changed in bank 15 too, which holds a copy of bank 31.

### Other checks

| Where | What it does |
|---|---|
| Bank 31 $CAD8 | Reads A and B of controller 2, but nothing calls it: dead code |
| Bank 18 $BC45 | Select skips a scene when bit 1 of `$F5` is set (ordinary skip) |
| Bank 23 $89FA | Left/Right and A or B: yes/no choice for double or nothing |

### Reset

RESET goes straight to $C03D with no button check and no Reset counter.
