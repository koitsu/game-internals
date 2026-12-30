# Meikyuu no Tatsujin - Daimeiro (J)

Meikyuu no Tatsujin - Daimeiro (Japan).nes

- MD5: 5ee5b166d63b8e152bf75d60b4978348
- SHA1: fa49aed818753b06985dd552f10b61f70af6f514
- SHA256: fbd23f1fb5c35c5da8df9023be47b0a8fbee40f09a6e5464f53f81cf5b9aee1b

## Secrets

### Sound test

1. On the title screen press **A, B, Up, Right, Down, Left, A, B**.
2. Press **Start**.
3. The SOUND TEST opens:
   - **Up** and **Down** choose the music (0 to 22), **A** plays it
   - **Left** and **Right** choose a sound effect (0 to 24), **B** plays it
   - **Select** stops the music

To leave it, press **Reset**.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C0C9, RESET $FFD9, IRQ $C236.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C2F6. new `$F7`, held `$F9`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test

On the title screen press **A, B, Up, Right, Down, Left, A, B** as the last eight presses, then **Start** (bank 3 $891C, table $892B).
A screen with SOUND TEST, BGM and EFFECT opens:

- **Up / Down** choose the music (0 to 22), **A** plays it,
- **Right / Left** choose the effect (0 to 24), **B** plays it,
- **Select** stops the music.

There is no way back except Reset.

Seen in MesenCE (26 December 2026): the code and Start open the SOUND TEST.
