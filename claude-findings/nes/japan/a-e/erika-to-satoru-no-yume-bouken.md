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

No secret button codes were found.

## Technical details

Mapper 19, 8x16K PRG, 16x8K CHR. NMI $E02C, RESET $E000, IRQ $EFE0.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 7 $E23B. Buttons in `$11`, `$04BD`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Four secret passwords

Bank 7 $DFC9 compares the ten characters in `$0434` with four words at $DF92. A match sets `$0409` to $80 to $83.

`2A 23 32 12 2A 14 11 30 24 33`, `0B 2A 2E 11 1D 0C 16 30 12 15`, `29 29 10 0C 16 2E 14 36 0C 30`, `14 0C 17 33 0F 0F 29 1B 12 38`

The numbers are kana in the order of the password screen; they were not turned into letters here. What `$80`-`$83` give was not worked out. No button codes were found.

Seen in MesenCE (26 December 2026): the letters are the kana in their normal order, あ = $0B ... ん = $38 (お = $0F, し = $16, ち = $1B, つ = $1C, に = $20, は = $24, ひ = $25, ふ = $26, ほ = $28, よ = $30 were compared with the screen). The four words read みのりくみこきよはる, あみやきていしよくさ, ままかいしやこわいよ and こいするおおまちくん. For the test the words were written into `$0434`-`$043D` by hand and Start was pressed; each one opened its own message before the story. Typing a whole word with the controller was not completed, because the script lost some presses.
