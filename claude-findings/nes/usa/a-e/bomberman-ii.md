# Bomberman II (U)

Bomberman II (USA).nes

- MD5: 8d8b36adb154fad6b55f14133fc4f3f6
- SHA1: ac670d3e8511c52e29edff08c82b45b64c446ba1
- SHA256: 637e4ca30e929858c34b20b8538d081b6261feede8273d2d7df3790983f93a7d

## Secrets

### Special passwords

Enter one of these on the password screen:

| Password | What you get |
|---|---|
| **K3456712** | sound test |
| **KJH5C13D** | plays the bonus stage |
| **K138BHDJ** | remote control: your bombs wait until you press **B** |
| **K1HB3G1H** | remote control, but the bombs also explode by themselves |
| **K2JG2135** | bombs explode sooner than normal |
| **K2JG2JF4** | bombs explode later than normal |
| **K2JG2G1H** | bombs explode at the normal time again |

- After the last five you are back on the title screen. Then start a game.
- They stay on after Reset and Game Over, until you switch the console off.
- Remote control works only in the game for one player. The time of the bombs also changes in the games against other players.

**Sound test:** **Up** and **Down** choose a line, **A** and **B** change the number, **Start** plays, **Select** stops. To leave it, press **Reset**.

Confirmed: all seven passwords and the changed bombs were tried in the emulator, in the game for one player.

### Leftover

A stage select on controller 2 is still in the game, but it cannot be used.

## Technical details

Mapper 1, PRG 128K, CHR RAM. NMI $C01D, RESET $C003, IRQ $C0AB.

Status: **from code; all seven passwords were run in MesenCE.** Words decoded with `tools/bomber2_pw.py`.

### Pad routine

`$C370`, from NMI. Held `$04B5`/`$04B6`/`$04B7` (players 1-3), new `$04B8`/`$04B9`/`$04BA`,
all players ORed: new `$04C3`, held `$04C4`.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secrets: seven special passwords

Before the normal password check, `$96C6` compares the entry with seven fixed words at `$9703`.
In the ROM they are spelled with a private alphabet (`$973B`: value 0-15 = `PCKNFOHIGEBADJLM`).
The screen shows the same values with other characters (`$9609`: `K3DH6J8B75214CFG`), so the
words must be typed as in the first column. Effects: `$974B`.

| Type this | ROM word | Effect |
|---|---|---|
| `K3456712` | PCDEFGAB | **Sound test** (`$054F`) |
| `KJH5C13D` | PONEJACK | **Plays the bonus stage** straight from the menu (`$0550`) |
| `K138BHDJ` | PACHINKO | **Start with remote control**: bombs wait for B (`$03EE`=1) |
| `K1HB3G1H` | PANICMAN | **Remote control and a fuse**: B sets bombs off early, but they still explode by themselves (`$03EE`=2) |
| `K2JG2135` | PBOMBACE | **Short fuse**: 45 instead of 75 (`$03ED`=$2D) |
| `K2JG2JF4` | PBOMBOLD | **Long fuse**: 105 (`$03ED`=$69) |
| `K2JG2G1H` | PBOMBMAN | **Normal fuse** again: 75 (`$03ED`=$4B) |

The fuse and remote-control words return you to the title screen; then start a game.

Seen in MesenCE: `K3456712` opens "BOMBERMAN2 SOUND ROOM" (MUSIC, EFFECT, PCM), `KJH5C13D` the bonus stage, and the other five set
the values in the table. The remote-control value was still there after Reset. 

- **They stay on.** The settings are in page 3 of RAM, which Reset does not clear, and they are
  only set to defaults (`$9280`) when the signature "KOSAKA!!" at `$03C0` is missing. So they
  survive Reset and game over, until the power is turned off. The fuse can be put back with
  `K2JG2G1H`; the remote-control setting has no "off" word.
- Remote control applies only to the one-player game (`$CE0C` and `$CE41` test `$49`=0). It is
  reloaded each time the player's items are reset, so it is not lost for good on dying.
- The fuse applies to every bomb laid (`$BA07`), so to the versus modes too.
- The words are matched before the normal password check, so they need no valid checksum.

#### Sound test controls (`$9FC0`, input `$A00B`)

Three rows: Up/Down choose a row, A/B change the number, Start
plays, Select stops. The loop has no exit; press Reset to leave.

#### Unused: stage select with controller 2

`$A94A` is a complete routine that nothing calls. Its neighbour `$A93F` is called instead. It
looks at what controller 2 is holding when a normal game is chosen and sets the starting area:

| Pad 2 held | nothing | Left | Down | Right | B | A | Up |
|---|---|---|---|---|---|---|---|
| Start area | 1 | 2 | 3 | 4 | 5 | 6 | ending |

It **cannot be reached in the released game**. Changing the byte at bank 5 `$A886` from $3F to
$4A would switch it on.

### Normal password

8 characters: random key, area (0-5), stage (0-7), checksum, bombs (0-7), random, range (0-4),
random. Characters 2-8 are XORed with the first; the checksum is the sum of the others mod 16
(`$966C`-`$969A`). Confirming an empty password returns to the title.

### Other button checks

| Where | Buttons | Purpose |
|---|---|---|
| $A8C0, $A864 | Select/Up/Down, A/Start | title menu |
| $AB0B, $B4B8, $B537 | Select/Up/Down | sub-menus |
| $93AF, $97B0 | directions, A, B | password screen |
| $CC39, $CC6A | Start | pause |
| $CCA1 | A/Start | leave the demo |
| $81BC | pad of each player | game control |

### Reset

`$C003` clears pages 0, 2, 4-7 (not 3) and goes to the intro. Page 3 keeps the high score and the
settings above, guarded by "KOSAKA!!". No press counter.

Seen in MesenCE (26 December 2026): one bomb was placed in stage 1-1 and a picture taken every 15 frames. Normal (`K2JG2G1H`): it exploded after about 150 frames. `K2JG2135`: about 90. `K2JG2JF4`: about 210. `K138BHDJ`: no explosion in 240 frames, and at once when B was pressed. `K1HB3G1H`: after about 150 frames, or at once with B.
