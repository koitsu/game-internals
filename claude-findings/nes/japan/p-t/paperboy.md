# Paperboy (J)

Paperboy (Japan).nes

- MD5: 51a21e5e31242b406eb9ff83ae3a6045
- SHA1: 8bddf9f5d74ed1c227e10c68a712874575f1fb3d
- SHA256: ab737d9a0c2a2a94b2012b03dff219dda5f092227a72db8940cd44fad6a2f60d

## Secrets

### 7 lives

1. Wait until you play with your **last** paperboy.
2. Press **Start** to pause.
3. Hold the direction and press the button: **Up + A, Up + B, Right + B, Up + A, Left + B, Down + B, Down + B, Right + A**. After a wrong button start again.

You have 7 lives. It works once in a game for each player.

Confirmed: tried in the emulator.

### English or Japanese

**Select** changes the language on the title screen.

Not tried yet: this comes from reading the game's code.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $86B1, RESET $86FE, IRQ $86FD.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$0B`/`$0C` held, `$0D`/`$0E` new, `$0F` current player. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

Pause code: list $B1D5, compared at $B14C with $B0DD. $B155 wants bit 5 of `$B3` to be 0 and its low three bits to be 1, then sets them to $27. It uses the controller of the player whose turn it is. Language: $87B2 and $85B0, bit 6 of `$FE`.

Neither is in the American version.

Seen in MesenCE: `$B3` went from $09 to $2F.
