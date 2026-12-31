# Commando (U)

Commando (USA).nes

- MD5: 8da183ec734fba08ad906949ba330efd
- SHA1: 15028e3e122374197a83b0803e3e47f9f84e5cca
- SHA256: a5cdb10f28310c7f590072ee229a843b1f30448afc7489791431f215bc40096f

## Secrets

Two codes work on the title screen, on **controller 2**. For both:

- Press one button, let go, then press the next.
- Do not hold anything on controller 1.
- On the first title screen the demo starts after about 6.5 seconds. Press **Select** on controller 1 to get more time.
- After a wrong button start the code again.
- A code lasts until you press Reset or switch off.

### Stage select

It works only with the lines "1P CONT" and "2P CONT". They appear after you have played a game.

1. On the title screen press **Left, Right, A, B, A, Down, Up** on controller 2.
2. Start a game and lose it.
3. Back at the title, press **Select** on controller 1 until the marker is on "1P CONT".
4. Hold **A** and press **Select** until the stage you want is shown.
5. Press **Start**.

Confirmed: tried in the emulator. (The continue line was made available there by hand.)

### All hidden entrances are open

Normally you must throw a grenade near an underground entrance to find it.

1. On the title screen press **Left, Left, Left, B, B, A, A, A, A** on controller 2.
2. Start the game. You see every hidden entrance from the start. Just walk onto it.

Confirmed: tried in the emulator; the first entrance was open.

### Codes that a normal controller cannot enter

The developers had more codes, among them one for near invincibility. They need all four directions held at the same time, which a normal controller cannot do.

## Technical details

Mapper 2, PRG 8x16K, CHR RAM. NMI `$C0AB`, RESET `$C06D`.
Status: **from code; both title screen codes were run in MesenCE.**

Pad routine `$C32B`: held `$47` (controller 1), `$48` (controller 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Controller 2 codes on the title screen

`$CD06` runs every frame while the title screen waits (called from `$C427`: no game or demo running, title timer `$04C3` not zero).
It follows six button sequences at once, all on **controller 2**. The table is at `$CD9E`.

Rules, from `$CD76`:

- Press one button, let go of everything, press the next. Two buttons at once count as a wrong step.
- A wrong button restarts that sequence.
- Nothing may be held on controller 1 while entering a code.
- On the first title screen the demo starts after about 6.5 seconds (26 x 15 frames). Pressing Select on controller 1 resets that timer.
- Finished codes set a bit in `$04C8`. Only the power-on/Reset RAM clear removes it, so a code lasts until then.

| Bit | Sequence on controller 2 | Effect |
|---|---|---|
| `$01` | **Left Right A B A Down Up** | stage select |
| `$02` | **Left Left Left B B A A A A** | hidden entrances are already open |
| `$20` | B Down Up A Left Left Right | nothing: no code reads this bit |
| `$10` | A Left Left Left Up B (all) A Right Right Right | debug speed control |
| `$40` | Left B B Right (A+all) (all) | nothing: no code reads this bit |
| `$80` | Down A A Right B B Up Up A Left Left B Down (A+all) (A+all) Right | debug start |

"(all)" means Up, Down, Left and Right held together. A normal pad cannot do that, so the last three were for the
developers' own controller.

#### 1. Stage select: Left Right A B A Down Up

At the title, hold **A** on controller 1 and press **Select** (`$C4C5`-`$C4D5`).
Each step adds 1 to the stage `$049D` (0-15) and the area `$049E` (0-3); `$C53D` draws the choice on the screen.

**It only works with the two continue choices.** Starting "1 PLAYER" or "2 PLAYERS" clears
`$049C`-`$04C2` (`$C5A9`), which wipes the chosen stage. The "1P CONT" and "2P CONT" choices (`$5C` = 2 or 3) skip that.
They can only be selected once a game has been started since power-on (`$0548` bit 7, `$C4E6`). So:

1. Enter the code on controller 2 at the title.
2. Start a game and lose it.
3. Back at the title, press Select until the marker is on "1P CONT".
4. Hold A and press Select until the wanted stage shows. Holding Select keeps advancing.
5. Press Start.

#### 2. Hidden entrances open: Left Left Left B B A A A A

The underground entrances wait, invisible, until a grenade explodes close to them (`$EA94`-`$EAAA`:
`$E45A` compares the object with the explosion position `$0452`/`$0454`).
With this bit set, `$EA8D` skips the wait and goes straight to the open entrance (`$EAAC`),
which is entered by walking onto it (`$DF79`). Every hidden entrance is visible from the start.

`$04AB` bit `$40` has the same effect during play.

#### Codes a normal pad cannot enter

- `$10`: holding A+B on controller 2 stops the main loop waiting for the next frame (`$C144`-`$C155`).
- `$80`: starting with exactly A+B+Start on controller 1 sets `$04AC` bit 7 (`$C57C`-`$C58C`), read in the player code at
  bank 6 `$B26C` and `$B8EC`. It is invincibility against ordinary hits: a hit sets
  `$60` bit 0, and `$B26C` clears it again and skips the death sequence. One path (`$B71C`) goes straight to the death
  sequence without this test, so something can still kill you.

Seen in MesenCE: with the code, A + Select on 1P CONT shows the chosen stage and the game begins there. I made the continue choice available by changing
memory instead of losing a game first.

The second code was seen too: the first hidden entrance is drawn from the start. Without the code nothing is drawn at that place.

### Other checks

| Where | Input | Purpose |
|---|---|---|
| `$C495` | Start, Select | title menu |
| `$C638` | Start | pause; ends the demo |
| bank 6 `$A720` | controller 2 directions | palette editor, needs `$04AC` bit `$40`; nothing found that sets it |

### Reset

No Reset trick: `$C06D` clears RAM (`$0020`-`$017F`, `$0200`-`$07FF`), which also clears the codes.
