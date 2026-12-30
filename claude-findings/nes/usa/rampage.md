# Rampage (U)

Rampage (USA).nes

- MD5: 00a231995bbad1e1f19f6e852416cc64
- SHA1: f4bcdb31b2280469b4761067d4a30c0ddbb031f0
- SHA256: dd318f8fa4240994358a4c9795991f512bd823a4c0c39470641e3cd861126fbb

## Secrets

### Choose the day

You need two controllers and good timing.

1. On the title screen press **B + Select** on controller 1 and **B** on controller 2, **all in the very same moment**. Try as often as you like. The title stays for about 10 seconds.
2. Press **Start** and choose the monsters.
3. If it worked, a screen SECRET COMMAND, DAY SELECT now appears. **Left** and **Right** move between the digits, **Up** and **Down** change them.
4. Press **Start** or **A** to begin.

There is no sign before step 3.

Confirmed in the emulator: the screen appears. Starting on a later day comes from reading the game's code.

## Technical details

Mapper 4, 8x16K PRG, 8x8K CHR. NMI $DA41, RESET $FC99, IRQ $DAC6.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: bank 7 $E488. Controller 1 held $81, new $83; controller 2 held $89, new $8B.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: choose the day

On the title screen press **B + Select on controller 1 and B on controller 2, all at the same moment**. Then press Start and choose the monsters as usual. After that a screen comes up where you can enter the **day** you want to start on.

There: Left and Right move between the two digits, Up and Down change them, Start or A goes on. 00 is turned into 01.

The hard part is the timing. $F331 reads the *new* presses, and a press is new for one frame only:

```
F331 lda $008B / cmp #$02   ; controller 2: B, just now, nothing else
F338 lda $0083 / cmp #$06   ; controller 1: B and Select, just now, nothing else
F33F lda $058E / cmp #$FF   ; not done yet
F346 lda #$01 / sta $058E   ; day select on
```

All three buttons have to go down within the same 1/60 second. You can try as often as you like while the title is up (about 10 seconds, $C2CB). There is no sign that it worked until the monsters are chosen. $C0DA then calls the day screen $C37B, which puts the day in $B4, the city in $B5 and the place in the city in $B6.

Seen in MesenCE: the screen is headed SECRET COMMAND, DAY SELECT and shows 01 DAY. I did not choose a later day.

### Leftover

$FAF4 counts up a three-digit number while A is held and ends the stage with Start. Nothing calls it.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $CA0C, $A160 | A, B, Select, Start | End the demo and the ending |
| $CA28 | Start | Pause |
| $CA63, $CAC0 | B | A player who is out joins again |
| $F48D | Select, Start, A | Choice of monster |

### Reset

$FC99 clears all RAM. No warm-boot check.
