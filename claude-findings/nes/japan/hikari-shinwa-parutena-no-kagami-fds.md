# Hikari Shinwa - Parutena no Kagami (disk)

Hikari Shinwa - Palthena no Kagami (Japan) (Rev 1).fds

- MD5: e3761242b3be50c25c6837b203100f75
- SHA1: bd9c5b936338be350dd20ba3b6d25730429750c6
- SHA256: f3e3a7b8e7bd4e9a84d768c6a588d0e66dca71b1d5a4b84360d9b50aea4fc9ff

## Secrets

### Haggle in a shop

The prices change once. They go down if you are strong enough for the world you are in, and up if you are not.

1. Go into the shop whose keeper says イラッシャイマセ ナンデモヤデス (the shop with three things) and hold **A** on controller 2.
2. Speak or blow into the microphone of controller 2.
3. If he says オキャクサンニハ カナイマヘンナ ("I am no match for you"), the prices go down. If he says ウルセイヤロウダ バカニスルナ ("You are loud! Do not make fun of me!"), they go up.

It works once per visit. The strength you begin with is level 0.

| World | Prices go down with | Prices go up with |
|---|---|---|
| 1 | strength level 1 or more | level 0 |
| 2 | strength level 2 or more | level 0 or 1 |
| 3 | strength level 3 or more | level 0, 1 or 2 |

The American version has the same trick, but there you hold A + B on controller 2.

Confirmed in the emulator for all three worlds. (The shop, the world and the strength were set there by hand.)

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at file 2 $89D4. `$F5`/`$F6` new, `$F7`/`$F8` held, `$73` microphone.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of Kid Icarus.

### Secret: haggle in a shop

**In a shop hold A on controller 2 and speak or blow into its microphone** (file 2 $99DE).

**What it does: the prices change once. They go down if you are strong enough for the world you are in, and up if you are not** ($9CF4-$9D20):

| World (`$012F` + 1) | Prices go down | Prices go up |
|---|---|---|
| 1 | strength level (`$0152`) 1 or more | level 0 |
| 2 | level 2 or more | levels 0 and 1 |
| 3 | level 3 or more | levels 0 to 2 |

The result is kept in `$04EC`: 1 = lower prices, 2 = higher. The American version has the same rule, but uses A+B on controller 2, because its
controllers have no microphone.

### Other checks

| Where | What it does |
|---|---|
| File 2 $ACE6, $AF54 | Title and file menu: Select, Start |
| File 2 $8D25 | Reads the microphone |

Seen in MesenCE (26 December 2026): in world 1, with the shop entered by hand (`$3B` = 5). A held on controller 2 with noise on the microphone set `$71` = 1. With strength level 0 `$04EC` became 2 and the keeper said ウルセイヤロウダ バカニスルナ; with `$0152` set to 1 by hand it became 1 and he said オキャクサンニハ カナイマヘンナ. A alone, without noise, did nothing.

Seen in MesenCE (26 December 2026): worlds 2 and 3, with `$012F` = 1 and 2 by hand. World 2: `$04EC` = 2 (higher) with strength 1, 1 (lower) with strength 2. World 3: 2 with strengths 1 and 2, 1 with strength 3.
