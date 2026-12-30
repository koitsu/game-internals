# Bram Stoker's Dracula (U)

Bram Stoker's Dracula (USA).nes

- MD5: 373c4ff82d5747dfb601481d71ecba2f
- SHA1: c95ecd5672d94f2c04ed22325782540813bdbb7c
- SHA256: 463b53f701bf0d85abe8329f80469b38640bb62db68512e40583f5bab5013539

## Secrets

### No damage, and stage select

These cheats are on the options screen, but whether they work is a matter of luck. The code that should unlock them was taken out of the game. They work only if the console's memory happens to hold the right value when you switch it on. If they do not work, switch the console off and on and try again; pressing Reset does not help. In an emulator you can set the memory at power-on to "all ones" or "random"; with "all zeros" the cheats never work.

**No damage:**

1. On the options screen go to the last line (the control setup).
2. Hold **A + B** and press **Start**. A sound tells you that it worked.

It lasts until you press Reset or finish the game.

**Stage select:**

1. On the options screen go to the sound effect test.
2. Choose the number of the stage with **Select**.
3. Hold **A + B** and press **Left**. A sound tells you that it worked.

For example, with sound 05 the game starts at NIGHTTIME SCENE 3.

Confirmed in the emulator: with "all ones" and "random" memory the no-damage cheat was accepted. What the two cheats do was seen with the unlock set by hand.

### Leftover

The code that once unlocked them (**Select, Up, Start, Right, Left**) is still in the game, but it does nothing.

## Technical details

Mapper 4, PRG 128K, CHR 128K. NMI $FFF4 (jmp ($0205)), RESET $E000, IRQ $FFF7.
(Bank numbers are the 16K banks of our split.)

Status: **from code; both cheats were run in MesenCE.**

### Pad routine

`$FBA4` (and a copy at bank 4 `$AAA4`). Pad 1 only. Held `$26`.
Bits are reversed: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: cheats exist, but the code that unlocks them was cut off

#### The cheats, on the options screen (`$8491`)

Both need the unlock flag `$06C2` to be non-zero.

| Cursor on | Do this | Effect |
|---|---|---|
| Control setup, last line (`$8577`) | hold A+B, press Start | `$06C0`=1: **no damage** (`$B55E` skips the hit routine) |
| Sound effect test (`$862B`) | hold A+B, press Left | **stage select**: stage = effect number, counted 0-13 (14 and up wrap round) |

A sound confirms each one ($1C and $1B). `$06C0` is cleared only by Reset or by finishing the
game; it survives game over.

#### The unlock code: Select, Up, Start, Right, Left

`$8A16` waits a number of seconds and meanwhile compares the pad with the table at `$8A11`:
04 10 08 80 40 = **Select, Up, Start, Right, Left**. A completed sequence raises `$06C2` and plays
sound $24.

**Nothing in this ROM calls `$8A16`.** A search of all banks finds no call, jump, pointer or branch
to it. The screens call the plain waits `$8A5B` or `$8A6C`, which take the same argument, so it
looks as if one of those calls was swapped in for the release. Entering the sequence therefore
does nothing.

#### Can the cheats still be reached?

`$8A16` is also the only code that clears `$06C2`, and the start-up routine clears pages 0, 2-5
and 7 but **not page 6** (`$FB0A`-`$FB18`). So `$06C2` keeps whatever was in RAM at power-on:

- if that byte happens to be non-zero, the two options-screen cheats work with no code at all;
- if it is zero, they cannot be switched on.

RAM contents at power-on vary by console, and by emulator setting. Resetting does not change the
byte; turning the power off and on again may.

Seen in MesenCE:

- With the power-on RAM set to "all ones" or "random", `$06C2` was non-zero ($FF and $90) and the no-damage cheat was accepted, with nothing changed
  by hand. So on an emulator it is enough to pick such a setting. With "all zeros" the cheat was refused.
- No damage: standing in the water of the first stage costs no energy. Without the cheat one energy point is lost early on.
  (Here `$06C2` was set by hand.)
- Stage select: with sound 05 the game starts at NIGHTTIME SCENE 3, Escape from Castle Dracula. (`$06C2` set by hand.)

To restore the code itself, change a `jsr $8A5B` (20 5B 8A) on a screen before the options into
`jsr $8A16` (20 16 8A).

### Options screen, normal controls

Up/Down move; Select changes the value; Start plays the chosen music or effect, or on the first
line leaves the screen. Lines (`$05E4`): 0 start, 1 difficulty (`$06C4`), 2 music, 3 sound effect,
4 A/B button layout (`$06C5`/`$06C6`).

### Other button checks

| Where | Buttons | Purpose |
|---|---|---|
| $81F8, $8A73 | Start | skip screens |
| $E29B | Start | pause |
| $FBC2 | Start | leave the demo |
| bank 6 $B670-$B9EA | directions | movement |

No password.

### Reset

`$E000`. No signature and no press counter, so no Reset trick.
