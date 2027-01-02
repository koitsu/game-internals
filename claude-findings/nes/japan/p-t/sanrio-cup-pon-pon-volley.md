# Sanrio Cup - Pon Pon Volley (J)

Sanrio Cup - Pon Pon Volley (Japan).nes

- MD5: bbdf6fc57ed85b8a98914c0a533f5b39
- SHA1: 453fe0333be229778102b069e5862089d4e1ffae
- SHA256: 641f60ef0ffe1c47a614ac33622fa45ed5f94cb8a2df28bf7d634a377913891b

## Secrets

### All eight skills at once (controller 2)

You learn skills during a match, a little with every good move. This cheat gives your character all of them:

1. Play a match and wait until the ball is in play. It does not work before the serve.
2. Hold **A + B on controller 2**.
3. Press Start on controller 1. The game pauses as always.
4. Let go of controller 2 and press Start again.
5. Play on. Your next move that counts as practice gives you every skill.

It works for the players in the first three of the four places on the court, and only for those that a person plays.

Confirmed: tried in the emulator in a singles match. Without A + B, or with A alone, there were no skills. That other players than the first get them too is from the code only.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $9340, RESET $8000, IRQ $939B.

Status: **read in the code and tried in MesenCE;** every use of the button variables that the tools find was read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 0 $BAF5. Held buttons in `$E0` (controller 1) and `$E4` (controller 2), new ones in `$E2` and `$E6`. Each player on the court has a copy, `$0434` held and `$0435` new, which the computer fills in for its own players.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### The skills

The main loop calls bank 0 $BB63 in each frame of a rally. If Start is new on controller 1 and the buttons of controller 2, with the mask 3, are A + B, it writes $FC to `$0408`, `$0448`, `$0488` and to `$0406`, `$0446`, `$0486`. Then comes the normal pause. The fourth player (`$04C8`, `$04C6`) is left out.

These are the low bytes of two experience counters of each player. Bank 1 $D80C adds the points for a move to them, and $D87A compares them with the table at $D9C5 and $D9D1. Each of the eight lines there sets one bit of `$0404`, the skills. The highest limits are 200 and 100, so 252 is enough for all. $D7DC leaves out the players that the computer moves (`$0400` below 2).

Seen in MesenCE (1 January 2027): `$0408`, `$0448`, `$0488`, `$0406` and `$0446` were $FC after the pause with A + B, `$04C8` stayed 0, and `$0404` was $FF after some more play. In both controls, without controller 2 and with its A alone, all of them stayed 0.
