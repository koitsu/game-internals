# Digital Devil Story - Megami Tensei II (J)

Digital Devil Story - Megami Tensei II (Japan).nes

- MD5: 1bc9c10e96a3f102218b077c3ab6dd54
- SHA1: c466f4d78f384d32265b686e3e7ec5ba8c2df100
- SHA256: fdbe04275a6e34a05a39d75d32041faf4d9cc4e6203916533a4a33ab9b248da8

## Secrets

### All demons after the ending

You need two controllers.

1. Finish the game and wait at the end of the ending.
2. Hold **A + B + Up + Right** on controller 2 and **A + B + Select + Start + Up + Right** on controller 1.
3. All demons are shown one after the other with their level, H.P., M.P. and a result.

Confirmed: tried in the emulator, with the end of the ending started by hand. The other buttons alone, without controller 2, did nothing. That a button restarts the game at the end comes from reading the code.

### Shortcuts with controller 2

- **New hero, giving out the points:** hold **B** on controller 2 and press **A** on controller 1 to finish at once.
- **Entering the name:** the same buttons leave at once.
- **Messages:** hold **B** on controller 2 to skip the waits.

Confirmed: tried in the emulator. A name that you leave empty is filled in by the game. With B held on controller 2 all the time, pressing A again and again leads from the title to the first dungeon.

## Technical details

Mapper 19, 16x16K PRG, 32x8K CHR. NMI $F8BC, RESET $F800, IRQ $FE37.

Status: **from code; the shortcuts and the gallery were run in MesenCE.**

Buttons: `$0307`/`$0308` held, `$030B`/`$030C` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- Bank 14 $B627: `$0308` at least $C9 and `$0307` at least $F9, gallery $B65B.
- $A62A, $A83D and bank 5 $B498 test bit 6 of `$0308`. B on controller 1 at the start of a fight skips its opening ($A716).

Seen in MesenCE (30 December 2026): each A with B held on controller 2 left one name screen. After 52 presses of A with B held the game had passed the names and the points and stood in the first dungeon; without B, 60 presses only led to a name screen.

Gallery: the jump at bank 14 $A62A was changed in the emulator's memory to $D61F, the end of the ending. With the buttons on both controllers Dark Hero, Y.H.V.H, Satan, Lucifer and Beelzebub came with their values; with controller 1 alone the wait at $D624 went on.
