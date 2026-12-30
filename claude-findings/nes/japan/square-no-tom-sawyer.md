# Square no Tom Sawyer (J)

Square no Tom Sawyer (Japan).nes

- MD5: b7e85ec90d071443ea69614c02a7a0a0
- SHA1: 836eec5f90f2e4e33794102feda90a609d74336a
- SHA256: fb26bf8b6a4041ec56a46dda7bc20365eeffd41eec064629209bf8c787cc97e6

## Secrets

### Sound test

1. After the logos a menu with CONTINUE, START and SPEED comes.
2. On **controller 2** press **Up, Up, Down, Down, A, B, Up, Down**.

A desk with a radio comes. **Right** and **Left** on controller 1 change the number (1 to 30), and the music changes at once. To leave, press **Start + Select**.

Confirmed: tried in the emulator.

### Six hidden functions, chosen by a name

You need a saved game in which the special move of the **first character** has one of these names. You choose this name yourself in the game, on the katakana keyboard. (That it is the name of the special move was read in the code, and it is very likely but not certain.)

1. Go to the same menu, hold **Start on controller 1**, and enter the code of the sound test on controller 2.

| Name | What you get |
|---|---|
| **サンプンタイマ** (3-minute timer) | a landscape rolls past, and after exactly 3 minutes music plays |
| **オワリガミタイナ** (I want to see the end) | the ending |
| **ハンニャカヨケル** | hidden letter: a joke about a dinosaur |
| **ロケットハナビ** (rocket fireworks) | hidden letter: a summer poem with nicknames of the makers |
| **サルビアノハナ** (salvia flower) | hidden letter from Hoshino Nobuyuki, about his two daughters |
| **ウチノキンギョ** (our goldfish) | hidden letter about the writer's goldfish |

With any other name you get the sound test. A letter stays until you press **Start + Select**.

Confirmed: tried in the emulator. The names were put into the memory by hand.

### One more hidden letter: White Rabbit

1. Call the special move of the first character **ホワイトラビット**.
2. In the menu for special moves choose the one to look at your move, and hold **B on controller 2**.

The name is wiped out and a letter from "Rabbit" to many friends comes. It even offers a prize for the first people who write to him about it.

Confirmed: tried in the emulator, but started by a changed program. Which menu it is comes from reading the game's code.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $C114, RESET $C24A, IRQ $C736.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 15 $C2F9. `$AA`-`$AD`; controller 2 in `$28`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: hidden functions, chosen by your name

On the map screen press on **controller 2**: **Up, Up, Down, Down, A, B, Up, Down** (bank 8 $8E7B, table $8D1D), with **Up held on controller 1** when the last button goes down.
The game then compares the hero's name (`$7E17`) with a list at $8D25:

- name 1 of the list: a scrolling scene that never ends ($8CA2), probably the credits,
- name 2 of the list: another program part ($976C),
- names 3 to 6: only a window ($8D0E),
- no match, or Up not held: a window with a number or text ($8C8D).

The names are stored as numbers of kana tiles. I did not decode them, so I cannot say which names to type.

### Read again

- The button to hold on controller 1 is **Start**, not Up: $8C5B tests $08, and with the bit order of this game (A=01) that is Start. `$28` is filled from controller 2 by $8EB2 just before the comparison; $C045 fills it from controller 1 afterwards. Do not hold Select too: Start + Select resets the game ($C310).
- The order is counted in `$621C`; letting go between two presses is fine, a wrong button starts it again.
- The names use the numbers $5B to $CB, 8 for each name, filled up with $8F. The small letters in bank 5 (from $BB00 on) stand in another order: with $8F as the blank, the numbers $5B-$84 would be frame pieces and not letters. So the six names are still not decoded; the table of the name screen has to be found first.

To test: map screen, controller 1 Start held, controller 2 eight buttons: `$621C` reaches 8 and a window opens ($8C5B). Then put the eight numbers from $8D25 into `$7E17` by hand and do it again.

### Read again: the names decoded

- It is not a map screen but the menu after the logos ($8B0C). `$621C` counts to 7 and goes back to 0 with the last button.
- Without Start on controller 1, or with another name, $8C8D calls bank 5 $B200: the sound test, number `$6183`.
- `$7E17` is the saved copy of `$0590`, 8 letters for each character, filled by the keyboard in bank 13 ($B37B; texts for ひっさつわざ at $BCF4). Letters: tile = number + $70 in the font at bank 5 $B718. $5E-$89 katakana ア-ワ, $8B ン, $8D ッ, $8F blank, $90-$C3 with ゛, $C4-$CD with ゜.
- Bytes: timer `68 8b cb 8b 6d 5f 7c 8f`, ending `62 89 85 b0 7d 6d 5f 72`, letters `77 8b 73 5b 63 83 66 86`, `88 66 8d 71 77 72 c0 8f`, `68 86 c0 5e 76 77 72 8f`, `60 6e 76 64 8b b1 5d 8f`. The timer counts seconds in `$2D` up to $B4 = 180. The letters are in bank 14 from $9042.
- White Rabbit: bank 13 $BDB0 compares `$0590` with $BE72 `7b 89 5f 71 84 c0 8d 71` and tests B of controller 2; text at $BE7A.

Seen in MesenCE (26 December 2026): the code on controller 2 opened the sound test, `$6183` = 0, 1, 2. With the names in `$7E17` and Start counted as held (PRG $20C62 = $09): the timer went to music 3 at `$2D` = $B4 (`$6183` = 3), the ending began with its story, and all four letters came. White Rabbit, called by a changed program: $BE66 ran, `$0590` = $8F, and the letter came.
