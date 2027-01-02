# Majaventure - Mahjong Senki (J)

Majaventure - Mahjong Senki (Japan).nes

- MD5: da73b9d4cfe7df545e2ca8d883a3262d
- SHA1: 5458efbcb56e5a20545c87627df55bbe59cb85e1
- SHA256: 50acec919df2d616cab5d8d43a4c95c41287d576426c9a70f6df9ac492234a7f

## Secrets

### Choose the stage, the enemy or a sound

1. On the title press **Select** once, so that the arrow stands at CONTINUE.
2. Hold **Select + Up**. The arrow jumps back to START.
3. Keep both held and press **Start**. A black screen with **STAGE** comes.
4. Choose a stage from 0 to 10 with **Up** and **Down**, and press **Start**. You play there with a strong hero.

Two more screens are behind it. On the STAGE screen hold **Select** and press **Start**: now you can choose an **ENEMY** from 0 to 103, and Start begins the fight. Hold **Select** and press **Start** there, and **TEST SOUND** comes: Select chooses music or effect, Up and Down the number, A plays it and B stops the music. Only Reset leads out of it.

Confirmed: tried in the emulator.

### See the tiles of your opponent

You need both controllers.

1. In a fight, when it is your turn, hold **Left** on controller 2 and press **Select** on controller 1. The list of special moves comes.
2. Let go of Left and press **B** on controller 1 to go back. The tiles of your opponent now lie face up.

Do the same again to turn them over.

Confirmed: tried in the emulator.

### End a fight without losing

Hold **B + Up** on controller 2 when a round is over and the points are shown, and press **A** on controller 1. The fight is over, you keep all your points, and you are back on the map.

Confirmed: tried in the emulator, after a round that was lost.

### Walk past the enemies

Hold **B + Right** on controller 2, and nothing else on it, while you walk on the map. The places where a fight would begin do nothing.

Confirmed: tried in the emulator at a castle of the last stage. The other places come from the code only.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C19E, RESET $C000, IRQ $C1F2.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $C336. New buttons in `$F5`, held ones in `$F7` (controller 1) and `$F8` (controller 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

`$21` is the part of the program that runs; bank 7 $C085 jumps to it through the table at $C09F.

### The three test screens

A new game is part 2 ($C5C0). $C5C6 looks at `$F7`: with Select + Up (#$28) it gives the hero level 11 ($C615) and sets `$21` = $0B. On the title both buttons also move the arrow, so it has to be at CONTINUE first.

- Part $0B ($E88A), STAGE: `$1F` from 0 to $0A. Start goes on to the map, or to part $0C if Select is held ($E8D5).
- Part $0C ($E97A), ENEMY: `$70` from 0 to $67. Start begins the fight, or goes to part $0D if Select is held ($E9C6).
- Part $0D ($EA73), TEST SOUND: Select changes the line `$04C5`, A plays ($EB2A), B stops ($EB1F).

### Controller 2

- Left: part 8, the list of special moves, starts at bank 0 $9DA5 and turns `$6F` over if Left is held. With `$6F` = 1 the tiles of the opponent are no longer drawn as their backs, $CC (bank 1 $841A, $8556, $8DDD, $94D4 and $964C).
- B + Up: bank 0 $98DC, after the points of a round. If exactly these two are held, it jumps to $993D, the end of a fight that is won, before the new points are stored in `$0409` or `$041F`. In the fight with `$24` = $C5 it goes to another step; that was not tried.
- B + Right: bank 0 $84A9, $84DF and $851E, three kinds of places on the map. If exactly these two are held, the routine ends before the fight begins.

Seen in MesenCE (1 January 2027): 

- The title with Select, then Select + Up and Start: `$21` = $0B, and with Select held at Start $0C and $0D. Stage 10 and enemy 3 were started.
- Left on controller 2 with Select: `$6F` = 1, and the tiles of the opponent were to be seen. Without Left: 0, and only their backs.
- B + Up after a lost round: `$0409` stayed $F0 and the map came. Without it `$0409` became $E6 and the fight went on.
- B + Right in front of the first castle of stage 10: $84A9 ran 130 times and no fight began. Without it the fight began at once.

The other uses of the buttons are ordinary: walking, Select and B for the menus, A to go on, and the letters of the password ($E4EA to $E5B0). Reset looks at no buttons. The password was not read for special words.
