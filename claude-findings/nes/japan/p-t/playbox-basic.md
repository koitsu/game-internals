# Playbox BASIC (J)

Playbox BASIC (Japan).nes

- MD5: 67529c437db68e4a49902a7b87adcf6c
- SHA1: 7abba2f7eb75b6906e2249b4d47a0042333dda21
- SHA256: 77548f0dd7916879f4502699ea96e5fc3a03884fbb634f4f01d58844f63791d2

## Secrets

### Meet the computer's friends

1. After switching on press any key, type your name and press **RETURN**.
2. At ナニヲ シマショウ! エランデ クダサイ the keys F1 to F4 offer four programs. Choose none of them. Type a greeting instead: **HELLO**, **オハヨウ**, **コンニチハ** or **コンバンハ**, and press RETURN. None of these words is shown anywhere.
3. The computer greets you and asks how you are. Then it says ワタシノ オトモダチヲ ショウカイ シマス ("Let me introduce my friends") and lists the names of the last people who used it. If you are the only one, it introduces you to yourself.
4. At the end it complains: トツゼンニ アイサツヲ シマシタノデ ナニヲ シテイタノカ ワスレソウニ ナリマシタ ("You greeted me so suddenly that I nearly forgot what I was doing").

Confirmed: tried in the emulator with HELLO. With the word HALLO the computer only asked its question again.

### The computer remembers you

The cartridge keeps the last three names together with saved data. Type one of these names again, and the computer says アア! マエニ オアイシタコトガ アリマス ("Ah! We have met before").

Confirmed: tried in the emulator, with the mark for saved data set by hand. Without the mark the name was not known.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $00ED, RESET $C400, IRQ $FFF0.

Status: **the start program and the list of commands were read in the code; tests in MesenCE are noted below.** The BASIC itself (how each command works) was not read line by line.

Pad routine: the controllers are read at bank 0 $86DB, bank 0 $AF79. Buttons in `$0634`, `$09`, `$0A`, `$0B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bit 1 of $4016 is the cassette recorder. The program is nearly the same as [Family BASIC](../f-j/family-basic.md).

Read again on 31 December 2026: the list of commands is the same as in Family BASIC v1.0. Only the part after bank 1 $C369 is different: this version has a BIORHYTHM BOARD instead of the MESSAGE BOARD. Reset ($C400) does not look at the keyboard or the controllers.

### The start program

- It works as in [Family BASIC](../f-j/family-basic.md): typed text at `$063D`, compared by bank 1 $CC60 with words 20 to 3 of the lists $C7EC (low) and $C801 (high). The words are オワリ, ハイ, イイエ, BASIC, BIO.B, CAL.B, MUS.B, END, HELLO, オハヨウ, コンニチハ, コンバンハ, BASIC MODE, バイオリズム ボード, カリキュレータ ボード and ミュージック ボード. That is the whole list.
- $C9A7 has the answer for each word; the four greetings lead to the dialogue $12.
- $CC29 makes the list of friends from the three saved names at $7000, $7013 and $7026. $CCC6 compares the new name with them.
- There is no fortune teller here; the BIORHYTHM BOARD took its place.

Seen in MesenCE (31 December 2026): HELLO: `$62` = $12 and the texts above, with KEN alone as the friend. HALLO (control): `$62` = $11 and the old question. Name KEN, mark $703A = $5A and $703B = $CC by hand, Reset, TOM and HELLO: the friends TOM and KEN. Name KEN again after the same Reset: "met before"; without the mark: not. The emulator has no keyboard in our test scripts. So the characters were put in at the place where the program takes the key that it has read from the keyboard; everything after that is the program itself.
