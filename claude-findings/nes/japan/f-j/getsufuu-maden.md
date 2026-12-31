# Getsufuu Maden (J)

Getsu Fuuma Den (Japan).nes

- MD5: c461528449c73043fa1f0da7351bca63
- SHA1: 763608ba14c8734d952773c754c90e96e559637e
- SHA256: a413567542aab4cf27ff835fd390773455bb61f2af9711ad85043e0a9196033e

## Secrets

### Password that shows the ending

1. Go to the password screen.
2. Enter **おわりをみたいな** ("I want to see the ending") **twice**, 16 characters in all.
3. Press **Start** or **Select**. Do not confirm with A.
4. The ending plays.

Confirmed: tried in the emulator.

### Leftovers

Holding A on the title screen would give you all weapons and items, but the game takes them away again when you start. Some test functions of the developers are also left, but they cannot be used.

## Technical details

Mapper 23, 8x16K PRG, 16x8K CHR. NMI $C1FD, RESET $C27C, IRQ $C27B.

Status: **from code; the password was run in MesenCE.**

Pad routine: $C82D. `$F0` held, `$F2` new; both controllers are joined together.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: password that shows the ending

On the password screen enter these eight characters **twice**, 16 in all, and then press **Start or Select** instead of confirming with A:

**おわりをみたいな** (o wa ri wo mi ta i na, "I want to see the ending")

$BBF1 in bank 2 compares the 16 characters with the list at $BC07. If all are right, the game goes to state 7, the same state that the end of the game uses (bank 3 $B1E5).

The characters are stored as numbers ($44 $6B $67 $6C $5F $4F $41 $54). They were read as kana by taking the 46 characters in the usual order from "a" to "n", which gives a sensible sentence.

Seen in MesenCE: typed with these kana, the password is accepted. The ending plays: a dark island with a horned shape on it, daybreak, then the staff list.

### Leftovers that do nothing

- **All weapons and items:** if A is held while Start or Select is pressed on the title screen, $C886 marks all of them as owned. But starting a game or entering a password runs $C765 afterwards, which sets them back.
- **Test functions:** $D9BD would clear memory with A + B + Select, and change the area with A + B + Up and Select. The jump at $D9BA goes around it and nothing else was found that calls it.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $C4D7 | A and B on the same frame | skip the opening text |
| $C866 | Start | pause |
| $DD1C, $DD29 | Start, Select | choices after game over |
| $CBC3 | A, B | change weapon or item in the status screen |
| bank 5 $B68E, $B6D7 | Left, Right, A, B | shop |

### Reset

No button is read there. RAM is cleared.
