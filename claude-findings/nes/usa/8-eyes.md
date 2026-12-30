# 8 Eyes (U)

8 Eyes (USA).nes

- MD5: ada436501f575fb9b4e0651bc54031e2
- SHA1: 5ebc28b21fd57f54bf3f663aaa2b6f170a790184
- SHA256: 758258b780b75ee9bc69baa4aaaf7e8b468c5f248075eaf2c38361465e57d93c

## Secrets

### Play a harder game

Enter one of these words on the password screen. Both start a new game:

| Password | The screen says | How hard it is |
|---|---|---|
| **TAXANTAXAN** | Welcome to 8eye's. Special stage. | enemies take 2 times as many hits and walk faster |
| **FINALSTAGE** | Welcome to 8eye's. Final stage. | enemies take 4 times as many hits and walk twice as fast |

These are the second and the third round of the game, which you normally reach by finishing it.

Confirmed in the emulator: the passwords and the texts. How hard the enemies are comes from reading the game's code.

### Stay in the harder game after Reset

1. After one of these passwords (or after finishing the game) press **Reset** once.
2. The menu still says "Special stage." or "Final stage.", and START begins a new game there.

To go back to the normal game, switch the console off or enter a normal password.

Confirmed: tried in the emulator.

### Good to know

- **Up + B** sends out the falcon, **Down + B** calls it back. With two players, player 2 does this on controller 2.
- On the password screen hold **A** and press **Up** or **Down** to change the letters faster.
- Hold **A** to make the text of the ending faster.

The falcon buttons and the faster letters are confirmed in the emulator. The faster ending text comes from the code only.

## Technical details

Mapper 4 (MMC3), PRG 8x16K, CHR 16x8K. NMI $FA00, RESET $FF00.

Status: **from code; the passwords and the Reset trick were run in MesenCE.**

Pad routine $F787 (bank 7): new `$08`/`$09`, held `$0A`/`$0B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

**No button-sequence code.** The secrets are two special words on the password screen,
plus something that survives Reset.

### Special passwords

$B26D compares the ten letters at `$0560` with two fixed words before the normal checksum test.

| Password | Table | `$07F4` | Screen says |
|---|---|---|---|
| `TAXANTAXAN` | $E7A9 | 1 | "Welcome to 8eye's. Special stage." |
| `FINALSTAGE` | $E7B3 | 2 | "Welcome to 8eye's. Final stage." |

Both start a new game ($B316: no stages cleared). `$07F4` is the game loop number: the ending
sets it to 1 after the first clear and 2 after the second ($D71B-$D75F).
Seen in MesenCE: both passwords set `$07F4` to 1 and 2 and show these texts. Effects found in the code:

- $F058: enemy hit points are x2 in loop 1 and x4 in loop 2.
- $E44A: enemy walking speed is x1.5 in loop 1 and x2 in loop 2. The result goes to `$60`/`$61`, which $E1A7 adds to or
  subtracts from the enemy's position.
- $CC48: the routine that reveals a clue (`$AF`) only runs in loop 0.

### Reset keeps the loop

RESET checks `$07F0-$07F3` for 55 AA 55 AA. If it matches, `$07E0-$07F7` is kept, which
includes `$07F4` (loop), `$07E8` (high score) and `$07F5` (which ending). The title then shows
"Special stage." or "Final stage." ($B0D7), and a plain START begins in that loop, because
$B17A does not clear `$07F4`. Only power-off or a normal password returns to loop 0.
One Reset is enough; there is no press counter.
Seen in MesenCE: after either password and one Reset, the menu still says "Special stage." or "Final stage.", and a new game starts with
`$07F4` at 1 or 2. Without a password it stays 0.

### Button combinations in play

| Where | Buttons | Effect |
|---|---|---|
| $B82E | Up+B | launch the falcon |
| $B843 | Down+B | call it back |
| $B828 | same, on pad 2 | when 2 players is chosen (`$8D` bit 6) |
| $B1FF/$B21F | hold A + Up/Down | fast letter change on the password screen |
| $D7E2 | hold A | faster ending text |

### Normal passwords

Ten letters A-P: two random, loop, cleared stages (2), clues (2), stage/energy index,
then a two-letter checksum ($B297-$B2FF, encoder $D1F4). Index $0F goes to the final jewel puzzle ($D4E6).

Seen in MesenCE (26 December 2026): Up + B sends out the falcon and Down + B calls it back. On the password screen Down held for 60 frames changed a letter once, from A to B; with A held as well the letters ran on. The ending text was not tried.
