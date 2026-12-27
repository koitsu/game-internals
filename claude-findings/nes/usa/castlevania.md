# Castlevania (U) (PRG1)

Castlevania (USA) (Rev 1).nes

- MD5: a1b849f232781d0e929435df447822b5
- SHA1: 4e3ef47de86a941c37359bb3acfa5542a0fa7876
- SHA256: 5e859d77bc0e3a9f30a7c14d2637b9c2aae6ce19f6520a7c9b252a86974f7800

Castlevania (USA).nes

- MD5: 379de955af1c8f3ae231783831793b8a
- SHA1: b0f32ce093de3d741a8a4de7d7ee04ac6756c6e8
- SHA256: 5df6631baa3c979720df938807af5fb9101f1df7174dbbfc0d73ba0a31a99f82

## Secrets

No secret button code that works was found, in either version. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The older version (PRG0) still contains a stage skip on **Select** for the developers. It is switched off: pressing Select does nothing.

## Technical details

Mapper 2, PRG 8x16K, CHR RAM. NMI `$C052`, RESET `$C008`, IRQ `$C0BF`.
Status: **from code, not yet run.**

Pad routine `$C8CD`-`$C919`: new `$F5`, held `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

One check looks like a code but is not. `$B8AB` (bank 6) tests for all eight buttons at once
(`$F5` = `$FF` and `$F7` = `$FF`) and returns to the title. It runs only in the demo, just after
`$FEB3` has replaced the buttons with recorded ones, so it looks like the end-of-demo marker.

### Other checks

| Where | What |
|---|---|
| `$C91C` | Start / Select leave the title and demo |
| `$C847` | game-over menu, continue or end |
| `$CF46` | pause |
| `$CED0` | Left+Right held together becomes Right |
| rest | gameplay |

No passwords. Reset: no button check, no warm-boot signature seen.

### Version: PRG0

The older version (NMI, RESET and most of bank 7 lie at other addresses). Also no secret code that works.

**Leftover: a stage skip.** $CF61 tests **Select** (`$F5` bit 5): it sets the game state `$18` to 6 and adds 1 to the stage number `$28`, so it ends the stage
and goes to the next one. It works only while `$F4` is 0. Nothing in the ROM calls it, so pressing Select does nothing. Konami removed it in PRG1.

The pause check at $CEFC and the rest of the button code are the same as in PRG1.
