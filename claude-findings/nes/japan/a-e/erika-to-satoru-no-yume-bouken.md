# Erika to Satoru no Yume Bouken (J)

Erika to Satoru no Yume Bouken (Japan).nes

- MD5: 664f7ea1e31e975a5ef747ff637d96bd
- SHA1: 8f328525b38888fd50901bdb68f21379448a78ec
- SHA256: 87e2a2dbfcfda520f433d8dc4fd7d56e0dd2f380bd2f7e9f0e4771b89682d370

## Secrets

### Four passwords with hidden messages from the makers

Each of these passwords shows a private message before the story begins. After that the game starts normally.

| Password | What the message says |
|---|---|
| **みのりくみこきよはる** | "To tell the truth, Erika is really Minori. Minori is the big sister." |
| **あみやきていしよくさ** ("grilled meat set meal") | "Please, no more nights without sleep. Iwata and Yamagishi" |
| **ままかいしやこわいよ** ("Mama, the office is scary") | "I am definitely not a mama's boy! I just like to be spoiled. Udopyu" |
| **こいするおおまちくん** ("Omachi in love") | "I cannot say what I feel. I want to tell you, even just a little. I love you... T.O" |

1. On the title screen choose **つづき** (continue, the second line) and press **Start**. A book opens.
2. Enter the password: **Right** goes through the letters, beginning with あ. **A** takes the letter.
3. Press **Start**. A wrong password gives あいことばが、ちがいます。
4. Read the message and press **A** to go on.

Confirmed: tried in the emulator. The passwords were put into the game's memory for the test, not typed letter by letter.

### A hidden talk from a maker, after the ending

This needs two controllers and about 55 minutes of patience.

1. Finish the game and leave the console on at the last picture. Wait about 55 minutes. By the code the sound changes then (we did not listen).
2. Hold **A + B + Select + Start + Left** on controller 1 and **A + B + Right** on controller 2, all at the same time.
3. Now hold **B + Select + Right** on controller 1 and **B + Down + Right** on controller 2.
4. One of the makers begins to talk: "An old tune is playing. Those were the days." Press **A** to turn the page; there are 21 pages.

He is glad that the work is over, insults several colleagues by name in very rude words, then thanks others. The last page dedicates the game to somebody's wife for her birthday.

5. On the last page, where the line about the A button is gone, hold **A + B + Up** on controller 1. One more private message comes: an apology for never being home, and "I love you".

After that the game starts again by itself in about 18 minutes.

Confirmed: tried in the emulator, but not with a finished game. The state after the ending and the end of the long wait were set by hand; the buttons were pressed normally. With one wrong button, or without the wait, nothing happened.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $E02C, RESET $E000, IRQ $EFE0.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $E23B. `$11` / `$12` = held buttons of controller 1 / 2, `$04BD` = new.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Four secret passwords

Bank 7 $DFC9 compares the ten characters in `$0434` with four words at $DF92. A match sets `$0409` to $80 to $83.

`2A 23 32 12 2A 14 11 30 24 33`, `0B 2A 2E 11 1D 0C 16 30 12 15`, `29 29 10 0C 16 2E 14 36 0C 30`, `14 0C 17 33 0F 0F 29 1B 12 38`

The numbers are kana in the order of the password screen; they were not turned into letters here. What `$80`-`$83` give is described below.

Seen in MesenCE (26 December 2026): the letters are the kana in their normal order, あ = $0B ... ん = $38 (お = $0F, し = $16, ち = $1B, つ = $1C, に = $20, は = $24, ひ = $25, ふ = $26, ほ = $28, よ = $30 were compared with the screen). The four words read みのりくみこきよはる, あみやきていしよくさ, ままかいしやこわいよ and こいするおおまちくん. For the test the words were written into `$0434`-`$043D` by hand and Start was pressed; each one opened its own message before the story. Typing a whole word with the controller was not completed, because the script lost some presses.

### The hidden talk

The code is in bank 6 at $94D2; it runs at $D4D2. The main loop (bank 7 $F128) calls it in every frame while `$0408` = $10. The ending sets that at bank 6 $A652.

- `$05BB`, `$05BC` and `$05BD` count the frames. At 3 x 65536 frames (about 55 minutes) `$05BE` becomes 1, `$88` becomes $40 and sound 0 is asked for ($E33B).
- From then on $94FC looks at the held buttons. `$05BA` = 0: `$11` = $F2 and `$12` = $C1, which also starts sound $24. `$05BA` = 1: `$11` = $61 and `$12` = $45. All of them must be exact.
- Then the 21 pages come (`$05BB` = 0 to $14; the sound changes at page $0D). `$05BA` = 7 waits for `$11` = $C8, which shows the last message. After 65536 more frames $965A jumps to the start of the game.

Seen in MesenCE (31 December 2026): `$0408` = $10 by hand during the opening, then `$05BB` to `$05BD` set to just before the end of the count. `$05BE` became 1; the two steps gave `$05BA` = 1 and then 2 and more, and the pages came. After 21 pages `$05BA` = 7; A + B + Up showed the last message. Control runs: Left instead of Right on controller 2 in the first step: `$05BA` stayed 0. No change of the counters: `$05BA` stayed 0. A + B without Up on the last page: `$05BA` stayed 7.

Read again on 31 December 2026: the other places are the walk, the menus, the password and the small games. Reset ($E000) looks at no buttons.
