# Castlevania II - Simon's Quest (U)

Castlevania II - Simon's Quest (USA).nes

- MD5: 87dae73b0c4c8fdeba8cf4209df87e2c
- SHA1: 5cff70f8313a5ea9058e53ce933c02175e1275cb
- SHA256: 22ac359d66da2df940c9c309c8b1e29d0650700a58a9abd2ed5045d56a8c14dd

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

There are no special passwords either: the game compares no password with a fixed word.

## Technical details

Mapper 1, PRG 8x16K, CHR 16x8K. NMI `$C046`, RESET `$FFD0`, IRQ `$C096`.
Status: **from code, not yet run.**

Pad routine `$C453`-`$C4AE`: new `$F5`, held `$F7` (pad 1); `$F6` / `$F8` (pad 2, not used).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

### Passwords

Entry `$AB0C`, check `$AD16`-`$AED7` (bank 4). 16 characters become ten bytes, scrambled with one
of 16 tables (`$B228`). They are accepted when the checksum matches and every value is in range.
**No password is compared with a fixed word**, so there are no special ones.

They hold the level (`$8B`), day (`$83`), laurels and garlic (`$4C`, `$4D`, at most 8), items
(`$91`, `$92`, `$4A`) and weapon (`$0434`).

### Other checks

| Where | What |
|---|---|
| `$C2E8` | title menu |
| `$C378` | game-over menu |
| `$C4AF` | Start / Select on the title and demo screens |
| `$D320`-`$D33E` | pause and status screen |
| rest | gameplay |

Reset clears all RAM; no button check, no warm-boot signature.
