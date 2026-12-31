# Gun-Nac (J)

Gun Nac (Japan).nes

- MD5: dddc7f9becd3f999fc7d1dfa1ea9cc5d
- SHA1: 36e1b4d816669c19688bbd6851cca22c6ab52898
- SHA256: 6c107f9f9bd0ba4097177efcb09e2e30130c1899ab056d2f7e18dc571cd2d90a

## Secrets

### Control room

1. Hold **A + B** while you switch on or press Reset. A menu opens.
2. **Up** and **Down** choose a line, **Left** and **Right** change it, **Start** begins the game.

You can choose the difficulty, whether enemies shoot back when you hit them, and whether sprites or speed come first. In the line SOUND TEST **B** plays the number and **A** stops it.

Confirmed: tried in the emulator.

### Choose the area

In the control room set SOUND TEST to **5**. Now the line AREA can be reached with **Up** and changed, up to 8.

Confirmed: tried in the emulator.

### Money in the first shop

In the very first shop hold **Select + Left** while you close the last page of the welcome text with **A** or **B**. You have 10 dollars.

Confirmed: tried in the emulator. It works in the American version.

### Money turns into bombs

In a shop put the cursor on **4. END**, hold **Right** and press **Start**. From now on every 10 dollars you collect become a bomb.

Confirmed: tried in the emulator. It works in the American version.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $EF8F, RESET $E000, IRQ $F215.

Status: **from code; the control room and the area select were run in MesenCE, the rest was not.**

Pad routine: the controllers are read at bank 7 $E5D6. `$16` new, `$18` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

The secrets are those of the American version ([gun-nac.md](../../usa/f-j/gun-nac.md)), except the last one there: the DEATH / NON DEATH choice does not exist
here.

### Secret: control room

**Hold A+B while you switch on or press Reset** (bank 0 $8DEB, then $922F). A menu opens. Up and Down choose a line, Left and Right change
it, Start leaves and begins the game:

| Line | What you can choose |
|---|---|
| AREA | the area to start in, up to 8 (locked, see below) |
| SOUND TEST | 0-48 (hexadecimal). B plays, A stops ($92E7, $92F6) |
| GAME LEVEL | ストレスカイショウ (stress relief), ノーマル (normal), ハード (hard), スプラッタ (splatter) |
| タマノ ウチカエシ | whether bullets are shot back: ナシ (no) or アリ (yes) (`$4E`) |
| スプライト ユウセン / ソクド ユウセン | whether sprites or speed have priority (`$F1`) |

### Secret: area select

**In the control room set SOUND TEST to 5** ($9384). Then the line AREA can be reached with Up and changed. It is always
shown, but the cursor cannot change it with any other number.

Seen in MesenCE: with 5 the area went from 1 to 3; with 1 nothing changed.

### Secret: money

**In the very first shop hold Select+Left** (bank 0 $9AE3). Do it while you close the last page of the welcome text with A or B. You then have $10 of money (`$018E` = 10).

### Secret: the hidden end item

**In a shop put the cursor on 4. END and hold Right+Start** (bank 0 $9E9B).

**What it does: from then on every $10 you collect turns into a bomb** (bank 0 $9EAF, bank 1 $8FB6).

### Leftover: test screen

$9572 is a test screen opened with Up+Start, but only if the byte at $FFF9 is not 0. In this ROM it is 0.

### Read again in the code (26 December 2026)

The code confirms the sound test (B $92E7, A $92F6), the money (held buttons `$18` with Select and Left, and not Up, Down or Right: mask $33 = $22; once, `$32` bit 6) and the end item (`$32` bit 5).

To test: first shop, Select + Left held, A: `$018E` = 10. Shop, cursor on 4. END, Right + Start: `$32` bit 5 set.

Seen in MesenCE (26 December 2026): first shop, Select + Left held while the text was closed with A: `$018E` = 10; without them 0. Cursor on 4, Right held + Start: `$32` = $21 and the shop woman gives you, as a present, a converter that changes every 10 yen into a bomb. With Start alone the stage began.
