# Professional Mahjong Gokuu (J) (disk)

Professional Mahjong Gokuu (Japan).fds

- MD5: eaf4ebf9ebe0cab5d5543176601bae01
- SHA1: 7ffc06f7b54c68732298f87c9b22a5154de1e681
- SHA256: 127f892fbec1143e50a1eb1913fd9c519e81384f25915e076ddfbb5d81ae64d4

## Secrets

All three need controller 2 and the second line of the main menu, 研究 (study). They do not work in 実戦 (the real game).

### Change your own tiles

1. Play in 研究. Wait until it is your turn.
2. Hold **A + B + Right** on controller 2 and press **B** on controller 1. Let go of controller 2.
3. **Left** and **Right** on controller 1 move to a tile. **Up** and **Down** change it into the next tile that is still free.
4. Press **A** or **B** when you are done, and play on.

Confirmed: tried in the emulator.

### Change how good the computer players are

1. In the main menu move to 研究.
2. Hold **A + B + Up + Left** on controller 2 and press **Start** on controller 1. Let go of controller 2.
3. The list of the twelve players comes, without the words at the bottom. Choose one with **A**.
4. You see eight bars, P0 to P7, and a number for the whole strength. **Up** and **Down** choose a bar, **Left** and **Right** change it. **A** or **B** goes back to the list.
5. **B** in the list goes back to the main menu. Now start 研究 as usual.

The changes stay until the game is loaded from the disk again.

Confirmed: the page and the changes were tried in the emulator. How long they stay is from the code, and we did not test how much worse or better the players get.

### Let the computer play for you

1. Choose 研究.
2. Hold **A + B + Right** on controller 2 while you choose the four players, and until the tiles are dealt.

The computer now plays your hand too, and you only watch.

Confirmed: tried in the emulator.

## Technical details

Status: **read in the code and tried in MesenCE;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line.

Pad routine: file 1 $05B1 for controller 1. `$33` and `$34` are the held buttons (built in and expansion port), `$35` is the new press, `$36` the counter for repeating. File 1 $0617 reads controller 2 into A; it is called only from the four places below.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

2:$6E99 compares the ten switches of the rules `$07F6` with the saved ones, 2:$8145 and 2:$A355 compare tiles.

### Controller 2

`$6226` is $FF in 研究 and 0 in 実戦.

- File 2 $6F51: $CA (A + B + Up + Left) when 研究 is chosen sets `$6545`. The list then opens the page at $71C3, which changes the table of abilities at $CCCF (8 bytes for each player, 0 to 4). It is in RAM, so the changes stay until the disk is loaded again.
- File 2 $6B16: if `$6226` is $FF and the buttons are $C1 (A + B + Right), `$6045` stays 0; otherwise it becomes $FF. This marks your seat as played by a person. $73BF asks it: 0 means that the computer plays ($749C), otherwise you do ($7C4D).
- File 2 $7D38 and $7DE8: $C1 held when B is pressed in your turn calls $8156 or $81B8, in 研究 only. $81F9 and $8219 take the next or the last tile that is still in the wall and put the old one back.

Seen in MesenCE (1 January 2027): 

- With $CA the page came, and Left made two bars shorter (strength 71 to 51). Without it the usual choice came.
- With $C1 during the choice `$6045` was 0, and the hand went on without a press on controller 1. Without it `$6045` was $FF and the game waited.
- With $C1 held B ran $8156, and two tiles of the hand changed. B alone did nothing, and in 実戦 the same buttons did nothing.
