# Dragon Quest IV - Michibikareshi Monotachi (J)

Dragon Quest IV - Michibikareshi Monotachi (Japan).nes

- MD5: 8bb0cf53c7a501a4da9dc7b2b38ed8c7
- SHA1: 8cdffd309e7ef6ffb4fdfa4a83d5d584f57af4c9
- SHA256: 03bc7eb6e43048b21d27d0794e151a7f4ff53a8b633eefa42483970d42d2b98b

Dragon Quest IV - Michibikareshi Monotachi (Japan) (Rev 1).nes

- MD5: 2caa6345374363477c0c249c92eeaffe
- SHA1: ee0afb257550ed358546889457f88967c5e420fa
- SHA256: d5646b69e1ba48e1a83b4555efd6d5dbeddaf52e4f4d653374b195b7af2bac04

## Secrets

### Statistics page

Shows a page with numbers about your games at the poker table: how often you had each winning hand, your records, and the coins you have bet and won in all.

1. Go to the poker table and wait until the game asks for your bet.
2. Hold **B + Select + Start** together. Do not hold A. Let go when the page comes.
3. Any button closes the page.

Confirmed: tried in the emulator with Rev 1. The first version has the same code. We started the poker game by a changed program.

## Technical details

Mapper 1, 32x16K PRG, no CHR ROM. NMI $0502, RESET $FFD8, IRQ $C408.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 31 $C8FF. `$14`/`$15` held.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: statistics page

**On the poker table, when the game waits for your bet, hold B+Select+Start** (bank 23 $8AB0).

The game calls $8397, a page with numbers about your game. A must not be held.

### Test

The page has nine counters for the winning hands (`$62B0`-`$62C1`), two records (`$62C2`, `$62C4`), all coins bet (`$62C6`) and all coins won (`$62C9`).

Seen in MesenCE (26 December 2026): Rev 1, poker started at power-on by a changed program (PRG $3C970 and $7C970 = $7F). With B + Select + Start at the bet $8397 and $83A4 ran, and the page showed the counters and the two totals that we had put in by hand. With B + Select alone nothing happened.

### Version: first release

Mapper 1, 32x16K PRG, no CHR ROM. NMI $0502, RESET $FFD8, IRQ $C408.

Status: **from code; only Rev 1 was run in MesenCE.**

Pad routine: the controllers are read at bank 31 $C8FF. `$14`, `$15`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

#### Secret: statistics page

The loop at bank 23 $8A98 is the place where you bet: Up adds a coin to the bet `$36` (at most 10), and the coins you own are in `$62AD`-`$62AF`. In every round $8AB0 tests `$14 & $0E = $0E` (B, Select and Start held) and calls $8397.

$8397 fades the picture out ($8425), draws the page ($83A4), waits and fades in again ($8437). The page prints eleven 2-byte counters from `$62B0`-`$62C5` below each other ($83AB) and then two 3-byte totals from `$62C6` and `$62C9` ($83DD). So the call is a real page with numbers and not a reload of the picture. That the table is the poker table was taken from the write-up of the other version, which has the same code.

#### Result: no secret button codes

There is no table of buttons and no counter of correct presses.
In one loop (bank 23 $8AB0) **B+Select+Start** held together calls $8397. That loop redraws a screen over and over, and the call looks like a reload of its picture data. I could not tell which screen it is. Correction: it is the betting screen and the call shows a statistics page; see above.
