# Swords and Serpents (U)

Swords and Serpents (USA).nes

- MD5: 74f825ddd8f85535f267916598c0d1e9
- SHA1: a740b2ccd11e25ee4ca69fc3063b129bc075f0ad
- SHA256: 9e808bd88abfef9634d6d6734ea2a64b6edfcd8a08d2feede048c382f0af0c15

## Secrets

### Go to any floor

The player who leads the party does this while walking in the dungeon.

1. Hold **A** and keep holding it until the end.
2. Hold **Up**, tap **B**, let go of Up.
3. Hold **Right**, tap **B**, let go of Right.
4. Hold **Left**, tap **B**, let go of Left.
5. Hold **Down**, tap **B**, let go of Down.
6. Hold **Select**, also press **Start**. The words DUNGEON LEVEL and a number appear. Let go.
7. Choose the floor (1 to 16) with **Up** and **Down**. Press **A** to go there.

There is no time limit, and you can use it as often as you like. After a wrong button let go of everything and start again.

Confirmed: tried in the emulator.

Special passwords were not looked for.

## Technical details

Mapper 2, 8 x 16K PRG, bank 7 fixed at $C000. Status: **from code; the floor select was run in MesenCE.**

Buttons: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
`$29-$2C` = held buttons of players 1-4 (the game supports a four-player adapter).
`$82` = number of players (1, 2 or 4), `$89` = the player leading the party,
`$86` = the player being processed.

### Secret: floor select

While walking in the dungeon, the party leader **keeps A held for the whole sequence** and:

1. holds Up, taps B, releases Up
2. holds Right, taps B, releases Right
3. holds Left, taps B, releases Left
4. holds Down, taps B, releases Down
5. holds Select, then also presses Start, then lets go

A number appears. **Up/Down** changes it (1 to 16), **A** takes the party to that floor.

There is no time limit, but every change must match the table exactly. A wrong button starts the
sequence again; letting go of A at that point leaves it.

Seen in MesenCE: DUNGEON LEVEL 1 appears. Up four times makes it 5, and A takes the party to that floor.

#### Code

$C9A0 polls the pads in the main dungeon loop. A alone jumps to $C9F6, which only listens to
the leader. It compares the exact set of held buttons with the 19 bytes at $C9E3:

```
80 88 C8 88     A, A+Up,     A+Up+B,     A+Up
80 81 C1 81     A, A+Right,  A+Right+B,  A+Right
80 82 C2 82     A, A+Left,   A+Left+B,   A+Left
80 84 C4 84     A, A+Down,   A+Down+B,   A+Down
80 A0 B0        A, A+Select, A+Select+Start
```

After the 19th match it calls bank 6 $B6B8. That keeps the choice in `$8B` (0-15), reads a
starting position for the floor from the table at $B755 and loads the floor with $CBFA.
There is no limit on use.

### Nothing else found

The other uses of `$29-$2C` are movement, turning, menus, combat (A attacks, with Up or Down
for a different attack; B and Select open menus) and "press any button" waits.

**Reset:** $C049 has no signature check and no Reset counter.

### Not covered

Special passwords, and secrets that do not depend on buttons.
