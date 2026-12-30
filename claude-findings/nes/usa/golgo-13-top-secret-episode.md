# Golgo 13 - Top Secret Episode (U)

Golgo 13 - Top Secret Episode (USA).nes

- MD5: 1516302c5b4049396161efd34b537460
- SHA1: 9d3d822d51cc4582cf742fe70ccc181b23890447
- SHA256: 54b339a022edd29f6da47ac644cbf29fe1d7e4f821054f2a8411fb0601999dac

## Secrets

### Choose the act (two controllers)

1. Wait for the fourth picture of the opening, **Golgo 13's eyes** (about 42 seconds after switching on), and press **Start** there. The title screen opens.
2. On controller 2 hold **A + B + Up + Left**.
3. On controller 1 hold **A + B + Up** and press **Start**. Keep everything held on both controllers.
4. A number appears. **Up** and **Down** on controller 1 change it, **A** starts there.

You can choose 00, 02, 08, 0A, 0E, 12, 1A, 1E, 32, 38, 3B, 40 and 49. You start with 50 bullets, but with 0 bullets at number 00.

Confirmed: tried in the emulator. 49 and 3B were tried.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $C081, RESET $C000.

Status: **from code; the title screen code was run in MesenCE.**

Pad routine: bank 7 $C2D9. `$010B` held for controller 1, `$010C` held for controller 2, `$010D` new for controller 1.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: act select (needs both controllers)

1. Let the opening run until its fourth scene, then press **Start** to jump to the title screen. (See the note below.)
2. On controller 2 hold **A + B + Up + Left**.
3. On controller 1 hold **A + B + Up** and press **Start**. Keep everything held on both controllers.
4. A two-digit number appears instead of the first act. **Up** and **Down** on controller 1 change it, **A** starts there.

The check is at bank 7 $FD7E: `$012A` must be 3, controller 1 must be exactly $1B (Select does not matter) and
controller 2 exactly $53.

The number is a scene number, written in hexadecimal. Only these can be chosen (table $FE8C):
00, 02, 08, 0A, 0E, 12, 1A, 1E, 32, 38, 3B, 40, 49. You start with **50 bullets** in every choice but 00, which gives 0 (`$3A`/`$3B`: each
shot takes one away, bank 1 $B048, and the most you can have is 400, $AE6D). `$2B` is only a place on the screen, row and column in one byte: $77
puts the gun sight in the middle (bank 7 $F4E8-$F503).

Note on step 1: `$012A` is the number of the last opening scene shown. The scenes set it to 0, 1, 2, 3 and 4 in turn
(bank 5 $816E, $81EE, $8239, $82FE, $8364), so Start has to be pressed after the fourth scene has appeared and before
the fifth. Which picture that is has to be looked up by running the game. Waiting for the title without pressing
Start leaves 4 there, and the code fails.

Seen in MesenCE: the fourth scene is the picture of **Golgo 13's eyes**, about 42 seconds after power-on. Start there opens the title screen, and the code works.
The number first shows 49, because the held Up already changes it. 49 and 3B were tried, and both start at another place.

### Leftover: a microphone trick that does nothing here

During the opening, bank 1 $80FD watches bit 2 of $4016 and counts how often it changes to 1. That bit is the microphone in
controller 2 of the Japanese Famicom. $85B9 would then show a message if the count was 20 or more. In this version the
call goes to $85B8, one byte earlier, which is an RTS, so nothing ever happens. The NES has no microphone anyway.

### Other checks

| Where | What it does |
|---|---|
| Bank 5 $838E | Opening: Start skips to the title |
| Bank 5 $83EF | Title: Start begins |
| Bank 7 $E60C | Start pauses |
| Banks 3, 4, 6, 7 | Moving, shooting, aiming, mazes and dialogues, each a single button test |

### Reset

RESET clears memory without looking at the pad. No Reset counter.

### Read again in the code (26 December 2026)

The bullets are given by bank 7 $FE38-$FE46: `$3A` = $32 (50) for every choice except 00, where it is 0. This part was not looked at in the emulator.

To test: after the start with any number but 00, `$3A` = $32.

Seen in MesenCE (26 December 2026): number 12 chosen: `$3A` = $32 and the text "Golgo-13 passes through his adversary's Berlin hideout" came.
