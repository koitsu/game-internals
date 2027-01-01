# Tsuppari Oozumou (J)

Tsuppari Oozumou (Japan).nes

- MD5: 8203754c9e1844deca3445003784e5ab
- SHA1: 185bc5fb11c65db3d1f5d4c9cce5b0388cb4bd92
- SHA256: 98ed9d4dc17b33d9d3d193ae632dceadce811f1d0112950663271da13f124e57

## Secrets

### Take off his loincloth

Your wrestler is on the left here. On the other side change Right and Left.

1. Hold on to the other wrestler and press **A + Right** three times. Each time, wait until the move is over.
2. When you are apart, hit him once with **B** alone.
3. Hold on to him again and press **B + Up**.

The other wrestler loses his loincloth. He turns pink, covers himself with his hands and leaves the ring.

These must be your last five moves, and each must really come off. What the other wrestler does in between does not matter.

Confirmed: tried in the emulator.

### Head first into the ground

1. Tire the other wrestler until his energy bar (体力) is low. The stronger you are compared with him, the less low it has to be.
2. When you are apart, hit him with **B** alone, three times. These must be three moves in a row; what he does in between does not matter. You must have made at least one other move before.
3. Hold on to him and press **B + Left** (**B + Right** if you are on the other side).

You throw him over your head. The screen flashes, and he stays stuck in the ring upside down, with his head in the ground. If only the energy is right, you get an ordinary throw.

Confirmed: tried in the emulator. The three slaps and the low energy were set by hand there; the last move was made with the buttons.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8050, RESET $8000, IRQ $8050.

Status: **read in the code; confirmed in MesenCE.**

Pad routine: the controllers are read at bank 0 $80F2. Buttons in `$0304`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

- `$0345` is the number of the move. Bank 0 $8620 keeps the last five of each wrestler at `$052C`, and how many there are at `$052B`.
- $98F6: when there are five and they are the same as 02 02 02 00 04 ($9C87), `$0344` = 7, the other wrestler gets `$76` = 3F and the usual check of the attack is skipped.
- A second list, 00 00 00 05 ($9C8C), is compared with the last four moves at $98C2, when move 5 is made; it sets `$0344` = 5. The check is reached only in one of the outcomes of move 5 ($9AAD). $85A3-$85AD chooses this outcome when the energy of the other wrestler (`$79` or `$A5`, at most $40) is not higher than a limit at $B35A: $38, $20, $10 or $04. The entry comes from the table at $B343, by the difference between two values of the two wrestlers ($8564-$8572).
- Moves: $8990 compares the buttons with a list. Holding each other ($B1ED): B + Up = 4, B + Right (also with Up or Down) = 3, A + Right (also with Up or Down) = 2, B + Left = 5. For a wrestler who looks to the left, $8983 turns Left and Right around. Move 0 is the slap, set when it hits ($91A3).

Seen in MesenCE (31 December 2026): with buttons only: the moves 2, 2, 2, 0, 4 of player 1 with a move 3 of the other wrestler in between, and $9914 ran. With the list 2, 2, 2, 0 written by hand and B + Up the pictures were looked at; with 2, 2, 0, 0 B + Up was an ordinary throw. With the list 3, 0, 0, 0 written by hand and B + Left (move 5) $98E9 did not run, because the energy was too high. With the same list and `$A5` = 4 $9AAD and $98E9 ran, and the other wrestler was stuck in the ground; with 3, 0, 2, 0 and `$A5` = 4 only $9AAD ran, and it was an ordinary throw.
