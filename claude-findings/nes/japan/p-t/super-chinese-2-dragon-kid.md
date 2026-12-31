# Super Chinese 2 - Dragon Kid (J)

Super Chinese 2 - Dragon Kid (Japan).nes

- MD5: ec1556c83cc3c1449608db715ec7bb6a
- SHA1: a34c2ca8f86b999131ad2ea165f60470b2cba3af
- SHA256: d04f1c5ca72ab770ac86267fc0d6a2764a8d2c47c9932ff2668f7a34d92b0375

## Secrets

### Test mode: walk through walls, no harm

Hold exactly **A + Select + Start + Right** and press **Reset**; keep holding for a second or two. Nothing is shown, but until the next Reset:

- while you hold **Select** you walk through houses, trees and walls;
- while you hold **Start**, by the code, the things that normally happen where you walk do not happen;
- by the code you begin the action scenes with a protection against enemies; how long it lasts was not checked.

Partly confirmed: in the emulator the mode was on, and with Select held the hero walked on where he otherwise stops. The other points come from the code only.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $ED6E, RESET $E307, IRQ $EC7C.

Status: **read in the code; tried in MesenCE.**

`$28` held. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Bank 5 $80AE, right after Reset: `$28` = $8D is stored in `$7C`. Nothing clears it but Reset.

- $8A67: with `$7C` set, Select held makes the test for solid ground always pass.
- $B50F: with `$7C` set, Start held skips the routine for the events of the map.
- $9404: `$7C` is copied to `$04B4` and `$04BC`, taken for the protection of players 1 and 2.
- $B5A4: with `$7C` set, one more way to leave is open.

The American version (Little Ninja Brothers) has the same mode at slightly other addresses. Super Chinese 3 does not have it.

### Test notes

After Reset with the buttons `$7C` = 8D, also later in the game; without Right it was 0. Two runs with the same steps, Select held in both: with the mode the hero passed the houses and left the town.
