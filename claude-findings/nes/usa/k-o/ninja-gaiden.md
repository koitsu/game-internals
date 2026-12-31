# Ninja Gaiden (U)

Ninja Gaiden (USA).nes

- MD5: 15c46b30c216086d1f215977a1019691
- SHA1: 282c846ddbe968cc5e4d1adc56dc9b8e3bef4753
- SHA256: ce3245591dd63e535287851e5e7a6881d81f7f74c7e22152903fbd6e9a2585cd

## Secrets

### Sound test

1. Switch on. While the first screen (TECMO PRESENTS 1989) is shown, hold **A + B + Select + Down + Left** and press **Start**.
2. Keep holding all of them until the picture has faded out.
3. In the sound test:
   - **Up** and **Down**: choose a number
   - **A**: play
   - **B**: stop
   - **Start**: leave; the game starts over

Confirmed: tried in the emulator.

### Leftover

A stage select of the developers is still in the game, but it cannot be reached.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $F91A, RESET $FFDA, IRQ $FA1F.

Status: **from code; the sound test was run in MesenCE.**

Pad routine: $E819, called in the NMI at $F9CC. `$28` held, `$29` new. Controller 2 is not read.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test

After power-on, hold **A + B + Select + Down + Left** and press **Start** during the first scene. Keep holding all of them until the picture has faded out, because they are looked at only then.

In the sound test:

| Button | Effect |
|---|---|
| Up, Down | choose a number, 00 to 4F |
| A | play it |
| B | stop |
| Start | leave, the game starts over as after Reset |

How it works: bank 4 $8059 checks the five buttons after scene 0 was ended with Start, and only there. The sound test is in bank 6 at $8222.

"First scene" is scene 0 of the opening, which runs before scene $0D. Seen in MesenCE: it is the screen **TECMO PRESENTS 1989**. The sound test shows the title
picture with SOUND 00.

### Leftover: sound and stage select

At $C0E9 there is a second test screen. With **A + B + Start + Up** held it would first offer a number for a sound, and after that, always, a number for the starting stage (`$6D`). A + Right and A + Left change the number, Start accepts it.

**It cannot be reached.** Nothing in the ROM jumps or points to $C0E9. At $E537, just before the first stage is loaded, there are three `nop`, exactly the space of the missing call.

### Other checks

| Where | Buttons | What for |
|---|---|---|
| $C091 | Start | pause |
| $E4F6 | Start | continue after game over |
| bank 4 $8128 | Start | skip a scene |
| $E833 to $F20F | D-pad, A, B | play |

### Reset

No button is read there. RAM is cleared.
