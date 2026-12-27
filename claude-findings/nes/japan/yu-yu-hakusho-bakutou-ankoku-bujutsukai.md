# Yu Yu Hakusho - Bakutou Ankoku Bujutsukai (J)

Yu Yu Hakusho - Bakutou Ankoku Bujutsukai (Japan) (Datach).nes

- MD5: d36dcc5d02af6261a3bcda450e0c1045
- SHA1: 01bddf02258eb16dca2187a97585c8beb4db5765
- SHA256: e8286be877a54d1f15171e56a753c677b2c2478a78431ce3cd11613c5d26ebbe

## Secrets

No secret that a player can use was found.

Two button checks are not fully understood: **Select + Start** goes back to the title in one part of the game, and holding **Start** and pressing **Select** leads to a screen whose purpose is not known.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 157, 16x16K PRG, no CHR ROM. NMI $C0B4, RESET $C001, IRQ $C17E.

Status: **from code.** Nothing was run.

Pad routine: the controllers are read at bank 15 $C967. Buttons in `$00`, `$82`, `$81`, `$43`, `$42`, `$45`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Select + Start in state $15 goes to the title. Start held + Select with `$0469` of 3 or more goes to state $7E (unknown).
