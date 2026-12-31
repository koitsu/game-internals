# Mouryou Senki Madara (J)

Mouryou Senki Madara (Japan).nes

- MD5: ddc2b04d74e75c6492e8bb8d90a3c833
- SHA1: e6b6a78a78116223f14903158e813f0ed7cdbcf3
- SHA256: ff920b007fa3678f9f99615231cf130c16b60b0f1fccf92ee64ffd9863627ff5

## Secrets

### Sound test

1. On the title screen press **Down, Down, Up, Up, Right, Left, Right, Left, A, B**.
2. The screen goes black with only the KONAMI logo. This is the sound test; the number is not shown:
   - **Up** and **Down**: change the number
   - **B**: play
   - **A**: stop

After a wrong button the code does not work until the title screen comes again. No button that leaves the sound test was found.

Confirmed: tried in the emulator.

## Technical details

Mapper 26, 16x16K PRG, 32x8K CHR. NMI $E8CB, RESET $E84D, IRQ $EACC.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $E534. new `$F6`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test

On the title screen press **Down, Down, Up, Up, Right, Left, Right, Left, A, B** (bank 13 $86C9, table $86F3). A sound test opens (bank 0 $BB31):

- **Up / Down** change the number (`$7F92`, $2F to $55),
- **B** plays it, **A** stops the sound.

A wrong button blocks the code until the title screen comes again. I found no button that leaves the sound test.

Seen in MesenCE (26 December 2026): the sound test opens. Up and Down change `$7F92`. The screen shows only the KONAMI logo, not the number. The title screen is there for about 13 seconds before the opening goes on.
