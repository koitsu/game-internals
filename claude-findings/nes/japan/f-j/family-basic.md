# Family BASIC (J)

Family BASIC (Japan) (v1.0).nes

- MD5: 0c3fc3d2971ba12a86633ddea7bfbc76
- SHA1: 7e923cc0c8316e14011f5d2e031816f48814159b
- SHA256: 117021596110014c794490ec9204b0553eee65c40b8ec1f87838f9942d629684

Family BASIC (Japan) (v2.0).nes

- MD5: 7d66309f4de33d4c9db34a61eac5f67e
- SHA1: b78716c63ddbaa785ee2d45c16e58d23d3da5300
- SHA256: 14d84486edfe673f34e81ae8523e825eeb340cefa17fa714f742c7279e6de0da

Family BASIC (Japan) (v2.1).nes

- MD5: 4aa19a05f941f42a728bd96a3b3ce15d
- SHA1: 0e3c374e7185067a1ebb4422cc12cf08c8d8c2d6
- SHA256: ee7e765495e34a10aabe24f2364dd6ff5549bd89cb46968daec9a8a342358363

## Secrets

### The fortune teller, and its dark answer

1. After switching on press any key. Type your name when the computer asks for it, and press **RETURN**.
2. When it asks "GAME BASIC"ニ シマスカ? do not answer. Greet it: type **HELLO**, **オハヨウ**, **コンニチハ** or **コンバンハ** and press RETURN. (コンニチハ is also on the key F3, so this one is no secret. The other three are never shown.)
3. It greets you, asks how you are, and then offers to tell your fortune. Answer **ハイ**.
4. Type your birthday with dots, for example **1980.1.1**, and then the day that you want to know about, for example **1986.12.31**.

It counts the days since your birth and tells you about your body, your mood and your mind on that day.

Now give it a day when you would be very old, for example birthday **1880.1.1** and day **1999.12.31**. It thinks for a moment and says スデニ オナクナリニ ナラレテ イルデショウ! ("You have probably passed away already!"). For a day before your birthday the answer is, by the code, マダ ウマレテ イマセン ("You are not born yet").

Confirmed: tried in the emulator with HELLO and these dates, except the answer for a day before the birthday, which we did not see. With the word HALLO the computer only asked its question again.

### The computer remembers you

The cartridge keeps the last three names together with saved data. Type one of these names again, and the computer says アア! マエニ オアイシタコトガ アリマス ("Ah! We have met before").

Confirmed: tried in the emulator, with the mark for saved data set by hand. With another name it did not say this.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $00ED, RESET $C400, IRQ $FFF0.

Status: **the start program and the list of commands were read in the code; tests in MesenCE are noted below.** The BASIC itself (how each command works) was not read line by line.

Pad routine: the controllers are read at bank 0 $86DB, bank 0 $AF79. Buttons in `$0634`, `$09`, `$0A`, `$0B`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

Bit 1 of $4016, which looks like a hidden input, is the cassette recorder.

Read again on 31 December 2026: the words of the language are at bank 1 $C12E to $C2C5 (v1.0) and $C129 to $C2C6 (v2.0 and v2.1, with SCR$ as the only new word). There is no hidden word among them. Version 2.1 differs from 2.0 in only six places of the ROM. Reset ($C400) does not look at the keyboard or the controllers.

### The start program

- Typed text is at `$063D`. Bank 1 $CFC4 compares it with words 20 to 3 of the lists $CA8D (low) and $CAA2 (high). The words are オワリ, ハイ, イイエ, GAME BASIC, カリキュレータ ボード, ミュージック ボード, メッセージ ボード, END, HELLO, オハヨウ, コンニチハ, コンバンハ, BASIC, CAL., MUS. and MES. That is the whole list. Spaces do not matter.
- $CD01 has the answer for each word. The four greetings lead to the dialogue $2C.
- Words 0 to 2 are the three saved names at $7000, $7013 and $7026. $D02A compares the new name with them and then moves the list. $D260 clears everything at the start unless $703A = $5A and $703B = $CC, the mark for saved data.
- Fortune: $FA2E wants three numbers with something between them. $F998: `$AE` = $FE or $FF leads to one of the two dark answers ($F9A5, $F9AA).
- All texts can be printed with `tools/famibasic_text.py`. Versions 2.0 and 2.1 have the same start program as 1.0: only three bytes from $C400 to the end differ, none of them in the words or the texts.

Seen in MesenCE (31 December 2026), v1.0: HELLO: dialogue `$62` = $2C, then $28 and the question ウラナイヲ シマスカ?. HALLO (control): `$62` = $1D and the old question. 1980.1.1 and 1986.12.31: day 2556 and a good mood. 1880.1.1 and 1999.12.31: the answer above. 19800101 without dots: モウイチド, asked again. Name KEN, mark $5A $CC by hand, Reset, KEN: "met before"; TOM (control): not. Without the mark KEN was not known either (v2.0). The emulator has no keyboard in our test scripts. So the characters were put in at the place where the program takes the key that it has read from the keyboard; everything after that is the program itself.
