# Gun-Nac (U)

Gun Nac (USA).nes

- MD5: 77fede7f2788b66f3bf0b6afded82770
- SHA1: 8f96a9473da779049c5424dc473fed812f58ef8f
- SHA256: 16fb92ac135f5762d3242004cf0c12cbd55d2034c86bbaa92a28d356f916ef3e

## Secrets

### Control room

1. Hold **A + B** while you switch on or press Reset, until the menu GUN-NAC CONTROL ROOM appears.
2. **Up** and **Down** choose a line, **Left** and **Right** change it, **Start** begins the game.

You can choose the difficulty, ricochet of bullets, and whether sprites or speed come first. In the line SOUND TEST **B** plays the number and **A** stops it.

Confirmed: tried in the emulator.

### Choose the area

In the control room set SOUND TEST to **5**. Now the line AREA can be changed, up to 8.

Confirmed: tried in the emulator.

### Cannot die (NON DEATH)

1. Watch the opening story without pressing Start.
2. Hold **A + B** and nothing else before the last page, "RUMOR HAS IT ...", ends (about 65 seconds after switching on). The page "DEATH & NON-DEATH FREE SELECT MODE OK!" follows.
3. Go to the control room: hold **A + B** and press Reset.
4. There is a new line DEATH. **Right** changes it to NON DEATH.

Confirmed: tried in the emulator.

### Money in the first shop

In the very first shop hold **Select + Left** while you close the last page of the welcome text with **A** or **B**. You have 10 dollars, even if the shop still shows 0.

Confirmed: tried in the emulator.

### Money turns into bombs

In a shop put the cursor on **4.END**, hold **Right** and press **Start**. From now on every 10 dollars you collect become a bomb.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $EF85, RESET $E000, IRQ $F20B.

Status: **from code; all secrets were run in MesenCE.**

Pad routine: bank 7 $E5D9. `$16` new, `$18` held. Controller 1 only.
A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: GUN-NAC CONTROL ROOM

**Hold A + B while the console is switched on or Reset is pressed, until a menu headed GUN-NAC CONTROL ROOM appears.**
(Bank 0 $8DEB.) Up/Down choose a line, Left/Right change it, Start leaves and begins the game.

It has a sound test (B plays, A stops; $9354-$9369), the game level (NOVICE, INTERMEDIATE, ADVANCED, EXPERT), ricochet of bullets on or off, and
whether sprites or speed have priority.

### Secret 2: choose the area

**In the control room set SOUND TEST to 5. The AREA line can then be changed, up to 8.** ($9387: without this, Left and
Right do nothing on that line.)

Seen in MesenCE: with SOUND TEST-05 the line changes to AREA-3, and `$0180` is still 3 when the first shop opens.

### Secret 3: DEATH / NON DEATH

**Watch the opening story without pressing Start. When its last page, "RUMOR HAS IT THAT THERE IS A POWERFUL INVADER...",
is about to end, hold A + B and nothing else.**

The page "DEATH & NON-DEATH FREE SELECT MODE OK!" follows (bank 0 $AAB8). `$F2` is set, and the control room gets one more
line where DEATH can be changed to NON DEATH ($93F9). RESET clears `$F2` only when the memory signature is lost or `$0180` is 9
or more, so go to the control room with Reset + A + B.

Seen in MesenCE: I held A + B from soon after power-on until the page appeared, about 65 seconds. After Reset with A + B the control room has the
line DEATH, and Right changes it to NON DEATH. **The choice survives Reset**, both a plain one and one with A + B.

Seen in MesenCE, leaving the ship alone in area 1 for 75 seconds: with DEATH all ships are lost and the game is over within the first 45 seconds.
With NON DEATH the first ship is still flying at the end and none is lost.

### Secret 4: money in the first shop

**In the very first shop, hold Select + Left while closing the last page of the welcome text with A or B.**

Your money becomes `$10` (`$018E`=10). Works once in a game ($9C6B, `$32` bit 6).

Seen in MesenCE: `$018E` becomes 10. The menu still says "YOU NOW HAVE # 0", but the money is there: buying a weapon for $10 works
and takes it from level 1 to 2.

### Secret 5: money turns into bombs

**In a shop put the cursor on 4.END, hold Right and press Start.**

The shopkeeper says "I'LL GIVE YOU THIS, THEN. IT AUTOMATICALLY CONVERTS MONEY TO A BOMB EVERY TIME YOU SAVE $10." From then on
every $10 you collect becomes a bomb (bank 0 $A023, bank 1 $8FB6). The same offer is made by itself if `$0180` is 8, the
last area.

Seen in MesenCE: the shopkeeper says it. With $10 in hand, picking up $3 then left $3 and one bomb more. Without the trick the same
pickup gave $13 and no bomb. I moved the ship onto the money by changing memory.

### Leftover: debug switches

$FFF9 is 0 in this ROM. If it were not, the control room would show more lines (weapon and bomber),
Select during the pause would create items, the money in secret 4 would be 30, and Up + Start at the title would open another test
screen at bank 0 $95F9. It cannot be changed from the console.

### Reset

$E01E looks for $AC $53 at `$07FE`. If they are there and `$0180` is below 9, memory is kept, with the settings. The area is not: $E08E sets
`$0180` back to 1. Seen in MesenCE: area 3 is 1 again after Reset. An earlier version of this file said that the area is kept. No
Reset counter.

### Read again in the code (26 December 2026)

The sound test was read once more: B plays ($9354, sound routine $ED3B) and A stops ($9363, $ED56). Nothing is left to test.
