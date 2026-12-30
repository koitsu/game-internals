# Orb-3D (U)

Orb-3D (USA).nes

- MD5: 3019f222f335d60a0e1d33abea31b9a7
- SHA1: e9b41a4c4837d10b5fddaa484a25ce1aad8e95ab
- SHA256: 4789fb2647a9595554aa3a7bbb248f9fdaea6d081f87c76847a758a230b30a21

## Secrets

### An easier game

1. In the opening wait for the page with the story ("An evil wizard, known as Krohn ...").
2. Press **A, B, Left, B, A, Right**, then **Start**.

The ball loses only half as much on bad hits and gets twice as much back on good ones. So the game becomes easier.

Confirmed: tried in the emulator. With the code the ball lost about half as much energy.

## Technical details

Mapper 1, 4x16K PRG, 16x8K CHR. NMI $C003, RESET $C000, IRQ $C006.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 3 $C795. `$20`, `$21`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: different movement values

On the third opening screen (the one after the text page) press **A, B, Left, B, A, Right**, then **Start** (bank 2 $82D9, table $88C6).
The game then uses another set of five numbers for the ball ($C1A5):

| | `$24` | `$25` | `$26` | `$27` | `$28` |
|---|---|---|---|---|---|
| with the code | $02 | $0A | $05 | $1A | $28 |
| normal | other | $14 | $0A | $0D | $28 |

They look like speed and acceleration values, so the ball should handle differently. Whether that makes the game easier or harder I cannot tell from code only.

Seen in MesenCE (26 December 2026): the code is entered on the **text page** ("An evil wizard, known as Krohn ..."), then Start. The five numbers in play are then 02 0A 05 1A 28; without the code they are 01 14 0A 0D 28. How the ball feels was not judged.

### Read again: what the five numbers do

Bank 3 $E615-$E6DD: `$03FD` (0 to $50, shown as a bar, `$046C`) is most likely the energy of the ball. Bad hits take away `$25` (20, with the code 10) or `$26` (10, with the code 5). Good hits give `$27` (13, with the code 26) or `$28` (40, the same). `$24` (1, with the code 2) is only copied to `$03D5`.

To test: compare `$03FD` before and after a hit: with the code it falls by 5 or 10, without it by 10 or 20.

Seen in MesenCE (26 December 2026): the same hit course with and without the code (Down held for 200 frames in level 1): `$03FD` fell from $4F to $3A with the code and from $4E to $25 without it. So the ball loses about half as much.
