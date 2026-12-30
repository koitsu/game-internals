# Guevara (J)

Guevara (Japan).nes

- MD5: e4a61859481cdbbf749ecbada126c9be
- SHA1: b5718649395dfe04c3a5da353bcd2d55fead41c6
- SHA256: 21451ff3f30766cb09b41519172efd1298dcba96eb8ebd9cd9af968d84fe2e1a

## Secrets

### Choose the area

1. Press **Start** until the menu ONE PLAYER MODE / TWO PLAYERS MODE is there.
2. Hold **A** or **B** and press **Start**. A screen named CONSTRUCTION opens.
3. On the line START FROM 1ST AREA **B** goes one area up and **A** one down (from the 1st to the 9th). **Select** goes to the line with the level, EASY or NORMAL, which **A** changes.
4. Press **Start** to begin.

Confirmed: tried in the emulator.

### Come back into the game

1. Start a game in the normal way, not with the area choice.
2. When you are out of the game and the other player is still fighting, hold **A + B** on your own controller, and nothing else.
3. You come back beside the other player with new lives and a score of 0.

You can do it as often as you like. A second player can also join a game for one player this way.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C7F1, RESET $C000, IRQ $C85C.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 7 $F6D3. `$14`/`$15` new, `$0C`/`$0D` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Guerrilla War.

### Secret: choose the area

**On the title hold A or B and press Start** (bank 5 $A127). A screen lets you choose the area and the difficulty.

### Secret: come back into the game

**When you are out of the game, hold exactly A+B on your own controller** ($CEA6).

You come back beside the other player with 5 in your lives counter (`$28`) and a score of 0. The other player must be alive and in the field. You can do it as
often as you like, and a second player can also join a one-player game this way. It does not work in the demo.

### Leftover: jump from area 4

$C96B: A+B+Up on both controllers in area 4 leads to state $14. Nothing calls this code.

### Read again in the code (26 December 2026)

**Area choice:** at bank 5 $A127 Start must be a new press, A or B held (`$0C` and $C0 not 0). Then $A13B.

**Coming back:** bank 7 $CEA6 is called from $CBD0 for each player who is out. Conditions: held buttons `$0C,x` exactly $C0; `$65` = 0; the state `$0540` of the partner is 1, 2, 4 or 5. A normal start clears `$65`; the way through the area choice does not, so after it the trick may fail. Result `$28,x` = 5, score 0.

To test: (1) title, A held, Start: the choice screen of $A13B. (2) game for one player (normal start), controller 2 holds A + B: `$29` = 5.

Seen in MesenCE (26 December 2026): A + Start and B + Start in the menu for one or two players opened CONSTRUCTION. A changed 1ST to 9TH, B back to 1ST; Select and A changed EASY to NORMAL. START FROM 4TH AREA was chosen with three presses of B, and the game began in another place, beside a lake.

Seen in MesenCE (26 December 2026): game for one player (`$0541` = 0). A + B held on controller 2: `$0541` = 1, `$29` = 4 or 5, and the second soldier stood beside the first and could walk. Also with a second player who was taken out by hand (`$0541` set to 0): he came back. `$65` was 0. In the demo any button only leads to the title.
