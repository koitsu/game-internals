# Indiana Jones and the Temple of Doom (U)

Indiana Jones and the Temple of Doom (USA) (Rev 1).nes

- MD5: 0cb9e9d7d15e6a21aed6afad9da37181
- SHA1: 68c5075364e6b060ac2f5074e22b38f8d506d918
- SHA256: 4e4e09694c63941a0f6867e2a0d4ad6488dfd41432c9668e5f3af0370f787b11

Indiana Jones and the Temple of Doom (USA).nes

- MD5: b9e41fadf7d23d170667c2f50e515bc5
- SHA1: 76109cf260425984284e0f2f39bbe2b3bf95d2f7
- SHA256: d12f502ad23c77f5cb14cf42cc1545f1dc3d19477a19a97fe5a1b6f767cb8fee

## Secrets

### Go on after Reset

After Game Over the game tells you to hold the A button to continue. It does not say that this also works after **Reset**, as long as you do not switch the console off.

1. Press **Reset** during a game.
2. On the title screen hold **A** (or **B**) and press **Start**.

You go on in the wave where you were, with the score and the weapons that you had at its beginning. In the first waves you begin again. Without A or B, you start from nothing.

Confirmed: tried in the emulator, with the wave, the score and the weapons set by hand before Reset.

### Freeze the game with controller 2

1. During play press **B on controller 2**. Everything stops, also the time, and the pause screen does not come.
2. Press **A on controller 2** to go on.

Confirmed: tried in the emulator.

Both secrets are the same in the two versions of the game.

## Technical details

Mapper 4, 8x16K PRG, 8x8K CHR. NMI $EC56, RESET $EBA4, IRQ $0000.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 7 $C754. Buttons in `$0C`, `$0E`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

`$0C` is controller 1 and `$0E` controller 2. Bank 7 `$D074` wants Up alone for four pictures (`$77`) before the hero does something. It is a normal move.

### Go on after Reset

Reset ($EBA4) looks for a mark of 11 bytes at `$043E` (the bytes at $E02A) and does not clear the memory if it is there. On the title, bank 0 $BBC7 tests `$0C` for A or B. With one of them $BBDA copies the saved values back (`$0130` to `$0134` into `$012B` to `$012F`, `$0138` into `$0135`); otherwise, or if the place `$17` is $0F or $90, $BC16 starts from nothing.

Seen in MesenCE (1 January 2027), `$17` = `$18` = $10, `$0130` = 5 and `$0139` = $12 by hand, then Reset. A + Start (Rev 1) and B + Start (first release): `$0136` = $12, `$012B` = 5, $BBDA ran. Control with Start alone: both 0, $BC16 ran.

### Freeze

Bank 0 $BCA7: B in `$0E` sets `$0107`, A in `$0E` clears it. This is skipped in the normal pause (`$0106`).

Seen in MesenCE (1 January 2027, Rev 1): with B the time `$0118` stayed at 61 for 120 frames; after A it went on. Control with the same buttons on controller 1: the time never stopped.

### Version: first release

Mapper 4, 8x16K PRG, 8x8K CHR. NMI $EC56, RESET $EBA4, IRQ $0000.

Same code for both secrets, at the same addresses.

The addresses above the version sections are those of `Indiana Jones and the Temple of Doom (USA) (Rev 1).nes`.
