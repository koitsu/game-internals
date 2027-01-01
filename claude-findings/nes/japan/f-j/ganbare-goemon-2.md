# Ganbare Goemon 2 (J)

Ganbare Goemon 2 (Japan).nes

- MD5: c7ef4ad3e7bf40a1cedc290348c938bf
- SHA1: bd8f39753b0982ae190a77842dfad59f83d1f02b
- SHA256: 5e241ba9e4472877aadb5a242a92034e0bf682584a506ba264710fcc80020ecc

## Secrets

### Wake up the sleeping men

In some houses a man sits and sleeps: ぐう ぐう すや すや. No button wakes him.

1. Make a noise in the **microphone** of controller 2. He wakes up.
2. Read on with **B**. There are three such men:
   - The first one is afraid of you: "I'll give you money, so don't wake me!" You get **255 ryou**. This works once. The next time he is angry too.
   - The second one is angry, and takes **half of your money**.
   - The third one only makes a joke and says sorry.

Confirmed: tried in the emulator. The noise was given as a signal on the controller port, and the houses were opened by hand, so it is not known in which towns they are. Without the noise the men slept on.

### A second fortune

The old man in the fortune shop (おみくじや) lets you draw only once. When you come back, he says おみくじは 2かいは ひけません ("you cannot draw twice").

1. Come back after the first draw, and read his answer.
2. Make a noise in the **microphone** of controller 2. He gives in: そんなにたのむなら しかたがないのぅ ("if you ask so much..."), and you can draw again for 40 ryou.
3. After the second draw it does not help any more: かんがえが あまいのぉ.

Confirmed: tried in the emulator. The shop was opened by hand, and the number of draws was set by hand.

### A warp that cannot be used

The program has a hidden way through certain doors with **A + B + Up**, but only in the first stage. The doors of this kind are the entrances of the mazes, and there are none in the first stage. So there is no place in the game where the buttons do anything.

Tried, but it did not work: there is no place for it in the finished game (found by reading the code, not by a test).

## Technical details

Mapper 23, 8x16K PRG, 16x8K CHR. NMI $C252, RESET $C201, IRQ $C2B5.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 7 $C3AD. `$F1` / `$F2` = new buttons of controller 1 / 2, `$F3` / `$F4` = held; `$07EA` = the microphone (bit 2 of $4016).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden warp

In one place of the game hold **A + B + Up** (held buttons `$F3,x` = $C8): bank 7 $CEA7 saves the position, writes the number `$0C` into `$07D9` and goes to another room. It works only while `$07B4` = 0 and only once (`$07C4` is set to 1). Without the buttons you get the normal way ($CED9). `$07D9` selects a row in several tables of bank 1, like a place or a shop. Where the spot is was not worked out.

### Other places with more than one button

- bank 7 $CEAC: `lda F3,x; cmp #C8; bne CED9; lda #01; sta 07C4; jsr CEC5; lda 0C; sta 07D9` (A + B + Up)

### Read again in the code (26 December 2026)

$CEA2 is the routine for doors of type 3 (bank 4 $8D8E): the entrance of a maze seen in first person. The number of the maze is `$07D9` (maps bank 1 $A53C, contents $B2E1). The buttons A + B + Up are asked for only while `$07B4` = 0, the first stage. Later **Up alone** is enough.

The door lists (bank 4 $8E16, $8F24) have type 3 only in town 5 (screen 1, x 128, y 208, maze 3) and town 7 (maze 4). Both belong to stage 4 (`$07B4` = 3). Nothing to test.

### Microphone

The pad routine (bank 7 $C3AD) copies bit 2 of $4016 to `$07EA`. It must be set twice in a row (`$91` = 2).

- Bank 5 $8EF9, houses `$0500` = $3C, $3D and $3E. First man: `$07D1` bit 7 is set and $FF is added to the money (`$07A8`, `$07A9`; $C960). Second man, or the first one when bit 7 is set: the money is divided by 2 ($8F68). Third man: nothing.
- Bank 5 $8AE8, fortune shop (`$0500` = $2C). Every draw adds 4 to `$07D1` ($8B6F). After one draw a noise leads to message $0F and back to the table, after more to message $10 and out.

Seen in MesenCE (31 December 2026): a door in the first building led to the house whose number was put into `$0500` at $CE8A; 100 ryou by hand. $3C: 355 ryou and `$07D1` = $80. $3C with `$07D1` = $80, and $3D: 50 ryou. $3E: still 100. Control run without noise: ぐう ぐう stayed after B, 100 ryou. $2C with `$07D1` = 4: the three signs with 40 came back; with 8: they did not.

Read again on 31 December 2026: the other places are walking, the shops and the menus. No other code was found. Reset looks at no buttons.
