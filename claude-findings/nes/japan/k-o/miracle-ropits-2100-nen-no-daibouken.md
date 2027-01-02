# Miracle Ropit's - 2100 Nen no Daibouken (J)

Miracle Ropit's - 2100 Nen no Daibouken (Japan).nes

- MD5: 2c20c54fe999bffb9bb60026f45c2306
- SHA1: 09c1794e705aec8a19906c5f4218eeb97ac7306d
- SHA256: 3bd22b3e9f0489d20b5e699d1a835ffd48a79d74fe9defb0421bcddd17520e87

## Secrets

### Continue after GAME OVER

1. In this game you must have taken at least one extra life (the item that gives one more life).
2. Lose all your lives. GAME OVER comes with music.
3. While the music plays, on your own controller, go through these steps **without letting go of everything**: press **A**, add **B**, add **Up**, change Up to **Down**, let go of Down, let go of A (so only **B** is held), let go of B.
4. Wait until the music ends. You play on with 3 lives.

Confirmed: tried in the emulator.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $C0C9, RESET $C008, IRQ $61E3.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 7 $C2F7. Buttons in `$41`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Continue code

Without ever letting go of everything, go through these states on the D-pad and buttons: **A** - **A + B** - **A + B + Up** - **A + B + Down** - **B** - **nothing** (table `80 C0 C8 C4 40 00`, bank 7 $CA0A). It works for both controllers.

It sets `$CB` (player 1) or `$CC` (player 2) to 3. $C711 counts these numbers down for each life or continue, so it gives you three more. Which of the two was not proved.

### Read again: where the code counts

Bank 7 $C9E0 shows GAME OVER for one player (called from $C71C-$C770 when `$CB` or `$CC` reaches 0) and reads the held buttons `$41`,x while the music plays. Progress is in `$52`,x. Other states in between are ignored, there is no reset to the start. So "let go of Down" (A + B again) does no harm.

At $CA13 it needs `$06E0`,x other than 0. The only place that sets it is bank 2 $B885: you touch the extra life (sound $12, `$CB` + 1). $C5AC clears it at the start of a game. At the end of the music `$CB`,x = 3 and the game goes on. It is a continue, not three more lives: `$CB` is 3 at every normal start, which is why an earlier test on other screens saw 3 with and without the code.

To test: `$06E0` must be $FF (take an extra life). On GAME OVER the six states of `$41`: 80 C0 C8 C4 40 00: `$52` = 6, then `$CB` = 3 and play goes on.

Seen in MesenCE (26 December 2026): the last life and the mark for the extra life (`$06E0` = $FF) were set by hand. At GAME OVER the six steps with controller 1: `$52` = 6, and after the music `$CB` = 3 and the game went on.

The other uses of `$41` are ordinary: Start on the title and for the pause ($EE7E), Select to change the number of players ($C50B), and Start or Select to leave the demo ($C56D). Reset ($C008) looks at no buttons; it only keeps the scores when `$AC` and `$AD` are still $14 and $22.
