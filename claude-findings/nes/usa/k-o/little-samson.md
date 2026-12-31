# Little Samson (U)

Little Samson (USA).nes

- MD5: 605bd3622d482fe44b9f047059ad2e34
- SHA1: e431682ad1014abb724e46ff31e739dcdf353484
- SHA256: eaf482f2d3e05bc08639468c721bafeb5f943e90d7ace632fb4b06e2d0206e41

## Secrets

### Bring back all four heroes

A hero who has died is gone for good. This code brings all of them back with full energy.

1. After certain stages the game shows a scene with a moving sky and music. It lasts about 14 seconds.
2. During this scene press **Up, Down, Up, Down, Right, Left, Right, Left, A, B, A, B**.
3. Do **not** press Start. Wait until the scene ends by itself.

One wrong button blocks the code until the scene comes again. Select and Start are not counted, but Start ends the scene and the code is lost.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 16x16K PRG, 16x8K CHR. NMI $E0BE, RESET $E000, IRQ $E1A8.

Status: **from code, not yet run.**

Pad routine: the controllers are read at bank 15 $E7DF. new `$29`, held `$25`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: start with all four heroes

On the title screen press **Up, Down, Up, Down, Right, Left, Right, Left, A, B, A, B** (bank 7 $84B3, table $84E2), then **Start**.
The game begins with all four characters available ($84EE writes $0F into `$92` and `$A7`, one bit per character).

A wrong button blocks the code until the title screen comes again. Letting go between the presses is fine.

### Read again: the screen is a story scene, not the title

An earlier try on the title screen had no effect. The routine at bank 7 $8406 (entered at $800C) is called from bank 15 $D128 after the end of a stage, when the low seven bits of `$A2` are 8 (`$3F` = $28). The scene lasts 840 frames (`$8C`/`$8D` count down from $0348).

New presses `$29`; progress in `$D9` (0 to 11), $FF after a wrong press; `$D8` = $80 when the code is complete. Start leaves through $8471, which clears `$D8` again: so the "then Start" above is wrong. When the time is over, $84EE sets `$D8` = $40, `$92` = $0F, `$A7` = $0F and fills the energy ($87AF). A dead hero loses his bit at bank 12 $92F1.

To test: in the scene (`$3F` = $28, `$8D`/`$8C` counting down) enter the code: `$D8` = $80; after the scene `$92` = $0F and `$A7` = $0F.

Seen in MesenCE (26 December 2026): the scene was opened by hand from the title (`$90` = $40, and the jump at $CE1A taken out), and only one hero was left (`$92` = `$A7` = 1). The code in the scene: `$D8` = $80; when the scene had ended `$92` = `$A7` = $0F. With A instead of B as the last button `$D9` = $FF and both stayed 1.
