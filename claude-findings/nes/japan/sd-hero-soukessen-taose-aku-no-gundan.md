# SD Hero Soukessen - Taose! Aku no Gundan (J)

SD Hero Soukessen - Taose! Aku no Gundan (Japan).nes

- MD5: 3b2193589180127a9db966c3a216e9a7
- SHA1: 0ef1e7d61b850fce637246e122f031005c5a4e91
- SHA256: b0c3f438767200dfef3203a320619f4a89da69c5743c981bb7c216410ca4b3a4

## Secrets

### Change the hero at any time

1. In a stage press **Start** to pause.
2. Press **Up, Right, Down, Left, B, B, A, A**. A wrong button does no harm; just go on with the right one.
3. The game goes on by itself after the last button. Do not press Start, or it pauses again.
4. From now on every press of **Select** changes your hero into the next one.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E002, RESET $E005, IRQ $E008.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $E196. new `$F5`, held `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: change the weapon with Select

During the pause of a stage (Start) press **Up, Right, Down, Left, B, B, A, A** (bank 7 $F133, table $F19B). The game then goes on by itself.
From then on every press of **Select** in play goes to the next value of `$62` (0 to 15, bank 6 $A045 and $A354). It is the **hero in use**.

A wrong button does not spoil anything, the next right one still counts.

Seen in MesenCE (26 December 2026): the eighth button ends the pause by itself ($F146). Five presses of Select then set `$62` to 1, 2, 4, 5 and 6 (3 is skipped), and each time another hero with another name stood there.
