# Final Command - Akai Yousai (J) (disk)

Final Command - Akai Yousai (Japan).fds

- MD5: 31559f43a673a178b2f9498f7ddefc79
- SHA1: c8a2ee105571d0dcc3099f9a96db93f41b31bf5a
- SHA256: 4c93bc5bb80e0904931367ca2f883f3cf4be5d8df1e8d2797a6443f0f968cce8

## Secrets

### Continue after GAME OVER

While the words GAME OVER are on the screen, hold exactly **A + B + Start**. The stage where you lost is loaded again, and you have new lives. You can do this **three times** in one game.

Start alone does nothing, and the game goes back to its beginning.

Confirmed: tried in the emulator; GAME OVER was started by hand. That it works only three times is from the code.

The American version, [Jackal](../../usa/f-j/jackal.md), has the same three continues, but there they are not secret: a page CONTINUE, YES or NO comes after the last life.

### Take a life from the other player

1. In a game for two players, when you have no lives left, hold exactly **A + B**.
2. You come back next to the other player with one of their lives.

It does not work if the other player has only their last one.

Confirmed: tried in the emulator; the lives were set to 0 by hand. By the code it works only with 2 PLAYERS A on the title screen, not with 2 PLAYERS B. The American version has this trick too.

## Technical details

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at file 5 $DF6C. Buttons in `$F5`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The odd places are ordinary comparisons, not buttons or names.

### The continue

File 6 $A248, state `$18` = 6 (GAME OVER): if `$34` is less than 3 and the held buttons `$F1` are exactly $D0, `$18` = 8. There ($A2D6) `$34` goes up by 1, the lives are set again ($A334) and the same stage `$30` is loaded.

Seen in MesenCE (31 December 2026), `$18` = 6 and `$19` = 0 set by hand in the first stage: A + B + Start: `$34` = 1, `$31` = 5, the word WAIT, and then the first stage again. Control run with Start alone: `$18` = 0, `$34` = 0.

In the American ROM the same state (bank 7 $C6CF) also compares `$34` with 3, but goes on to the page CONTINUE by itself. Nothing there looks for A + B + Start.

### The life

File 6 $BCB1: `$0480` = 0, `$22` not 0, `$31,x` = 0 and `$F1,x` = $C0. If the other counter is 2 or more, it goes down by 1 and yours up by 1, and you get the place of the other player.

Seen in MesenCE (31 December 2026), `$31` set to 0 by hand: A + B: `$31` = 1, `$32` from 5 to 4. Control run with A alone: nothing.

### 2 PLAYERS B

`$0480` = 1 is the third line of the title screen. File 6 $BAD9 then makes one player of the two controllers: directions from controller 1, A and B from controller 2. It is an ordinary choice. The American version does not have it: its title has only one and two players.
