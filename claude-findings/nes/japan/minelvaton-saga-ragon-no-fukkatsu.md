# Minelvaton Saga - Ragon no Fukkatsu (J)

Minelvaton Saga - Ragon no Fukkatsu (Japan).nes

- MD5: 62e31e283c60eb65cb0488142c86c7b9
- SHA1: ea681b2da5d30db3842bce406e5fc2d3dae00323
- SHA256: ff92b8d7647f0978b5e5c321d199e2a0ddc24facd7de07e22dc6c3a6930126b5

## Secrets

### Walk faster and meet no new enemies

1. On the title menu press **Up, Up, Down, Left, A, Left, Right, Down, Down, B**. These must be the first and only buttons you press there. (Select does not count.)
2. Press **Start**. A sound plays.
3. In the game, outside battle, press **Start** alone to switch it on. A sound plays. You now walk about twice as fast, and new enemies should not appear.
4. Press **Select** alone to switch it off.

Confirmed in the emulator: the hero walks faster. That no new enemies appear comes from the code; only the first town was visited.

## Technical details

Mapper 80, 8x16K PRG, 16x8K CHR. NMI $F447, RESET $F1CE, IRQ $F1CE.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: see below. `$07`, `$08`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: fast walking without new enemies

On the title menu press **Up, Up, Down, Left, A, Left, Right, Down, Down, B**, then **Start** ($F254, table $F32F). A sound plays and `$049E` = $FF. From then on, outside battle:

- **Start** alone switches it **on** (with a sound),
- **Select** alone switches it **off** ($F5C2, `$049D`).

While `$049D` is not 0, $F5E9 uses the walking routine $F668, which moves the picture 8 dots at a time, and $CEA2 skips the code that puts a new enemy on the map.
An earlier version of this file said that you can walk through walls. That was wrong.

They must be the first and only presses on that menu; Select itself is not recorded.

Seen in MesenCE (26 December 2026): in the first town `$049D` = FF after Start and 00 after Select. With it the hero made two steps in the time of one, and stopped at the same walls as without it. In 13 steps the code for new enemies ($CEA9) ran 0 times; without the code it ran 13 times.
