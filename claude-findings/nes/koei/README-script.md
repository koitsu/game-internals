# Koei's script language

This is not a list of secrets. It explains the small machine of Koei's own on which most of the code in their NES and Famicom games runs, so that
the write-ups of these games do not have to repeat it. [README.md](README.md) is the summary of everything in this folder. `koei.py` takes the scripts apart. All scripts for this are in the same folder as this page.

**How sure is this?**

- **The instructions are confirmed in the emulator** (MesenCE, 31 December 2026). `koeibench.py` ran 19,821 small scripts on the interpreter of Suikoden - Tenmei no Chikai, with all 218 opcodes and all 47 operations of 32 bits, and compared the registers, the stack, the variables and the jumps with a model of this page (`koeisim.py`). The same scripts ran on all 27 ROM images of the games below, with the same results everywhere, also for the mistakes named below and for what happens to B. Only the way to multiply differs (the newer games use the MMC5), not the answer.
- **The system functions** were read in Suikoden, and all 31 were also tried there in MesenCE, one by one (`koeisys.py`). Those of the other games were read and tried as well (`koeisys.py games`): [README-system.md](README-system.md). [README-library.md](README-library.md) names the shared script routines (print, menus, questions), and [README-data.md](README-data.md) explains texts, kanji, pictures, records and saved games. [README-6502.md](README-6502.md) has the details, with Reset, NMI, screen, banks, sound and the music format.
- **The decoding is complete** (`koeigaps.py`): in all 27 ROM images no opcode is unknown, no jump leaves its routine, and all that is left between the instructions is code that can never be reached (0 to 7 places in a game, mostly a `jmp` right after a `return` or another `jmp`).

## The machine

- A routine begins with `jsr` to the interpreter and a word, the size of its variables (negative). Then come the opcodes, one byte each. The handlers' addresses are in two tables, low bytes and high bytes.
- Two registers, A (`$08`) and B (`$0C`). They have 16 bits, or 32 bits for the $B7 operations.
- A stack (`$02`), a frame for variables and arguments (`$04`), and the place in the program (`$06`).
- Arguments are pushed from last to first. The caller takes them off the stack, and the answer comes back in A. B is not kept by a call.
- The frame (`$04`): variables lie below it (v-2, v-4, ...), at +0 the address to go back to in the 6502 code, at +2, +4 and +6 the caller's stack, frame and place in the program, and from +11 on the arguments.
- A routine can run over the end of its 8K bank into the next one. (`koei.py` stopped there until 31 December 2026 and missed about 7,000 instructions in 22 of the 27 ROM images. The only one of them that reads buttons is an ordinary menu in Genghis Khan (U), PRG offset $0203D: A, B, Up, Down.)

## The instructions

218 of the 256 opcodes exist. $80, $91-$9F, $CE and $EB-$FF are not used.

| Opcodes | What they do |
|---|---|
| $00-$3F | load A, load B, store A, push: 12 variables and 4 arguments |
| $40-$7F | A = 0-15, B = 0-15, push 0-15, A + 0-15 |
| $81-$90 | the same with an operand: variable, number, add a number |
| $A0-$AB | bytes in variables; words and bytes at a fixed address |
| $AC, $DD, $E9, $EA | calls: fixed address, address in A, and both with a clean-up of the stack |
| $AD-$AF | copy a block, drop bytes from the stack |
| $B0, $B1, $D3, $D4 | read and write where A or the popped B points, word or byte |
| $B2 | nothing: its handler is only an `RTS` |
| $B3, $B4, $CD | push A, pop B, swap A and B |
| $B5-$BF, $DA-$DC | times, divide, rest, plus, minus, shifts, and, or, exclusive or |
| $C0-$CC, $D0-$D2 | comparisons (signed and unsigned), not, minus, invert, +1, -1, times 2 |
| $B7 N | the same on numbers of 32 bits, 47 operations (table $EE86 in Suikoden) |
| $CF | return |
| $D5, $D9 | switch over a range (A is the number of the line afterwards, from 0), switch over a list |
| $D6-$D8, $E3-$E8 | jumps: always, if A, if not A; far, short back, short forward |
| $DE, $DF | address of a variable |
| $E0-$E2 N S | N bits from bit S on: read signed, read unsigned, write |

With $B7 the operations $0C-$13 are followed by a word and $18 and $19 by four bytes.

### The 32 bit operations ($B7 N)

$01 `A*=B`, $02 `A/=B`, $03 `A+=B`, $04 `A-=B`, $05 `A=-A`, $06 `A=A==B`, $07 `A=A!=B`, $08 `A=A<B`, $09 `A=A<=B`, $0A `A=A>B`, $0B `A=A>=B`, $0C `A=variable` (word), $0D `B=variable` (word), $0E `variable=A` (word), $0F `push variable` (word), $10 `A=[address]` (word), $11 `B=[address]` (word), $12 `[address]=A` (word), $13 `push [address]` (word), $14 `push A`, $15 `pop B`, $16 `A=[A]`, $17 `pop B(16 bits); [B]=A`, $18 `A=number` (4 bytes), $19 `B=number` (4 bytes), $1A `swap A,B`, $1B `A++`, $1C `A--`, $1D `A=A!=0`, $1E `A%=B`, $1F `A<<=B`, $20 `A>>=B`, $21 `A=~A`, $22 `A&=B`, $23 `A|=B`, $24 `A^=B`, $25 `A=signed 16 bits of A`, $26 `A=unsigned 16 bits of A`, $27 `to 16 bits (nothing)`, $28 `A=A!=0` (a mistake, see below), $29 `A=A<B u`, $2A `A=A<=B u`, $2B `A=A>B u`, $2C `A=A>=B u`, $2D `A>>=B u`, $2E `A/=B u`, $2F `A%=B u`.

`u` means without sign. `[x]` is the number stored at address x.

### What the tests showed besides

Mistakes in the interpreter (the same in the emulator as in the code):

- **32 bit division by a negative number is wrong.** $B7 $02 and $B7 $1E divide by one less: 100 / -5 gives -25, and x / -1 is always 1 or -1. The change of sign (Suikoden $EF36) forgets to set the carry. Famicom Top Management has one such place, PRG offset $16212: it divides by -10000, so really by 9999. The 16 bit division is right.
- **$B7 $28 should be "not A", but gives 1 when A is not 0**, just like $1D. It works out the right answer ($F058) and does not store it. No game uses it.

Good to know when reading a script:

- Dividing by 0 does not hang: without sign the answer has all bits set, and the rest is A.
- Results of comparisons are 0 or 1 in 16 bits; the 32 bit comparisons leave the upper half of A as it was.
- These change B as well: both signed divisions, all shifts, the switch over a list, calls. Copying 256 bytes or more moves A and B on. Writing bits leaves the moved bits in A.
- Dropping bytes ($AE, and the last byte of $E9 and $EA) goes from 0 to 255, never backwards.
- The 16 bit shifts count at most the low byte of B when B is $8100 or more. The 32 bit ones do nothing when B is negative.

**31 instructions are in none of the games:** $70, $71, $A1, $A7, $AB, $AD-$AF, $B2, $CA, $DF, $E0-$E8, and $B7 with $13, $1B, $1C, $1F, $21, $23, $24, $28, $2A, $2D, $2F. So no game has short jumps or fields of bits: the compiler could do more than it was used for.

## The system functions

A script calls the system with the number pushed last. **The numbers are not the same in every game.** This table is Suikoden's. Bandit Kings, Ishin no
Arashi, Sengoku Gunyuuden, Nobunaga's Ambition II, Sangokushi II and Romance of the Three Kingdoms II have nearly the same one. The other games have other numbers:
[README-system.md](README-system.md) has the tables of all games and the differences.

| No. | What it does | Arguments |
|---|---|---|
| 0 | starts the game again (Reset) | not used |
| 1 | name tables and mode of the MMC5's extra memory | values for `$5105` and `$5104` |
| 2 | calls the start of another bank and puts the old bank back (window 0 = $6000, 1 = $8000, 2 = $A000, 3 = $C000) | window, bank |
| 3, 4 | sets a bank; tells which bank is there | window, bank; window |
| 5 | the 8 banks of sprite pictures | address of 8 numbers |
| 6 | fills a whole screen | screen, tile, attribute |
| 7 | fills a window | x, y, width, height, tile, attribute |
| 8 | draws a window | x, y, width, height, tiles, attributes, bank |
| 9 | one sprite ($FF: leave as it is) | number, x, y, attribute, tile |
| 10 | one colour | place, colour |
| 11 | tile and colour of the MMC5's fill mode | tile, colour; not used |
| 12 | a random number, 0-32767 (48 bit multiplication) | none |
| 13 | swaps the two sets of colours | which set (0 or 1); not used |
| 14 | waits for the next picture | none |
| **15** | **the buttons of both controllers together** | none |
| 16, 17 | leave an order of 8 bytes at `$0700`; wait until it is taken | not used |
| 18 | scrolls | x screen, x, y screen (does not work: it sets the x screen), y |
| 19, 20, 21 | nothing | not used |
| 22 | scrolls the split part of the screen | rows, direction (1 or -1); not used |
| 23 | sets up the split screen | on, side (0 left, 1 right), column of the border, picture bank |
| 24 | reads a window back from the screen | as 8 |
| 25 | blinking cursor of 4 sprites | on and sprite number, x and y, tiles, attribute |
| 26, 27, 28 | music: start, repeat on or off, stop | song; on |
| 29 | is the music still playing | none |
| 30 | plays three rows of sounds and waits until they end | three addresses |

- "Not used" is about Suikoden.
- 16 and 17 are left over in Suikoden from older games, where they scrolled the screen step by step: nothing takes the order, so a second call would hang the game.
- 15 gives both controllers together in Suikoden, Bandit Kings and Ishin no Arashi. In the other games the argument says which controller.
- In Suikoden the random numbers begin with a counter that runs from Reset (`$98`-`$9B`, +2 per picture in two places, $F8B7). It stops for good at the first button that function 15 sees (`$9E`).

## The games

| Game | Interpreter | Tables (low, high) | System call | System table | Buttons | Routines |
|---|---|---|---|---|---|---|
| [Aoki Ookami to Shiroki Mejika - Genchou Hishi (J)](../japan/a-e/aoki-ookami-to-shiroki-mejika-genchou-hishi.md) | $DE22 | $E637, $E737 | $E837 | $F946 | 17 | 1325 |
| [Aoki Ookami to Shiroki Mejika - Genghis Khan (J)](../japan/a-e/aoki-ookami-to-shiroki-mejika-genghis-khan.md) | $EE92 | $F695, $F795 | $F895 | $C17A (jumps) | 6 | 1000 |
| [Bandit Kings of Ancient China (U)](../usa/a-e/bandit-kings.md) | $E42A | $EC3F, $ED3F | $EE3F | $F917 | 15 | 988 |
| [Daikoukai Jidai (J)](../japan/a-e/daikoukai-jidai.md) | $E4BF | $ECD4, $EDD4 | $EED4 | $F98C | 16 | 835 |
| [Famicom Top Management (J)](../japan/f-j/famicom-top-management.md) | $E94F | $F152, $F252 | $F352 | $C28C | 6 | 639 |
| [Gemfire (U)](../usa/f-j/gemfire.md) | $DFAA | $E7BF, $E8BF | $E9BF | $F946 | 17 | 573 |
| [Genghis Khan (U)](../usa/f-j/genghis-khan.md) | $EF85 | $F788, $F888 | $F988 | $C185 (jumps) | 6 | 986 |
| [Ishin no Arashi (J)](../japan/f-j/ishin-no-arashi.md) | $E553 | $ED68, $EE68 | $EF68 | $F900 | 15 | 690 |
| [L'Empereur (J)](../japan/k-o/lempereur.md) | $E4F2 | $ED07, $EE07 | $EF07 | $F98B | 16 | 914 |
| [L'Empereur (U)](../usa/k-o/lempereur.md) | $E509 | $ED1E, $EE1E | $EF1E | $F98B | 16 | 917 |
| [Nobunaga no Yabou - Bushou Fuuun Roku (J)](../japan/k-o/nobunaga-no-yabou-bushou-fuuun-roku.md) | $E31E | $EB33, $EC33 | $ED33 | $F946 | 17 | 1206 |
| [Nobunaga no Yabou - Sengoku Gunyuuden (J)](../japan/k-o/nobunaga-no-yabou-sengoku-gunyuuden.md) | $E414 * | $EC29, $ED29 | $EE29 | $F8FD | 15 | 863 |
| [Nobunaga no Yabou - Zenkoku Ban (J)](../japan/k-o/nobunaga-no-yabou-zenkoku-ban.md) | $E7EF * | $EFF2, $F0F2 | $F1F2 | $C173 (jumps) | 6 | 500 |
| [Nobunaga's Ambition (U)](../usa/k-o/nobunagas-ambition.md) | $E823 | $F026, $F126 | $F226 | $C173 (jumps) | 6 | 499 |
| [Nobunaga's Ambition II (U)](../usa/k-o/nobunagas-ambition-2.md) | $E414 | $EC29, $ED29 | $EE29 | $F911 | 15 | 866 |
| [Romance of the Three Kingdoms (U)](../usa/p-t/romance-of-the-three-kingdoms.md) | $EEB4 | $F6B7, $F7B7 | $F8B7 | $C16E | 6 | 468 |
| [Romance of the Three Kingdoms II (U)](../usa/p-t/romance-of-the-three-kingdoms-ii.md) | $E4D1 | $ECE6, $EDE6 | $EEE6 | $F944 | 15 | 1171 |
| [Royal Blood (J)](../japan/p-t/royal-blood.md) | $DED9 | $E6EE, $E7EE | $E8EE | $F946 | 17 | 570 |
| [Sangokushi (J)](../japan/p-t/sangokushi.md) | $F063 | $F866, $F966 | $FA66 | $C17A (jumps) | 6 | 470 |
| [Sangokushi II (J)](../japan/p-t/sangokushi-ii.md) | $E47E * | $EC93, $ED93 | $EE93 | $F900 | 15 | 1166 |
| [Suikoden - Tenmei no Chikai (J)](../japan/p-t/suikoden-tenmei-no-chikai.md) | $E424 | $EC39, $ED39 | $EE39 | $F900 | 15 | 978 |
| [Uncharted Waters (U)](../usa/u-z/uncharted-waters.md) | $E4BF | $ECD4, $EDD4 | $EED4 | $F98C | 16 | 846 |

- "Buttons" is the number of the system function that gives the buttons. It was read in the code of every game.
- "(jumps)": the system table is a row of `jmp` instructions, 3 bytes for each function, and not a list of addresses.
- \*: the address in the first version. In Rev 1 it is $E422 (Sengoku Gunyuuden), $E818 (Zenkoku Ban) and $E489 (Sangokushi II).

## Reading a routine with if, while and switch

`python koei.py "ROM name" code OFFSET` prints a whole routine with blocks in place of jumps; `code all` prints all routines of a game. An example from Suikoden ($18718):

```
18755 8755   while (v-2=A ; A=v-2 ; A=[A] ; v-4=A) {
18725 8725     if (push v-2 ; call A9E3 (1 args)) and not (push v-2 ; call A9D0 (1 args)) {
18735 8735       if (call B212 ; B=v-4 ; A=A==B) {
1873D 873D         push v-4 ; call 86CD (1 args)
18742 8742         return
                 }
```

- The instructions are the same as in `func`, and none is left out; only the jumps are gone. The order is the same too, except that a test or a `switch` that stands behind its block in the ROM is printed in front of it. On the left are the PRG offset and the CPU address of the first instruction of the line.
- The brackets after `if`, `while` and `switch` hold instructions. They are carried out, and then A is tested: not 0 = true. `not (...)` turns that around. `(A)` alone tests what is already in A.
- Conditions in a row are read from left to right. After `or`, a true condition goes into the block at once; after `and`, a false one goes past it at once.
- `while` tests before each turn, `do ... } while` after each turn, and `loop` has no test of its own. `break` leaves the innermost loop (never a `switch`), and `continue` goes to its test, in `loop` to its start.
- In the ROM the test of a `while` often stands behind the block. Then its address is higher than that of the lines below it.
- A case of a `switch` ends where the next one begins, and goes on after the whole `switch`. If it runs on into the next case, a `goto` says so. `apart:` is code that is reached only by a `goto`.
- `goto` is left where the compiler shared the end of two pieces of code, or where the program leaves two loops at once. The line it leads to has the mark `>`.

**How sure is this?** `koeiblocks.py` reads the printed text back, works out where every instruction goes next, and compares that with the jumps in the ROM. All 22,675 routines of the 27 ROM images are right (1 January 2027). 19,178 of them (85%) need no `goto`. We also damaged the text on purpose (words changed, lines and brackets moved or taken out): the check noticed it, except where the damaged text means the same. Nothing was run in MesenCE for this; what the instructions do was tested there before.

The blocks say what the program does, not how Koei wrote it: a `for` is shown as a `while`, for example.

## Finding button checks in a Koei game

Short way: `python koeipad.py "ROM name"` does steps 1 and 2. `koei.py "ROM name" flat OFFSET` prints a routine on few lines, and `code OFFSET` with if, while and switch.

1. `python koei.py "ROM name" find "push 15"` (with the number of the game's button function) shows who asks for the buttons.
2. These are mostly a few helpers in the last bank. Look for their callers in the same way: `find "call C19E"`.
3. Read the callers with `func OFFSET`. Look for a comparison with an unusual number: Select is 4, Start is 8, and A + B is 3.
4. Look at the 6502 code as well. Some games also read the buttons there.
