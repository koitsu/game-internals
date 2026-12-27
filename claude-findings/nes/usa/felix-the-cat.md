# Felix the Cat (U)

Felix the Cat (USA) (Hudson).nes

- MD5: 9ac05a0ec9d615e18c74b4c0b16844e6
- SHA1: b57b1c6e6933432694e920694cfa10dae5c5961b
- SHA256: b1e61cb8025094416d00025fc79487f20b464ac9b57c1925b27d3a6733681352

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

Two leftovers of the developers are in the game, a demo recorder and a way to clear a page of text. Neither can be used.

## Technical details

Mapper 4, 8x16K PRG. NMI $C0C0, RESET $FFD0.

Status: **from code, not yet run.**

Pad routine: bank 7 $C93A. Controller 1 is `$2D` held, `$2E` new, `$2F` previous; controller 2 is read into `$30`.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Result: no secret codes found

No routine compares a series of presses, and nothing in the game code reads controller 2.

### Other checks

| Where | What it does |
|---|---|
| Bank 7 $C3C4 | Title: Start begins. Waiting starts one of three demos |
| Bank 7 $E63C | Continue screen: Up/Down choose, A, B or Start confirms, with a countdown in `$6004` |
| Bank 7 $E33A, $E4F5, $E7E8 | Start skips text screens |
| Bank 7 $F6E4 | Start pauses. Nothing else is read during the pause |
| Bank 7 $E985 | Hold A or B to clear a text page. Nothing calls it: dead code |

The pad routine also has an unused demo recorder ($C966): with `$E4` set to something other than 0 or 1 it stores
controller 1 at $5800-$5FFF. The code only ever sets `$E4` to 0 or 1, so it never runs.

### Reset

RESET clears all memory ($0000-$07FF and $6000-$7FFF). No button check, no Reset counter.
