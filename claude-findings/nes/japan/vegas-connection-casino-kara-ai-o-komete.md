# Vegas Connection - Casino kara Ai o Komete (J)

Vegas Connection - Casino kara Ai o Komete (Japan).nes

- MD5: c5b9588bf1d1914274644ef1e857421a
- SHA1: a6cc86bcf8e1d7c024e0b93e9decd6875fbb66c9
- SHA256: c030660ea7313b8b79d070f8c1cfb6df802d3309d79741f697a290fccea62c9c

## Secrets

### Sound test

1. Hold **A + B** while you switch the console on or press **Reset**. A dark green screen with two numbers appears.
2. **Up** or **Down** changes the line.
3. **Right** and **Left** make the number of this line higher or lower (0 to 42).
4. **A** plays it. The two lines are two kinds of sound.

No way back was found; press Reset to leave. The text is dark blue on dark green and hard to read.

Confirmed: tried in the emulator, but the sound itself was not listened to.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C006, RESET $FF81, IRQ $FF80.

Status: **read in the code; tried in MesenCE.**

Pad routine: the controllers are read at bank 15 $C386. Buttons: `$14` held, `$16` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Sound test

Called once after Reset ($C0F0). Bank 15 $E492: `$14` = $C0 exactly (A + B) goes to $E4E8. `$011F` is the line, `$0120` / `$0121` the two numbers; the highest is $2A. A plays with $E467 (first line) or $E474 (second line).

Seen: $E4E8 runs with A + B held and does not run without; both numbers change.
