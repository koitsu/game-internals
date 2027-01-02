# Kero Kero Keroppi no Daibouken 2 - Donuts Ike wa Oosawagi!! (J)

Kero Kero Keroppi no Daibouken 2 - Donuts Ike wa Oosawagi!! (Japan).nes

- MD5: 67ad29407e2adeb4ea4c675b62c2abe6
- SHA1: 8dde1fd2fab8f0efceda36f3e18db5488ac6521c
- SHA256: 715e3291c37de231ce752617e36ef4600f3f95270cc69d07a97d9daa7f2456e0

## Secrets

### Choose the stage

1. On the title screen hold **Select** and press **Up, Up, Down, Right** on controller 1. A sound plays.
2. Start the game and begin a stage.
3. Press **Start** for the pause.
4. In the pause press **A** to go one stage up or **B** to go one stage down. You see no number, so count the presses.
5. Press **Start**. The game goes to the stage you chose.

Confirmed: tried in the emulator. The code itself was accepted in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C0BA, RESET $FFD0, IRQ $C201.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 7 $CA87. Held buttons in `$1C`, new ones in `$1D`. `$19` is not a button variable: it says in which part of the program the game is.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Stage select

Hold **Select** and press **Up, Up, Down, Right**. Bank 3 $AE05 compares the held buttons with the table $AE3C (`14 14 24 84`); a sound plays and `$042A` becomes 1.

Then bank 7 $DE5B lets you choose the stage: with Select **not** held, **A** raises and **B** lowers `$03B7` (0 to 12), and **Start** takes the new stage over. The code is entered on the title screen.

Tried in MesenCE: on the title the code is accepted (`$042A` changes; with Start it becomes $FF). After that A was tried on the map screen before stage 1 and in stage 1, without effect. Correction: bank 7 $DE5B lets A and B work only when Select is **not** held. The screen where this counts was not found. (Found: the pause, see below.)

### Read again in the code (26 December 2026)

**The missing step is the pause.** Bank 7 $DDB8-$DEAC is the loop of a stage. A new Start ($DDC2 to $DEAF) turns the pause `$03AF` on, and at that moment $DECD copies the stage number `$1F` to `$03B7`. Only while `$03AF` is not 0 the loop reaches $DE53, where the accepted code (`$042A` not 0) lets a new **A** raise and a new **B** lower `$03B7` (0 to 12), as long as Select is not held and `$041B` = 0. Start compares `$03B7` with `$1F`; if they differ the new stage begins ($DE9E to $E077).

`$041B` is not 0 in special parts of a stage; there it does not work. `$D9` = 1 (the demo) leaves the loop too.

To test: title code (`$042A` = 1), start stage 1, Start (`$03AF` = 8), A twice: `$03B7` = `$1F` + 2. Start: `$1F` = `$03B7` and the other stage begins.

Seen in MesenCE (26 December 2026): code on the title, stage 1, pause, A twice: `$03B7` = 2; Start: `$1F` = 2 and the map with the way to the next stages came. So the pause was the missing step.

The other uses of `$1C` and `$1D` are ordinary: walking and jumping (bank 6 $8034 to $8DD2), moving an arrow and choosing (bank 6 $B34F to $B550), and Start to go on (bank 7 $C3D1, $CE00, $CE85, $CF21, $D007 and $D1AF). Reset looks at no buttons.
