# Doraemon (J)

Doraemon (Japan) (Rev 1).nes

- MD5: cbae89f0c3747575322dd219ad1cccc9
- SHA1: 71322777250ea6573554ea04538f1b2ae9b76b83
- SHA256: 842318dbe28483982f6a67fad66cc3d82c7eaea517d37a1e7ef4501a80f0b7e5

Doraemon (Japan).nes

- MD5: 94d9e4b9d094d00f0ca80fd1b4ff99b6
- SHA1: 2b6e2231a9d5e0fad2459d855d6c2a159c53ad58
- SHA256: b8680e8e6e99bdbbad92ee6e40b667fddc5a42fc39a1a75742472610071b4ac9

## Secrets

### Walk through the map of the third world

1. Before the **third world** begins (or its demo), hold **A + B + Select + Start + Up + Left** on controller 1 and **A + B + Down + Right** on controller 2.
2. Keep everything held until the world starts.
3. Now each direction on controller 2 takes you one screen further in the map of this world.
4. **A + B** on controller 2 leaves the world.

Confirmed: tried in the emulator.

### Choose the world

1. On the title screen press **Select**: once for world 2, twice for world 3, not at all for world 1. Nothing on the screen shows this.
2. Hold **A + B** and press **Start**. The world begins at once.

Confirmed: tried in the emulator with all three worlds. World 3 works only with the first release: the file "(Rev 1)" is damaged there, see below. With Start alone the game began as usual.

### Let Gian sing (world 2)

1. In **world 2**, the shooting game in space, find your friend Gian, the big one, and take him with you.
2. Make noise in the **microphone** of controller 2 for about one and a half seconds, without a break.

All enemies on the screen are gone. It works only once.

Confirmed: tried in the emulator. The noise was given as a signal on the controller port, and Gian was put beside Doraemon by hand. Without him or without the noise nothing happened.

### Call Dorami (world 3)

1. In **world 3**, under the sea, go to the screen that is 6 to the right of the first one and 2 below it: a dark cave with a floor of yellow stones.
2. Make noise in the **microphone** for one second without a break.

The cave flashes, and Doraemon's little sister Dorami appears. She brings four things that are otherwise spread over the map, among them a key. It works only once.

Confirmed: tried in the emulator. The screen was reached with the test mode below, not by swimming. Without the noise nothing happened.

### Shout yourself back to the title (world 3)

1. Stay on the first screen of **world 3** and stand in the left corner on the ground, close to the rock.
2. Make noise in the **microphone** for one second.

The game is over at once, and the title comes back. It looks like a leftover: the program jumps to a place where there is nothing any more.

Confirmed: tried in the emulator, with Doraemon held in the exact place by hand. What a real Famicom does there is not known.

## Technical details

Mapper 66, 8x16K PRG, 4x8K CHR. NMI $813C, RESET $8098, IRQ $8098.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 0 $8167, bank 2 $8167. `$1F` / `$1D` = held buttons of controller 1 / 2, `$21` = both together (without Select and Start of controller 2), `$24` = counts down for 20 frames after every noise in the microphone.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Test mode on two controllers

When the game starts, hold **A + B + Select + Start + Up + Left on controller 2** (`$1F` = $FA) and **A + B + Down + Right on controller 1** (controllers mixed up, see below) (`$1D` = $C5). This sets `$E0` = 1.

With it, the title goes to bank 4 $844E: each direction on controller 1 calls a routine of its own ($A619, $A63A, $A65D, $A688) and **A + B** alone calls $AF6F. It looks like a selection that you change with the D-pad and confirm with A + B. What it selects is not known.

### Other places with more than one button

- bank 4 $8342: `lda 1D; cmp #C5; bne 834C; lda #01; sta E0; ldx #7F; txs; lda DC` (A + B + Down + Right)

### Version: first release

Mapper 66, 8x16K PRG, 4x8K CHR. NMI $813C, RESET $8098, IRQ $8098.

The scan gives the same result as for the first ROM.


The addresses above the version sections are those of `Doraemon (Japan) (Rev 1).nes`.

### Read again in the code (26 December 2026)

**The controllers were mixed up above.** `$1F` = $FA is **controller 1** (A + B + Select + Start + Up + Left) and `$1D` = $C5 is **controller 2** (A + B + Down + Right).

**When:** the check stands at bank 4 $8328 and runs once when bank 4, the third world, is started: from bank 6 $8412 / $8CE0, or when its demo starts ($82AD). It is not on the title.

**What:** with `$E0` = 1, $844E looks at controller 2: the four directions move by one screen in a map of 8 x 8 screens (`$DF`, `$89`, `$8A`). A + B without a direction runs $AF6F and goes back to bank 6 ($8048).

Eight buttons with Up + Left and Down + Right are possible on a normal pad.

To test: start of the third world with the ten buttons held: `$E0` = 1. Then Right on controller 2: `$DF` changes and another screen is drawn.

Seen in MesenCE (26 December 2026): Rev 0, with the demo of the third world, which comes by itself about 2 and a half minutes after switching on. The ten buttons were pressed on the black screen just before it: `$E0` = 1. Right on controller 2: `$DF` from $0A to $0B and another screen of the map with other colours came. Pressed 12 frames earlier, Start still counted for the demo before it and the title came back. The start of the third world in a real game, A + B, and Rev 1 were not tried.

### World select

Bank 6 $84D2: every new press of Select on the title raises `$3C` (0 to 2, then 0 again). After Start $83EE looks at `$21`: with A + B ($C0) `$3B` becomes $80 and the program goes to world `$3C` + 1 ($8000, $800B or $8016). Without them it goes to $8C3B, the opening.

Seen in MesenCE (31 December 2026): Select 0, 1 and 2 times, A + B held, Start: the town, space and the sea. Control run with Select twice and Start alone: the opening.

### Microphone

The pad routine (bank 0, 2, 4 and 6, $8188) sets `$24` = 20 whenever bit 2 of $4016 changes.

- World 2, bank 2 $8B65: only while `$7C` = 3 (Gian follows you) and `$BA` = 0. After 96 frames of noise all enemies (`$0558` to `$055E`) that are alive become $78, and `$BA` = 1.
- World 3, bank 4 $849E: on screen `$DF` = $16, once (`$D0`), after 60 frames of noise: the four things with the numbers $18 to $1B are put on this screen, and `$CE` = 1 shows Dorami.
- World 3, bank 4 $842B: on screen `$DF` = 0, only at `$8C` = $25 and `$8D` = $BB, after 60 frames: `jmp $FC00`. At bank 5 $FC00 both releases have only $FF.

Seen in MesenCE (31 December 2026): world 2: `$7C` = 3 by hand, ten noises: `$BA` = 1 and an empty screen; `$7C` = 0 with noise, and `$7C` = 3 without noise: the enemies stayed. World 3: `$DF` = $16 reached with `$E0` = 1 and controller 2, then `$E0` = 0 and seven noises: a red flash, then Dorami and four things; without noise nothing. First screen with `$8C` and `$8D` held by hand: $844B ran and in the same frame Reset ($8098); without noise the game went on.

### The file "(Rev 1)" is damaged

It differs from the first release only in two places of 32 bytes, bank 4 $AB41-$AB60 and $AF40-$AF5F, in the middle of the code of world 3. Most bytes there are $FF, and what is left makes no sense as a program. So it looks like a bad copy and not like a new version.

Seen in MesenCE (31 December 2026): world 3 began, and before you could play the game was back at the title. The first release has no such problem.
