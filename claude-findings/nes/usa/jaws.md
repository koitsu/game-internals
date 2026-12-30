# Jaws (U)

Jaws (USA).nes

- MD5: 89cd417134089abd87c2592b3e5bf7f1
- SHA1: c102da80b2ded9364ebd707df14cbc3bd40bd65a
- SHA256: 0c65060d6b9551bb470653b9a7ae364b277a0a79c688a7880da3334709a299ee

## Secrets

### Test mode

1. Hold **B + Up + Left** on **controller 2**, and nothing else there, while you switch the console on or press **Reset**.
2. Let go. The test mode stays on until the next Reset. It gives you the three things below.

Confirmed: tried in the emulator.

#### Sound test on the title screen

Use controller 1. The number uses the digits 0 to 9 and A to F.

- **Right** and **Left**: next or previous number
- **Down** and **Up**: 16 numbers forward or back
- **A**: play
- **B**: stop
- **Start**: begin the game

#### Start a dive anywhere on the map

1. Press **Start** on controller 1 to pause.
2. Hold one of these on controller 2:
   - **A**: "You've hit Jaws!" Jaws is there at once.
   - **B**: "You've hit something!" Jaws comes later in the dive.
   - **A + B**: "You've hit something!" Jaws does not come at all.
3. Press **Start** on controller 1 to end the pause.

How the last two dives differ comes from reading the game's code only.

#### Help during a dive

1. Press **Start** on controller 1 to pause.
2. Hold one of these on controller 2:
   - **A**: the dive ends as if you had finished it
   - **B**: Jaws has lost all its strength, and the final battle begins
   - **A + B**: 9 lives
3. Press **Start** on controller 1 to end the pause.

## Technical details

Mapper 3, 2x16K PRG, 4x8K CHR. NMI $8A7B, RESET $8100.

Status: **from code; the test mode was run in MesenCE.**

Pad routine: $8C87. `$0330`/`$0331` held, `$0332`/`$0333` new.
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: test mode

**Hold B + Up + Left on controller 2 while you switch the console on or press Reset.** Nothing else may be held on
controller 2.

RESET reads the pads once. If controller 2 is exactly $52, `$0308` becomes $80 ($813C). It stays on until the next Reset.
You can then let go. There are three features:

#### Sound test on the title screen ($81D8)

Use controller 1. The number of the sound is shown on the screen in hexadecimal.

| Button | What it does |
|---|---|
| Right / Left | number +1 / -1 |
| Down / Up | number +16 / -16 |
| A | play |
| B | stop |

Start begins the game as usual.

#### On the map ($83DA)

Pause with Start. **Hold A, B or both on controller 2** and press Start on controller 1 to end the pause. A dive starts at
once, wherever you are:

| Held on controller 2 | Encounter `$034B` |
|---|---|
| A | 0: "You've hit Jaws!" Jaws is there at once |
| B | 1: "You've hit something!" Jaws comes later in the dive |
| A+B | 2: "You've hit something!" Jaws does not come at all |

The same three kinds occur in normal play:

- **Kind 0** is what you get when Jaws himself touches your boat on the map ($9DC5-$9DD2).
- For any other hit the game picks **kind 1 or 2 by chance** ($8374-$837E). The screen says the same for both, so you cannot tell them apart.
- In kind 1 **the nearer Jaws was on the map, the sooner he comes**: about 4.3 seconds for each step of distance, plus 4.3 ($9FDA-$A010). There are never
  more than 3 creatures at once.
- In kind 2 there can be up to 4 creatures at once in later dives ($A75A, table $BF48).

These differences are from code only.

With B or A+B, `$0344` also goes down by 1. **`$0344` is the distance to Jaws on the map**, not your power: it is the larger of the
two distances across and down, in steps of 16 ($9DDD-$9E02). It sets how fast the receiver beeps ($A7D1-$A81E, table $A87F), and
the dive uses it as a start value ($9FE3).

#### During a dive ($84DF)

Pause and end the pause in the same way:

| Held on controller 2 | What happens |
|---|---|
| A | the dive ends as if you had finished it |
| B | the game acts as if Jaws had just lost all its strength, and goes to the final battle |
| A+B | 9 lives |

Seen in MesenCE: all of it works. The number appears on the title, A, B and A+B set `$034B` to 0, 1 and 2 on the map, and during a dive A leads back to the
map, B to the final battle, and A+B sets the lives `$0387` to 9.

### Reset

RESET clears the RAM, so there is no warm start and no Reset counter. The only button check is the one above.
