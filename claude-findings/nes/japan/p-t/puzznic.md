# Puzznic (J)

Puzznic (Japan).nes

- MD5: 29caed4dd60437bc291127b533d74a70
- SHA1: c8233aa3fc687230bff9ebdf1d116a7f3564da9a
- SHA256: 30fa4a6bbe563ffc5cf66e0ee36f6e9dee02df8b1de4d38a721bbf6c344fe238

## Secrets

### Level select

1. Enter the password **FCPZ** for the ordinary game (160 levels), or **ZZ1C** for the Gravnic game (80 levels).
2. At the beginning of a level press **A** for the next level and **B** for the one before. **Start** plays it.

Confirmed: both passwords were tried in the emulator with A and B.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $85D6, RESET $8000, IRQ $8621.

Status: **read in the code; confirmed in MesenCE.**

Buttons: `$F5`/`$F6` new, `$F7`/`$F8` held. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Passwords: $E5B2-$E5E8, `$06FA` = 1; the level select is at $9D7C.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): both passwords typed with the buttons. A went from level 1-2 to 1-3, and B back to 1-2.
