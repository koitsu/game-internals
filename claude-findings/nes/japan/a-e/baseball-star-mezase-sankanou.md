# Baseball Star - Mezase Sankanou!! (J)

Baseball Star - Mezase Sankanou!! (Japan).nes

- MD5: e97ca253904c95af1fc13dcbb6d57bd0
- SHA1: 2742cd8472bd8d96006e16cb1269567108c373d9
- SHA256: d8ab76042777b2266d05f340e668579dd5135878a8052fd694dea505b3b19fa1

## Secrets

### Create a special team, by a poetry riddle

What you get: a new team with special players. By the code the first team gets 6 in all six abilities, far better than a normal new team, as in the American version.

1. In the main menu choose チームつくり (make a team). A page with eight boxes appears.
2. Before anything else press **Down, Right, Left, Down, Down, Right**. One wrong move spoils it. You are now on バラバラ.
3. Press **A**. Instead of a team name the game asks **すとくいんの しものくは** ("What is the second half of the poem by Emperor Sutoku?").
4. Change the name into the answer: **われてもすえに** in the first line, **あわむとぞおもふ** in the second. **Left/Right** choose a letter, **Up/Down** the next row, **A** writes it.
5. Choose **おわる** (end). If the answer is right, the game asks for a name again. This is the real name of your team.

There is a second riddle for another special team:

1. On the page with the eight boxes come to **バランス** exactly four times: press **Right, Down, Down**, then **Up, Down** three times.
2. Press **A**. The game asks **おののこまちの しものくは** ("the poem by Ono no Komachi").
3. Write **わがみよにふる** in the first line and **ながめせしまに** in the second, and choose **おわる**.

This is the same trick as in [Baseball Stars (U)](../../usa/a-e/baseball-stars.md), but the name here is Japanese.

Confirmed in the emulator: both answers were accepted. (The answers were written into the name by hand, not letter by letter.) How good the players are comes from the code.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $CF07, RESET $CBBD, IRQ $CF7A.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $D0B0. new `$91`/`$92`, held `$8F`/`$90`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: special teams

The same trick as in [Baseball Stars (U)](../../usa/a-e/baseball-stars.md), with a Japanese text: when entering the name of a new team, first move the cursor
**Down, Right, Left, Down, Down, Right** ($9C9F, table $9CC1), then enter the text stored at $9FAC. The new team gets special values ($A551).

The text is in the game's own kana codes: 00 = あ, 01 = い and so on, 20 = space, $80 added for the two dots.

| Where | Text |
|---|---|
| $9FAC | われてもすえに / あわむとぞおもふ |
| $9FBC | わがみよにふる / ながめせしまに |

Both are the second halves of poems in the collection Hyakunin Isshu (that is from general knowledge, not from the code).

Seen in MesenCE (26 December 2026): the six moves set `$0498` to $FE and the question すとくいんの / しものくは came. With the answer in the name buffer (written there by hand at `$6700`) おわる was accepted: `$0498` = $FD, and the game asked for the real name (ばらばら / いちばんず). A wrong answer led straight to the choice of the mark. The second question おののこまちの / しものくは came after the box バランス had been reached four times (`$0499` = 4); its answer set `$0499` to $84.
