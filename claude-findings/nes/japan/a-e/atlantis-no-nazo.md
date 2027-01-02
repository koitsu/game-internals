# Atlantis no Nazo (J)

Atlantis no Nazo (Japan).nes

- MD5: c2fc9e532311230131b14feee3c13fc4
- SHA1: 432da03f6fe599a27a30a8bb438c454d707d1314
- SHA256: ba91bb87d51e094bc0ee3980d614d31f0ea3a6f08a1dc549fd9854f3f20b0d49

## Secrets

### Skip zones

1. On the title screen press **Select 33 times**.
2. Press **A on controller 2** exactly **22 times**.
3. On controller 1 hold **A + B** and press **Start**.
4. In the game press **Select** at any time to go to the next zone.

Count well: one press too many and it does not work. Be quick, because after about 20 seconds without Start the demo begins.

Confirmed: tried in the emulator.

### Lives that never run out

1. On the title screen press **A on controller 2** exactly **11 times**.
2. Press **B on controller 1** exactly **22 times**.
3. Press **Start**. You still die, but no life is taken away.

Confirmed: tried in the emulator.

### Start with the star, so that enemies do not hurt you

1. On the title screen press **B on controller 1** exactly **32 times**.
2. On controller 1 hold **A + B + Select + Up**. This is press number 33 of B.
3. On controller 2 hold **Down**.
4. Keep everything held and press **Start**.

You begin with the star, and it stays with you in the next zone.

Confirmed: tried in the emulator.

### A short way to the last zone, with 4,000,000 points

1. Go to the **20th zone** (the number is shown before the zone begins). Three big stone heads stand there, to the right of the start.
2. Stand in front of the **first** head and throw dynamite. Wait until it explodes. Do this exactly **7** times.
3. Do the same exactly **5** times in front of the **second** head and exactly **8** times in front of the **third**.
4. After the last explosion you are taken to the FINAL ZONE. Walk to the left there and you get 4,000,000 points.

Only the place where you stand counts, not what the dynamite hits. With one explosion too many it does not work; leave the zone and start again. The words KEY WORD -NAGOYA- in the sky are the hint: in Japanese 7, 5, 8 can be read "na, go, ya".

Confirmed: tried in the emulator.

### From the 69th zone to the 86th

1. Go to the **69th zone**. Bees fly around here.
2. Walk right to the **big pyramid**. Stand on the ground in front of it, with its top just to the right of your head, below the door in the sky.
3. Press **Down 50 times**. Nothing shows that it counts.
4. After the last press you are taken to the 86th zone.

Only presses at exactly this place count; one step to the left or right is wrong. If you die, you must start again with the counting, so be quick: with fast pressing the bees did not come in time.

With **Skip zones** above, 68 presses of Select bring you from the 1st zone to the 69th.

Confirmed: tried in the emulator. The way there was not played: the 69th zone and the place where you begin in it were set by hand.

## Technical details

Mapper 184, 2x16K PRG, 2x8K CHR. NMI $8044, RESET $8000, IRQ $FFF9.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line.

Pad routine: the controllers are read at bank 0 $83F0, bank 0 $8568. Buttons in `$0216`, `$0207`, `$0206`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### A counter puzzle that leads to one zone

Bank 1 $C390 counts three things in `$03CD`, `$03CE` and `$03CF`. When the counts are exactly 7, 5 and 8 (table $C3BE), the zone number `$0196` becomes $E8, and $C22E treats that number as a special case. It counts only while `$026E` = $FF and the object number `$0210` is $19 to $1D. What you have to do for it was not worked out. (Solved below.)

### Read again in the code (26 December 2026)

What is counted: bank 1 $C384 runs only when `$026E` = $FF. $98D6 counts the fuse of the dynamite in `$0268` down and sets `$026E` to $FF for the one frame when it reaches 2, so this is **the explosion of your dynamite**. `$0210` is the column of the player (the scroll routine at $8FCF subtracts $20 from it, the dynamite takes its place from it at $9766). So:

- player in column $19 (25): `$03CD` + 1, needed 7
- column $1B (27): `$03CE` + 1, needed 5
- column $1D (29): `$03CF` + 1, needed 8

The comparison is exact and is made after every explosion ($C3AA). `$01A0` must be 0.

Where: the routine is number $13 of the table at bank 0 $BEA6, indexed with `$0192`, the first byte of the zone's record (records of 4 bytes at $D5E0, number of the zone's data in `$0196`). Records with $13 are $B1, $D4 and $E9. The list of the zones at $FEE5 holds only $B1, at place **19**. That zone starts in column $0D. $D4 and $E9 are not in the list, they are reached in other ways.

Then `$0196` and `$01C2` become $E8: the main loop leaves the zone ($81C0) and loads record $E8 (`63 6F 30 E9`, start column $6F). It has its own routine at $C3DB: a big object at `$0294`/`$0295`, and when the player reaches column $6B, `$01A0` = $FF and sound $64. The counters are cleared with the page $0300 when a zone is loaded ($8C8D).

To test: the 20th zone (`$019E` = 19, `$0196` = $B1). Stand with `$0210` = $19, throw dynamite 7 times; $1B 5 times; $1D 8 times. Check `$03CD`, `$03CE`, `$03CF` = 7, 5, 8; success: `$0196` = $E8.

### Three codes on the title (found 26 December 2026)

The earlier reading missed these. While the title waits, bank 0 $82CB counts new presses: `$015E` Select (both controllers), `$015D` B on controller 1, `$015C` A on controller 2. `$015F` is what is held on both controllers together, as it was in the frame before Start. After Start $82F0 compares:

- `$015E` = $21, `$015C` = $16, `$015F` = $C0 (A + B): `$019F` = $FF. $818E: Select goes to the next zone of the list $FEE5 (up to $63).
- `$015C` = $0B, `$015D` = $16: `$0191` = $FF. $81E3 then does not count the lives `$0194` down.
- `$015D` = $21, `$015F` = $EC (A + B + Select + Up + Down): `$0457` + 1. This is the state in which $B23A, $B24F and $B266 leave out the contact with enemies. It is kept from zone to zone ($81DB) and ends at $B2E4.

A held button counts as one press. Up and Down come from two controllers because one d-pad cannot give both.

Seen in MesenCE (26 December 2026): (1) `$019F` = $FF; each press of Select went one zone on, 19 presses led to zone 19 (`$0196` = $B1). (2) `$0191` = $FF; `$0194` stayed 6 where the same moves without the code brought it from 6 to 3. (3) `$0457` = 1; the same walk cost no life, the 2nd zone was reached with the star shown beside the lives, `$0457` was still 1. With 34 presses of B `$0457` stayed 0. How long the star lasts was not looked at. (4) In zone 19, reached with the first code: 7, 5 and 8 explosions with `$0210` = $19, $1B and $1D: `$0196` = $E8, FINAL ZONE, then 4,000,000 points after walking left. With 7, 4 and 8 nothing happened.

### Down 50 times in the 69th zone (found 1 January 2027)

The screen shows the place in the list of zones plus 1: place 0 is "1ST ZONE", place 19 "20TH ZONE". Earlier versions of this file said 19th zone.

The table at bank 0 $BEA6 has a routine for every zone. Most of them only return or change colours. Number $44 (`$0192`, data $0C, the 69th zone) is bank 0 $BFED. It runs when the game is not paused (`$0152` = 0) and the player is at `$0210` = $83 and `$0212` = $70, the height of the ground there. Each new press of Down (`$0207`, either controller) then adds 1 to `$03CF`. At exactly $32 (50) `$0196` = $C0 and `$01C2` = $FF: the zone at place 85 of the list, "86TH ZONE". A new zone or a lost life clears the counter.

Seen in MesenCE (1 January 2027): the 69th zone was loaded by hand (`$0196` = $0C) and its start column (ROM $D611) changed from $05 to $83 in the memory of the emulator. 50 presses: `$0192` = $55 and "86TH ZONE", no life lost. 49 presses: nothing. 50 presses with the start column $82 or $84: `$03CF` stayed 0. With slow presses (16 frames each) the bees took a life first, and `$03CF` began again at 0.
