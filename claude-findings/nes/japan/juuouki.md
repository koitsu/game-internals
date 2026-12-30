# Juuouki (J)

Juuouki (Japan).nes

- MD5: 689c6faed4cf6cebaf971c1a4b095b88
- SHA1: 21eb7e8278a309d5d55468fa50f7690d4364ced9
- SHA256: e0e01d33ac3b6fc87369466ddef4b3401a0adf8ca84d1149b508c013e29354ff

## Secrets

### Sound test

1. Hold **Down** and switch the console on or press **Reset**. Hold it from before the start.
2. Wait until the title picture has come in completely.
3. Hold **Up** and press **Start**. Keep both held.
4. SOUND SELECT appears on the title:
   - **Up** and **Down**: choose a number from 1 to 40
   - **B**: play
   - **A**: stop

To leave it, press **Reset**.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $E002, RESET $E005, IRQ $E008.

Status: **from code; the sound test was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $E132. `$F5` new, `$F7` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Altered Beast.

### Secret: sound test

1. **Hold Down while you switch on or press Reset** ($D5FD). `$B3` becomes $FF.
2. **When the title picture is there, hold Up and press Start** ($D749, then $D78C). Keep both held.

The sound test is at $DD53: Up and Down choose a number from 1 to 40, B plays it, A stops. There is no way out except Reset.

The game looks at Down in one single frame, so hold it from before the start.

Seen in MesenCE: the line SOUND SELECT appears on the title. Start pressed too early, while the title was still coming in, did nothing.
