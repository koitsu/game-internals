# Contra (U)

Contra (USA).nes

- MD5: cdf73714ff3ef47f4eeb2b71707be2a0
- SHA1: 4b9fad65727042595c5820ca03bc32bfd72de5e7
- SHA256: 1f4a9b3f04e2f828688512c0b83611a87c3fc1bd4f85ed91da1b19abc5816d73

## Secrets

### 30 lives

1. On the title screen press **Up, Up, Down, Down, Left, Right, Left, Right, B, A**. You can start while the title is still moving.
2. Press **Start**. The screen shows REST 30 instead of REST 3.

- With two players, both get 30 lives.
- You also get them when you continue, and in later games, until you press Reset.
- After a wrong button the code does not work until the title starts again. Start and Select do no harm.

Confirmed: tried in the emulator.

### Take a life from your partner

1. In a game for two players, when you have no lives left, press **A**. You come back with one of your partner's lives.

It does not work if your partner has no spare life left.

Confirmed: tried in the emulator.

The [Japanese version](../../japan/a-e/contra.md) has more secrets.

## Technical details

Mapper 2 (UxROM), 8 x 16K PRG, CHR-RAM.
All addresses below are in the fixed bank (bank 7, `$C000-$FFFF`).
Status: found by reading code, then confirmed in MesenCE 2.2.1.

### 1. Title screen code: 30 lives

**Up Up Down Down Left Right Left Right B A**, then Start.

| Address | Role |
|---|---|
| `$C331` | matcher, called every frame of the title state from `$C274` |
| `$C351` | table `08 08 04 04 02 01 02 01 40 80` |
| `$3F` | position in the sequence; `$FF` = locked out |
| `$24` | code flag; its only write is `$C34E`, its only read is `$C463` |
| `$C461` | lives setup: `$02` normally, `$1D` (29) if `$24` is set |

The counter holds spare lives, so the screen shows REST 3 or REST 30.

Behaviour:
- Start and Select are masked off (`AND #$CF`), so pressing them does not break the sequence.
- One wrong press locks the code out until the title sequence restarts.
- It can be entered while the title is still scrolling or after it stops.
- In a 2-player game both players get 30.
- The flag is never cleared by the game. It applies again after CONTINUE, and also to a
  new game after END without re-entering the code. Console Reset clears it.
- Controller 2 can enter it too, but only until an attract demo has run: the pads are merged at
  `$C378` while bit 2 of `$1D` is clear, and the demo sets `$1D` to 7. By the same logic a
  2-player game also disables it (from code, not run).

### 2. Taking a life from your partner

In a 2-player game, a player who is out presses **A** to come back using one of the
partner's lives (`$D3FB`). It is refused if the partner has no spare lives left, or has
exactly one and is not in the normal alive state (`$90` = 1) (refusals from code, not run).

### 3. Other joypad use: nothing hidden found

Every direct access to the button variables (`$F1/$F2` held, `$F5/$F6` new) was listed.
The rest are title and continue menus, pause, gameplay, and the attract demo, which writes
fake input at `$B39F` in bank 5. No stage select, sound test or debug input turned up.
Indirect accesses were not searched for.

The reset code checks a signature at `$07F0-$07FF`, but only to preserve the high score
(`$07E0`) across Reset. It is not a secret.

### Reproducing

`tools/run-lua.ps1` with `tools/lua/contra.lua`; scenario names are the `S.*` functions.
The continue and life tests set the lives counters directly to save time.
