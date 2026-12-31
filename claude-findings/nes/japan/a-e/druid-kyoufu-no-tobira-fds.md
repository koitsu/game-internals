# Druid - Kyoufu no Tobira (J) (disk)

Druid - Kyoufu no Tobira (Japan).fds

- MD5: 4a894e9a99538498be80296a77128159
- SHA1: c3d9912603efaef76f000836491889c2c013a7c9
- SHA256: 2bf69697f34f6c59235e2e55c51716bf00bbae44dfddfeb4054e692b3a34d491

## Secrets

### Skip the wait at the end

The last screen of the ending waits about 30 minutes and then changes. With this combination it changes at once.

1. Finish the game and wait until the ending stands still.
2. Hold **A**, **B**, **Start** and **Up** on controller 1. Hold only these four.

It is not known what the changed screen looks like.

Not tried yet: this comes from reading the game's code.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **one secret found by reading the code.** Nothing was run.

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F8`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- File 5 (ENDING) $AE02: a loop reads the pads (`jsr EA1F`) and compares `$F7` (held) with `$D8` (A+B+Start+Up). If equal, it goes on at $AE30.
- Without the buttons a counter at `$ADFC`-`$ADFE` must reach `$01A5E0`. That is 108,000 frames, 30 minutes at 60 frames per second.
- $AE30 goes back to the loop unless `$07FF` is 0. Then it loads new sprite colours from $BE0A, shows the screen, and changes something with `jsr EC22` for up to 165 frames. After that the game stays there.
- File 24 (GAMEB) $ADF7 holds an old copy of the same lines. It is probably only a rest of the ending on the disk.
