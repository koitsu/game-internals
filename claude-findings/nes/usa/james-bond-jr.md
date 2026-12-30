# James Bond Jr (U)

James Bond Jr (USA).nes

- MD5: b93ad8a684b65493c13589cccb00e324
- SHA1: 8d30594ae9f3a352ab826b7dae4cdc6a8e83851d
- SHA256: 73f2132917a651f320fc434776c955215a26242641606984f3ab0bec7c6412d0

## Secrets

### Secret passcodes

1. On the title screen press **Select**. The passcode screen appears.
2. Choose a digit with **Left** and **Right**, change it with **Up** and **Down**.
3. Enter one of the codes below and press **Start**.

| Code | What you get |
|---|---|
| **012345** | Sound test. **Left** and **Right** choose the song, **Start** goes back. |
| **181287** | 99 lives and 99 of your items |
| **170167** | 99 of your items and changed weapon values, normal lives |
| **200888** | 99 of your items and other changed weapon values (effect not certain) |
| **888888** | The names of the makers |

After 181287, 170167 and 200888 the title screen comes back. Start the game there as usual.

These codes begin the game at a mission: 000000, 033481, 258600 and 320370 (first to fourth), and 113674, 136547, 873014 and 687012 (first to fourth, probably a later part of the same mission).

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $C432, RESET $FD61, IRQ $C424.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $CD40. Buttons in `$62`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: passcodes

Passcode screen at bank 0 $9508. The entered digits (0 to 8) are compared with the 13 codes at $9865 (offsets at $9858); the number of the code goes to `$0659`.

- 012345: $969A, sound test, song 0 to 10 in `$065A`.
- 888888: $973A, "DESIGNED AND PROGRAMMED BY".
- 181287: `$03EE` = 1: `$042C` = 99 (lives), `$040F` and `$0410` = 99, `$01F9` to `$01FC` = 9.
- 170167: `$03EE` = 2: the same items, `$0412` = 99, `$0611` = 7, `$0612` = 4.
- 200888: `$03EE` = 3: the same items, `$0611` = 0, `$0612` = $D0.
- 000000, 033481, 258600, 320370: `$9F` = 0, 1, 2, 3 with `$03EF` = 0.
- 113674, 136547, 873014, 687012: `$9F` = 0, 1, 2, 3 with `$03EF` = 1.

After the three item codes $9632 brings the title text back.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

### Words compared with memory

Most of these are marks that show if the memory survived a reset (kept high score) or belongs to this game:

- bank 0 $BECD: "euro"

Seen in MesenCE (26 December 2026): typed with the controller: 012345 opened the sound test, 888888 the names of the makers (DESIGNED AND PROGRAMMED BY CHRIS SHRIGLEY ...), 181287 gave 99 lives instead of 6 (`$042C` = $63) and 99:99 on the clock. 170167 and 200888 set `$03EE` to 2 and 3 and the title came back; with 170167 there were still 6 lives. In a normal game the item counter also shows 99, so nothing was seen of the extra items. 033481, 258600 and 320370 began missions 2, 3 and 4 (`$9F` = 1, 2, 3), 113674 the first one (`$9F` = 0). 000000, 136547, 873014 and 687012 were not tried. A digit only goes up from 0 with Up; Down from 0 does not give 9.
