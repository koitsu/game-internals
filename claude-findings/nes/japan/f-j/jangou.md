# Jangou (J)

Jangou (Japan).nes

- MD5: 8c5156eee1b3d7a0e6a96397e21af9f6
- SHA1: e1de1fa7a7bbac0315f604beac74a6e296b89078
- SHA256: 30bfddf03f727124e2405620f34ae967a6185351a6e0b898fc73f2183627bfec

## Secrets

### Options while switching on

Hold **Start** and one of these buttons on controller 1 while you switch the console on or press **Reset**:

| Button | What you get |
|---|---|
| **A** | nothing in a new game (see below) |
| **B** | the computer players take much longer for each tile, and they can choose another one |
| **Up** | **erases everything that is saved**: the names and the list of results |

The **A** option is meant to let the computer play your tiles too. But the game switches it off again as soon as a new game starts, so it has no use there. When it was switched on by changing memory during a game, the computer did play for the player.

A and B were tried in the emulator. Whether the opponents also play better with B was not found out. Up is confirmed too: it erased the saved data in the emulator, and Start alone did not.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C003, RESET $FFD0, IRQ $FFD0.

Status: **read in the code; tried in MesenCE.**

Buttons: `$3A`/`$3B`, copy `$3C`. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bank 15 $F9E1: with bit 3 of `$3C` (Start) set, Up calls $C878 (new save data), A sets `$6022`, B sets `$6020`. Bank 15 $F718, at the start of a new game, sets `$6022` back to 0; `$6020` stays.

### Seen in MesenCE

Seen in MesenCE (31 December 2026): Start + A held through Reset gave `$6022` = 1, and it was 0 again when the tiles were dealt. The game then waited for the player as usual. With `$6022` = 1 written during the game, tiles were discarded for the player without any button. Start + B gave `$6020` = 1, which stayed. From the same deal the first opponent discarded another tile, and the second one needed more than 500 frames instead of less.

Seen in MesenCE (31 December 2026): a mark (5A) was written at `$7005` of the saved area. After Start + Up through Reset it was 00; after Start alone it was still 5A. $C878 clears `$6000`-`$7FFF` and then writes the first values again.
