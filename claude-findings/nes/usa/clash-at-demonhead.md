# Clash at Demonhead (U)

Clash at Demonhead (USA).nes

- MD5: 3bc29303a3c466c1530d9e121ba764a3
- SHA1: 175d58dc6d236734d1ffc5c239f2f20a8b71fe1d
- SHA256: 699debe720eec8b4334f035aea506bf134a0afb2987948c683dace687ff10b61

## Secrets

### The secret password

You get everything: the most money, all five powers, three of every shop item, both special items, and nearly all progress in the story.

1. Go to the password screen.
2. Enter **TENSAIWAWASURETAKOTOWOOMOIDASU** (30 letters, no spaces).

It is Japanese: TENSAI WA WASURETA KOTO WO OMOIDASU, roughly "a genius remembers what was forgotten".

Confirmed: tried in the emulator.

### Leftover

A menu of the developers for choosing the route is still in the game, but it cannot be opened with the controller.

## Technical details

Mapper 1, PRG 8x16K, CHR 16x8K. NMI `$FF00`, RESET `$C100`, IRQ `$FF00`.
Status: **from code; the secret password and the leftover debug menu were run in MesenCE.**

Pad routine `$FF90`: held `$26`, new `$28` (pad 1).
Bits are reversed: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### 1. Secret password: TENSAIWAWASURETAKOTOWOOMOIDASU

```
TENSAI WA WASURETA KOTO WO OMOIDASU
```

Type it without spaces; it fills all 30 letters of the password screen.
It is Japanese: roughly "a genius remembers what was forgotten".

`$A5D5` (bank 6) compares the 30 letters with a list at `$A7DB` **before** the normal password check.
On a match it skips the checksum and loads a ready-made game state (`$A7F9`):

| Variable | Value | Meaning |
|---|---|---|
| `$9A`/`$9B` | 9999 | **$**, shown as $99990: money (what the shop at `$BB7C` subtracts from) |
| `$9C`/`$9D` | 999 (the maximum) | **FORCE**: the points that unlock powers at 200, 300, 400 and 500 (bank 6 `$ABBE`) |
| `$0511` | `$1F` | all five powers |
| `$9E` | 99 (the maximum) | **GOLD** |
| `$04E7`-`$04F2` | 3 each | all 12 shop items, three of each (the maximum) |
| `$04F3`, `$04F4` | 1 | both special items, each raising maximum health |
| `$9F` | 40 | **POWER**: health |
| `$057C`+, `$05BE`+ | nearly all bits set | progress and collected-item flags |
| `$0322` | 1 | route 1 on the map |
| `$05A0` | 4 | story progress |

The names in bold are the labels on the item screen, seen in MesenCE after typing the password. It shows 3 of each item,
and the game goes to the route map.

### 2. Leftover debug menu (cannot be reached)

`$8947` (bank 1) holds a complete developer menu, with this text at `$8C68`:

- `ROUTE SELECT`: type a route number
- `BUNKI SELECT` (bunki = branch): choose a route, then one of its branches
- `AREA SELECT`: type an area number

Up/Down change the number by 1, Left/Right by 16. A picks a line of the menu, Start confirms the number.
It is entry 10 of the table at `$801F`, called only through `$CA14`, and no code calls `$CA14`.
It would need a ROM patch to see it.

Seen in MesenCE, with the call at `$C9E7` changed in the emulator's memory from entry 4 to entry 10 and `$0343` = 1 set by hand: the menu and all
three of its pages work. After Start a game screen appears with broken graphics, probably because the changed call replaced the normal opening.

### Normal passwords

30 letters from `1-9` and `A-W`. Encoder `$A443`, decoder `$A609`, checksum `$AA87` (XOR of the data).
Besides the phrase above there is no other fixed password.

### Other checks

| Where | What |
|---|---|
| bank 3 `$ADC9` | title: Start confirms |
| bank 3 `$AE61` | title: Select moves between new game and password |
| bank 6 `$A215` | password screen: A enters, B switches letter block |
| bank 6 `$9CA9`, `$9CD8`, `$9E28`, `$9E63` | Start leaves the pause and map screens |
| bank 2 `$B512` | Select inside the shop opens the item screen |

### Reset

`$C100` clears RAM and starts the title. No reset trick.
