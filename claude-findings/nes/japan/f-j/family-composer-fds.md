# Family Composer (J) (disk)

Family Composer (Japan) (Disk Writer).fds

- MD5: dafa190561a2864c248e60f371f8bb35
- SHA1: 30dd0c8b2877acdb8b5dde86b1a6e802e080f440
- SHA256: 6472e4418076942cf032605a56f10b9396abff474673b37c063490025d80ba6f

## Secrets

### Test of the Disk System

Hold **Select + Start** and press **Reset**. Instead of the game a test page appears: "PRAM CRAM OK" and "PORT" with a row of digits. This is not a secret of this game but the test of the Disk System itself. The disk only holds a copy of the same program.

Confirmed in the emulator: the page was seen.

## Technical details

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at file 0 $E9F7, file 0 $EB35. Buttons in `$00`, `$01`, `$F5`, `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

File 1 is a copy of the system program of the Disk System; $EEBB there compares `$F7` with $30 and jumps to $F4CC. Nothing else in the game asks for two buttons together.
