# Air Fortress (U)

Air Fortress (USA).nes

- MD5: 7bac663236aa7420250a134c1372a98a
- SHA1: 9c98e6f75912a65f8cb4dd4fa1c2659184baf08d
- SHA256: 3bfb11d415aa711798b818530222d6d10dc7d79d149f3be0909a5b1f04fd376b

## Secrets

### Passwords for every fortress and the second quest

Choose CONTINUE on the title screen and enter one of these. With **ABE4** you can play the harder second quest without finishing the first.

| Fortress | First quest | Second quest |
|---|---|---|
| 1 | (just start) | **ABE4** |
| 2 | **I8TA** | **11NA** |
| 3 | **KA91** | **8AJI** |
| 4 | **6KAI** | **TOBI** |
| 5 | **8NYU** | **NDA4** |
| 6 | **2APP** | **MA1K** |
| 7 | **OS85** | **DOMO** |
| 8 | **SUGA** | **7NDA** |

Confirmed: all 15 were tried in the emulator.

### Other secrets

No button code was found.

## Technical details

Mapper 1 (MMC1), PRG 8x16K, CHR 4x8K. Fixed bank 7. NMI $D1C8, RESET $C000, IRQ $C0BA.

Status: **from code; all 15 passwords were run in MesenCE.**

Pad routine $D6AF: held `$08` / `$09`, new `$0A` / `$0B` (pad 1 / pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
No code was found that uses pad 2.

### Passwords: fixed list, including a second quest

Screen $9930-$9A6C (bank 0). The four characters are compared with a fixed table at $9A83 holding
only 15 entries. Entry number X sets `$45` = X & 7 (fortress - 1) and `$C7` = X & 8 (second quest).

| Fortress | First quest | Second quest |
|---|---|---|
| 1 | (START) | `ABE4` |
| 2 | `I8TA` | `11NA` |
| 3 | `KA91` | `8AJI` |
| 4 | `6KAI` | `TOBI` |
| 5 | `8NYU` | `NDA4` |
| 6 | `2APP` | `MA1K` |
| 7 | `OS85` | `DOMO` |
| 8 | `SUGA` | `7NDA` |

`ABE4` therefore starts the second quest without finishing the first. Normally it begins after the
first ending ($92F8-$937A), with a message saying the fortress has recovered, become more
destructive and is attacking the planet Farmel (text $91DB).

Seen in MesenCE: `ABE4` starts fortress 1 and `DOMO` fortress 7, both with `$C7` = 8 (second quest).

The GAME OVER screen ($95CA) shows passwords from this same table. There are no extra words.

### Leftover check in the reset code

$C0A1-$C0AF compares `$CA-$CF` with the text `URAMEN` ($C0B4) and sets `$C7` = 1 on a match.
"Uramen" is Japanese for "reverse side", so it looks like a developer switch for the second quest.
No code was found that writes that text, and starting a game overwrites `$C7` ($9A61).
It does not appear usable with a controller.

### Other input checks

- Title $810C-$8126: Select switches START/CONTINUE, Start confirms.
- $991F: CONTINUE resumes directly if a game was played since reset (`$C8`), else asks for a password.
- Intro $D221: Start or Select skips.
- In play: Start pauses $CC65; A/B fire $AA82, bank 2 $9E1B and $9E2B.
- Bank 2 $A397: standing on a lift, Left or Right steps off it; Up or Down ($A3B4) rides it, if it goes that way.
- No button sequence was found.

### Reset

Clears $6000-$66FF and `$C8`. Apart from the `URAMEN` check there is no Reset trick.

Seen in MesenCE (26 December 2026): the other 13 passwords start the fortress in the table (`$45` = fortress - 1; "YOU ARE APPROACHING THE 2ND AIR FORTRESS" and so on), with `$C7` = 0 in the first column and 8 in the second.
