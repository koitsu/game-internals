# Moonball Magic (J) (disk)

Moonball Magic (Japan) (Disk Writer).fds

- MD5: 03079b875246c2be6c4c9528edfe806c
- SHA1: 35be0744f2fdca94549eade2717897d64d827e91
- SHA256: 98ada6b54c02aaf9321ee1f183ae0af6323a96231dc183cd0b64b96c13e2d194

## Secrets

### Lift the ball

1. Start the game from side A and wait until it asks for side B ("SET SIDE B").
2. Hold **B + Select + Start** (not A) while you put in side B. Keep holding until the table appears.
3. During play, hold **Up**: the ball rises, and both flippers stay up.

It works until you start the game again from the disk. Confirmed: tried in the emulator.

## Technical details

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at file 3 $6A9D. Buttons in `$40`, `$41`, `$42`, `$43`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

File 6. $6A93 reads one button into each byte: `$42` A, `$43` B, `$40` Select, `$41` Start, `$44` Up, `$45` Down, `$46` Left, `$47` Right.

- $60C5 waits for the disk (bit 0 of $4032), then $60CC reads the pad once: `$41` AND `$40` AND `$43` must not be 0 and `$42` must be 0; then `$10` = 1. $600B clears `$10` at the start.
- $6DCA: when `$44` (Up) and `$10` are not 0, every second frame takes 1 from `$2F` (vertical speed) and sets `$42` and `$46` (the flippers).

### Seen in MesenCE

With the buttons held during the change of disk `$10` = 01, and with Up held the height of the ball `$25` went from 0E to 0C to 09. Without the code `$10` = 00 and the ball stayed at 13.
