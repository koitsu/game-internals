# Tatakae!! Rahmen Man - Sakuretsu Choujin 102 Gei (J)

Tatakae!! Rahmen Man - Sakuretsu Choujin 102 Gei (Japan).nes

- MD5: 0ebc804eb4823672814aa8566a6f6954
- SHA1: 822b0d08c3a572dc1d67687ccbf42e3e3abb82d6
- SHA256: 4a7f21db2c56277b85d5c14b3ec26f93f2f69cde826e37b6dfbcb6f7283ba929

## Secrets

### Names as passwords

On the title screen choose 継続 (continue). The game takes these four names as passwords: **とおる**, **ひろゆき**, **かみや**, **まにわ**. They are probably people who made the game.

You then go on with what the game still has in its memory; after switching on that is the beginning. No other effect was found.

Confirmed: tried in the emulator. とおる and ひろゆき were tried, and the game started. かみや and まにわ are from the code.

## Technical details

Mapper 155, 8x16K PRG, 16x8K CHR. NMI $C01C, RESET $8000, IRQ $FFF0.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 7 $D394. Buttons in `$03CD`, `$18`, `$03CC`, `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- Bank 7 $ECAC compares the password (`$67DA`) with the words at $ECD5. The letters count row by row, 12 in a row (あ = 00, か = 0C); 80 = empty, FF = end.
- If one is the same, the routine leaves at once, without the check and without filling in the data of the player ($EBE3-$EC0D). `$10` holds the number of the word (1-4), but the caller (bank 0 $8652) does not use it.

### Seen in MesenCE

For the test the words were written into `$67DA` by hand and ended with おわり. Without that (wrong password) the game said まちがい.
