# Famimaga Disk Vol. 1 - Hong Kong (J) (disk)

Famimaga Disk Vol. 1 - Hong Kong (Japan).fds

- MD5: 86f4a70b28bd7da547c8315197a4cfe8
- SHA1: b401fe92c86a0496a3f7247ba8738b69be120114
- SHA256: 86ebd1fb3b62e498899985d6d6f7f4fa746e6a50471cef15ae31bd1cffcdd669

## Secrets

### Boards without the usual order

Normally the game builds each board by a rule about which places may get the next tile. With this combination it puts the tiles in free places at random. Such a board may be impossible to clear.

1. Before the title picture has finished moving in, hold **A**, **B** and **Select** on controller 1. Hold only these three. You can hold them from the moment the game starts loading.
2. Let go when the title says PUSH START.
3. Play as usual. It stays on until you switch the console off.

Partly tried: the switch turns on in the emulator, and the game builds its boards without the rule. That such boards can be impossible comes only from reading the game's code.

## Technical details

Famicom Disk System image, 1 side. No mapper.

Status: **one secret found by reading the code, and partly tried in the emulator.**

Pad routine: the controllers are read at file 2 $9E7B. Buttons in `$E0`, `$E4`, `$E8`, `$EC`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- File 4 $B658 runs twice in the title animation, for 120 frames each. It sets `$D01A` = `$FF` in any frame where `$E0` is exactly `$E0` (A+B+Select). Nothing clears it again.
- File 4 $D01B makes the list of places where the next tile may go. With `$D01A` = 0 it asks $D35E, which wants a free place in the last row or next to a tile that is already there. With `$D01A` not 0 every free place counts.

Seen in MesenCE (26 December 2026): `$D01A` = `$FF` with the buttons held from power-on or from frame 600, and 0 without them. A board started after that was built without a call of $D35E.
