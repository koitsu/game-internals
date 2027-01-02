# Nuts & Milk (J)

Nuts & Milk (Japan).nes

- MD5: 32870a9daa6fd7f9348d5a48fae4b1f7
- SHA1: 12655b634f79f387404a7ab319124ba2ffce8829
- SHA256: 28cacb1ba7c28f510f5e30fb96013dafdf48b11af90e2e39a7bd23f72dfe05d2

## Secrets

### The makers' hidden message

1. In play press **Start** to pause.
2. Hold **A + B + Select + Left on controller 1** and **B + Right on controller 2**.
3. Press **Start** on controller 1 and let go of Start only. Keep all the others held.

The text "VERSION 1 1984 05 29 BY KIKU" appears. Then the next round begins.

Confirmed: tried in the emulator.

### Skip a round

Press **Select** while you play, and let go. The next round begins at once, and you lose nothing.

If you press **Start** while you hold Select, you lose a life instead and the round begins again.

Confirmed: tried in the emulator.

### Clear the whole round in the editor

In the **GAME EDITOR** press **A + B** on **controller 2**. Everything that was built disappears, and you can start from an empty round. A + B on controller 1 does not do this.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $C0C0, RESET $C000, IRQ $FFF9.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: bank 0 $C11A. Held buttons of controller 1 in `$1A`, of controller 2 in `$1B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden message

In the pause hold **A + B + Select + Left on controller 1** and **B + Right on controller 2** (see "Read again" below). $C5BA then draws 32 characters from $C003: a hidden message of the makers.

### Read again: in the pause, not on the title

An earlier try on the title had no effect. The check is in the pause loop at $C549 (`$A7` = 0, `$24` = 0). $C5B4-$C5C4 wait until Start is released and then look at the held buttons once: `$1A` must be exactly $E2 and `$1B` exactly $41. The text goes to the screen at $21E0, then the program goes to $C2CB, which adds 1 to the round. Correction: this is not the title, as we wrote here before.

To test: in play Start, hold the six buttons, press and release Start: the text appears.

Seen in MesenCE (26 December 2026): round 1, Start, six buttons held, Start pressed and let go: VERSION 1 1984 05 29 BY KIKU on a black screen.

Seen in MesenCE (1 January 2027): after the text round 2 began.

### Skip a round, lose a life

Bank 0 $C559: Select in play stops the game. At $C563 it waits until Select is let go; then `$CF` = 1 and $C2CB adds 1 to the round (`$C4` or, for the second player, `$C5`). With `$CF` = 1 the page CONGRATULATIONS is left out (bank 0 $C7C8). If Start comes first, $DB52 takes a life (`$BE`).

Seen in MesenCE (1 January 2027): Select made round 1 into round 2 with the same 2 lives. Select + Start left the round at 1 and took a life.

### The editor

Bank 0 $E19F: A and B of controller 2 together call $E202, which fills the map at `$0600` with 0.

Seen in MesenCE (1 January 2027): the map was empty afterwards. A + B on controller 1 left it as it was.

### Two controllers, one player

In a game for one player both controllers move Milk (bank 0 $C641). The other uses of the buttons are the menu and the editor.
