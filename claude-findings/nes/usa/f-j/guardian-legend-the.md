# Guardian Legend, The (U)

Guardian Legend, The (USA).nes

- MD5: ab33dca3502b7632763cf043882fe2e9
- SHA1: 9b763c36f0fcfb983083ca7b2fad4550dacd8dcb
- SHA256: 8f8bde52d3a8f7f7cc66fc33143d291114c17ca5be54e96bc8992a7d36252d61

## Secrets

### Only the shooting stages

A special game without the walking parts.

1. On the password screen enter only **TGL** and end the entry.
2. If another password was typed or shown before, fill the other 29 places with capital **A**.

Confirmed by the user.

### Sound test

1. Hold exactly **A + B** when the title screen appears.
2. The SOUND TEST screen opens:
   - **Left** and **Right**: choose a number from 1 to 71
   - **Down**: play
   - **Up**: stop
3. Press **Reset** to leave. There is no other way out.

Confirmed by the user.

The Japanese version ([guardic-gaiden.md](../../japan/f-j/guardic-gaiden.md)) has the same screen.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $DC75, RESET $FEDE.

Status: found by reading code. The user confirmed both secrets: the password TGL and the sound test.

Pad routine: bank 7 $D64C. `$F5`/`$F6` new, `$F7`/`$F8` held.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: the password TGL

**On the password screen enter only `TGL` and end the entry.**

This starts a special game made up of the shooting stages only; the walking parts are left out.

- Bank 3 $857A compares the first three characters with $13 $06 $0B (T, G, L) and wants the other 29 to be 0.
  0 is both "nothing entered yet" and the letter A.
- So `TGL` alone is enough after switching on. If another password was typed or shown before, fill the other 29 places
  with capital **A**.
- It sets bit 1 of `$30`. That bit makes the game show a round number (`$51`) in place of the map position
  (bank 7 $E171) and skips the code for the map (for example $EB60, $F2AE, $F539).

All other passwords are 24 packed bytes with a checksum. No other word is compared.

### Secret: sound test

**Hold exactly A+B when the title screen appears** (bank 0 $8341).

The game opens a screen with the words **SOUND TEST** (bank 3 $822A):

- Left and Right: choose a number, 1-$47
- Down: play
- Up: stop

There is no way out except Reset. The Japanese version ([guardic-gaiden.md](../../japan/f-j/guardic-gaiden.md)) has the same screen.

### Other checks

| Where | What it does |
|---|---|
| Bank 3 $8751 | Title and menu: Start, A or B confirms |
| Bank 0 $8107 | Demo or normal start |
| Bank 7 $E4B3, $E4E3 | In play: Start pauses, Select opens the sub screen |
| Bank 5 $A1F5, $A202, $A2B9 | Tricks for opening certain corridors (shooting, waiting, buttons). These are puzzles of the game, told by its hint rooms, so they are not listed here |

### Reset

RESET clears all memory without looking at the pad. No Reset counter.
