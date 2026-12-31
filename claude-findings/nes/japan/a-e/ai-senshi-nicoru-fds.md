# Ai Senshi Nicoru (disk)

Ai Senshi Nicol (Japan).fds

- MD5: 02719e99f427e8029d9d25532815d3f0
- SHA1: 5ac7554a1b0748ba74e38198149c716d9c0e5899
- SHA256: 5c98779cde3f90d33eb8f3a120cc57bd2462d4e505874281a5c008c89ced6277

## Secrets

### Start in area 2 or 3

1. Wait until the title has stopped sliding in. (A Start before that only stops the movement.)
2. Hold **A + B + Right** for area 2, or **A + B + Left** for area 3.
3. Press **Start**. You can let go when the bridge appears.

Confirmed for area 2: tried in the emulator. For area 3 the code was accepted, but the area did not load in the test, because changing the disk side failed.

### Skip the opening scene

Hold **Select** right after you press Start. The opening scene is left out.

Confirmed: tried in the emulator.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; the choice of the area was run in MesenCE.**

Pad routine: the disk system BIOS reads the controllers. `$F5` new, `$F7` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: start in area 2 or 3

**Title: hold A+B+Right or A+B+Left and press Start** (file 5 $64D4).

`$4F`, the area number, is then not 0:

| Buttons | Start |
|---|---|
| A+B | Area 1, as always |
| A+B+Right | Area 2 |
| A+B+Left | Area 3 |

The buttons are read once, just after Start and before the opening scene, so you can let go when the bridge appears. While the title is still sliding in,
the first Start only completes it; hold the buttons for the second one.

Seen in MesenCE: `$4F` is 0 with Start alone, 1 with A+B+Right and 2 with A+B+Left. Area 1 begins on a tiled floor and
area 2 on a green field between rocks. Area 3 did not load in my test, because the change of the disk side failed.

### Other checks

| Where | What it does |
|---|---|
| File 3 $BC52 | Title: Select changes the mode, Start begins |
| File 3 $CCBE | Start pauses |
| File 5 $600B | Hold Select to skip the opening scene |

Seen in MesenCE (26 December 2026): with Select held from the press of Start, the game goes straight to the screen HELP ME NICOL / WAIT, without the scene on the bridge.
