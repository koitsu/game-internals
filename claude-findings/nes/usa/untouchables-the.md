# Untouchables, The (U) (PRG1)

Untouchables, The (USA) (Rev 1).nes

- MD5: 7090956d9b39feec0cce509e4ee3efaf
- SHA1: 2bf7946da8acefcc562cc8bb78932718b8e0b95b
- SHA256: 629621343b347b0631241f4de675e110d11a581c724e0d6472ef5b01c40d63a7

## Secrets

### Skip to any scene

1. Get enough points for the high score table and enter the initials **XVQ**.
2. Start a new game.
3. On the screen that comes before a stage and waits for Start, hold exactly **Up + A + B**. The title screen comes back.
4. Press **Start**. Now it is the next scene's turn.
5. Repeat steps 3 and 4 to reach any scene up to 7 (The Rooftop). The last scene cannot be skipped.

Do not press Reset, or the initials are lost.

Confirmed: tried in the emulator. (The high score was set there by hand.)

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $0108, RESET $FF50, IRQ $0314

Status: **from code; the scene skip was run in MesenCE.**

Pad routine: bank 7 $D8A6, held $8A. Each stage compares it with $8B to find new presses. Controller 1 only.
Bits: A 80, B 40, Select 20, Start 10, Up 08, Down 04, Left 02, Right 01.

### Secret: skip stages

1. Get into the high score table and enter the initials **XVQ**.
2. Start a new game. On the screen that comes before a stage and waits for Start, hold exactly **Up + A + B**.

The game goes back to the title screen. Press Start there, and it is **the next scene's** turn. Repeat this to reach any scene from 2 to 7.

- The check is $C1E9: $8A must be $C8. It then searches the five high score entries for the letters $22, $20, $1B. Letters start at $0B for A ($C4D3), so these are X, V and Q.
- It adds 2 to the stage number $AA. Scene 1 is $AA = 12, scenes 2 to 7 are 0 to 10. Scene 7, the last one ($AA = 10), cannot be skipped.
- The table is in normal memory and is filled again at a restart ($C031), so the initials are lost when you press Reset.

Seen in MesenCE: with XVQ in the table, six skips led from scene 1 (On the Street) through 2 (The Warehouse), 3 (The Border Raid), 4 (The Alleys),
5 (The Railway Station) and 6 (Free the Hostage) to 7 (The Rooftop). With the initials AAA the same buttons did nothing. The score for the
table was set by hand (900000); the initials were typed in.

### Other checks

| Address | Buttons | What it does |
|---|---|---|
| $C11B-$C127 | Start, Select | title; Select switches $AF, one of two settings (tested when each stage starts its music) |
| $C273 | A or B | a choice before one stage |
| $C515 | D-pad, A | high score initials |
| bank 1 $81A4 and the same place in each stage | Start | pause |
