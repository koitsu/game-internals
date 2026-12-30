# Isaki Shuugorou no Keiba Hisshou Gaku (J)

Isaki Shuugorou no Keiba Hisshou Gaku (Japan).nes

- MD5: 13a6d13db7eed3b058ae1f80169ecf0b
- SHA1: 9a24ab9912c694f4e824d56e59f6aeb456099f8c
- SHA256: 56dcaf31bd16ccc64ac299b1fea8964255c4512bacb382e4f638357d1c2ed6d1

## Secrets

### Sound test

1. If the opening is running, press **Start** once and wait for the title screen. There hold **A + B** on controller 2.
2. Press **Start** on controller 1.
3. In the sound test:
   - **Up** and **Down** choose the music (0 to 21), **A** plays it
   - **Left** and **Right** choose a sound effect (0 to 7), **B** plays it
   - **Select** stops

To leave it, press **Reset**.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C0DB, RESET $FFD9, IRQ $C234.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $C2F8. `$F7`/`$F8` new, `$F9`/`$FA` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test

**On the title hold A+B on controller 2 and press Start on controller 1** (bank 13 $8101, then $8269).

- Up and Down: music 0-21, A plays it
- Left and Right: sound effect 0-7, B plays it
- Select: stop

There is no way out except Reset.

Seen in MesenCE (26 December 2026): Start was pressed once to stop the opening; on the title that follows, the buttons open the sound test.
