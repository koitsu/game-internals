# Star Soldier (J)

Star Soldier (Japan).nes

- MD5: 54d8855cffbad81c654b22f3ce172863
- SHA1: 9e5c4820be045d5d84fbcde3fdfa1e2b96a4ebf8
- SHA256: 2ed9fc0eb90deace5ea7cb5f0b0bf71593fe4b06d36f91f2a837f1c007ab3f72

## Secrets

### Start with the strongest weapon

Every stage and every life begins with the strongest weapon and a shield that takes 5 hits. You need both controllers.

1. On the title screen press **Select exactly 10 times**.
2. Hold **Up, Down, Left, Right, A and B** all at once, shared between the two controllers. For example **Up + Left** on controller 1 and **Down + Right + A + B** on controller 2. Do not hold Select, and make no noise into the microphone.
3. Press **Start** on controller 1. The title screen comes back. That means it worked.
4. Press **Start** normally to play.

Confirmed: tried in the emulator.

### Harder second round with the microphone

This works only on the Japanese version, because the NES has no microphone.

1. On the title screen press **Select 4 times**.
2. Hold **A, B, Select, Left and Right** all at once, shared between the two controllers. Hold Select on controller 1. This is the fifth press of Select.
3. Make noise into the microphone of controller 2 and press **Start** within a second.
4. The title screen comes back. Press **Start** normally to play the second round.

It stays on after Reset. Doing it again switches it off.

Confirmed: tried in the emulator. That the round is harder comes from reading the code.

### A second weapon in stage 6

The hidden brick that gives BONUS 40000 and a long thin beam is also in this version. [The American write-up](../../usa/p-t/star-soldier.md) says where it is.

Not tried yet in this version: the same code is in the game, and it works in the American version.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $9F7D, RESET $800A, IRQ $800A.

Status: **from code, compared with the American version; the two title codes were run in MesenCE.**

Pad routine: the controllers are read at bank 0 $A06F. Buttons in `$15`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

All 32 places named in the American write-up are in this ROM too. `$15` combines both controllers; `$74` counts Select on the title.

- $B394: `$74` = 10, `$15` = `$DF`, `$7C` = 0 (no noise): toggles `$73` (strongest weapon).
- $B38E: `$74` = 5, `$15` = `$F3`, `$7C` not 0 (noise in the last 60 frames): toggles bit 1 of `$C9` (second round).
- A hidden target in stage 3 needs the microphone and should give faster fire here (from the American write-up; not tried).

Seen in MesenCE (26 December 2026): first code: `$73` = 1, then weapon `$3C` = 3, shield `$3D` = 5, `$7A` = 1. Microphone code: `$C9` = 2, and still 2 after Reset. With five presses before holding Select (six in all) it did not work.
