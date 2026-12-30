# Lunar Ball (J)

Lunar Ball (Japan).nes

- MD5: 9127498b4eadb33e835e36cc693b340c
- SHA1: 311d08f220925ca039302c86d47535e78dc2d92a
- SHA256: 5f65bee3d2c56410987ebf250842f8927b89f6d0091f649fce6bc14a89abf831

## Secrets

### Another song at "game over"

1. Switch the console on.
2. Press **Reset** exactly **10 times**. Do not switch off.
3. Play until the game is over. Another song plays.

Confirmed in the emulator: the game chooses another song after 10 Resets, but not after 9 or 11. Nobody has listened to it yet.

The stage skip of the American version, Lunar Pool (58 Resets), is not in this version.

The rest of the game was only checked by a script, so other secrets may have been missed.

## Technical details

Mapper 0, 1x16K PRG, 1x8K CHR. NMI $FF20, RESET $E809, IRQ $FF1F.

Status: **from code; the Reset secret was run in MesenCE.** The Reset part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 0 $CD19. Buttons in `$0180`, `$0181`, `$0182`, `$0183`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: another song at "game over", by pressing Reset 10 times

1. Power on, then press **Reset 10 times**. Do not switch off.
2. Play until the game is over: another song plays.

How it works: the start-up code compares 16 bytes at `$0440` with a fixed text ($E84F). After power-on they do not match and `$5F` becomes 0; on a Reset they match and `$5F` goes up by one ($E85A). $F4F1 plays sound 8 instead of 16 when `$5F` is exactly 10.

Seen in MesenCE: at "game over" the game asks for sound 8 after 10 Resets and for 16 after 9 or 11. I checked the number, not the sound itself.

The American version, Lunar Pool, has the same secret. Its other Reset secret (58 times: stage skip) is **not** in this version: `$5F` is compared with nothing but 10.

### Button codes: none found by the scan

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.
