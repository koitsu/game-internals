# Dragon Warrior II (U)

Dragon Warrior II (USA).nes

- MD5: 3188792f0e6baee937a9859542c8c155
- SHA1: c05b550694a8c0276b60736a61955d5bbf0c1f3d
- SHA256: 59a92deae3677f257b121b8defa32375b0ef562390c1420541b473ddccb32150

## Secrets

### Battle messages without any waiting

1. In the settings choose the third (slowest) message speed.
2. Go to one special square on the world map. It is on grass at the north end of a narrow strip of land, near the top right corner of the map. A small wooded island with a shrine or monument lies just to the west. (The exact position is 235 from the left and 20 from the top.)
3. Fight a battle there and win it. Running away does not work.
4. At the end of the battle, when the game waits for a button, hold **A** on controller 2.
5. Press any button except a direction on controller 1.
6. From now on battle messages appear without any waiting, faster than any normal setting.

It is saved with your game, until you choose a message speed again. With the two faster settings the trick changes almost nothing.

Confirmed: tried in the emulator. (The message speed and the position were set there by hand.)

### Leftover

The developers' trick of walking through walls (holding **B**) is still in the game, but it is switched off, and no button can turn it on.

## Technical details

Mapper 1 (MMC1), 16x16K PRG, CHR RAM, battery save. NMI $C000, RESET $FFD7, IRQ $C5AB.

Status: **from code; the message speed secret and the cut-off feature were run in MesenCE.**

### Controller reading

$C476 reads controller 1 into $2F.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.
Controller 2 is read in **one place only**, and that is the secret below.

### Secret: hidden message speed, using controller 2 on one square of the world map

At the end of a battle, when the game waits for a button before closing the screen, $9A58 (bank 4) also does
this:

1. Reads one bit from $4017: is **A held on controller 2**?
2. Checks that $16 (X position) is $EB, which is **235**.
3. Checks that $EB + $31 (map number) + $17 (Y position) adds up to 256. On the world map (map 1) that means
   **Y = 20**.
4. If all are true, adds 1 to $062C, the **message speed**.

The three normal speeds are $28, $46 and $FF (table at bank 6 $ADBF). $FF is special: the text waits
for a button each time ($99EA).

So the useful case is this one:

- Choose the third (slowest) message speed, $FF.
- Fight a battle while standing on world map square X 235, Y 20.
- At the last wait, hold A on controller 2 and press any button except a direction on controller 1.
- $FF + 1 wraps to **0**: battle messages then have **no delay at all**, faster than any normal setting.

With the other two speeds it only adds 1, which you would hardly notice. The value is saved with your game
($706F, bank 6 $ACA6), so it stays until the message speed is chosen again.

The square is on grass at the north end of a narrow strip of land near the top right corner of the map. A small wooded island with a shrine or
monument on it lies just to the west.

The battle has to be won. Running away does not go through this check.

Seen in MesenCE: with the slowest speed set, a battle won, and A held on controller 2, the message speed went from $FF to 0. Without
controller 2 it stayed $FF. With the speed at 0, the battle's opening message was already gone when the same message at speed $46 was still on
screen. Set by hand: the message speed, the hero's HP and attack power, and the position, which I changed to 235, 20 at the end of a battle fought
elsewhere.

### Cut-off feature: walk through anything

$D37A: if ROM byte $FFBA were 0, holding **B** while walking would skip the terrain check, so you could walk
through walls and over water. In this ROM the byte is $FF, so it is off and no input can turn it on.

Seen in MesenCE with the byte changed to 0 in the emulator's memory: holding B, the hero walks up through the
wall of the first throne room. With the original byte they stay inside.

### Other checks

| Where | What |
|---|---|
| Bank 2 $B71A | A text page: any button except Select or Start (mask $F3) continues |
| Bank 6 $AF9B | Menus and name entry |
| $C704 | Walking: A opens the menu, directions move |
| Banks 6, 8 and 10 | Skipping or speeding up scenes and text |

### Reset

RESET clears $0000-$07FF ($C5E6). It counts nothing.
