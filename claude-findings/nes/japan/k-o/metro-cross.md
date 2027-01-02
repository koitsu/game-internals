# Metro-Cross (J)

Metro-Cross (Japan).nes

- MD5: 54b5091a521ff99c78948395ca5c963f
- SHA1: c396ceb2c52e9dbc227c05f6a3e39f7c39c33547
- SHA256: 974ad23c1998f17c3d5c7f3232a8d1467207c0d3fbaa55f0503278beab9c4985

## Secrets

### Continue after the game is over

1. Play until the game is over. Do not switch off and do not press Reset.
2. When the title is there, hold **A** and press **Start**.

You do not begin at round 1 again, but at the first round of the group of four that you had reached. If you lost in round 7, you begin at round 5.

Confirmed: tried in the emulator. The round was set by hand.

### A choice of rounds that you cannot open

The makers left a choice of rounds in the program: on the title, the longer you held **Right**, the later the round (up to 32) at which Start began. The title showed no number. We found no way to open it with buttons. In the emulator it worked after we had switched it on by hand.

## Technical details

Mapper 206, 2x16K PRG, 4x8K CHR. NMI $C876, RESET $C800, IRQ $0000.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 1 $C054 to $C088. Held buttons in `$00` and `$01`, copied to `$6B` and `$6C`; new ones in `$69` and `$6A`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### The continue

`$07B4` is the round, counted from 0. On the title a new Start goes to $E2F5. If A is held too (bit 7 of `$6B`, $E300), $E316 only clears the two lowest bits of `$07B4`; otherwise $E307 sets it to 0. The demo does not spoil the number: $E2D2 keeps it in `$07B0` and bank 0 $A9A3 puts it back. Reset clears it.

### The choice of rounds

The title is a row of steps, `$73`, with the table at $E1EB. Step 5 ($E2BA) waits for Start, step 6 ($E321) is the choice: held Right counts `$07B4` up, after $1F comes 0. Step 5 never goes on to step 6; the jump for it, at $E2F2, is there, but nothing leads to it.

Seen in MesenCE (1 January 2027): with `$07B4` = 6 on the title, A + Start made it 4 and the game began; Start alone made it 0. With `$73` set to 6 by hand, holding Right raised `$07B4` to $0A, and Start began the game there.

The other uses are ordinary: any button to leave the demo (bank 0 $A987), the pause ($C7C8), running and jumping (bank 1 $DF59, $DF87, $DFEA and $EDAC). `$6A` and `$6C`, controller 2, are never used. Reset looks at no buttons.
