# President no Sentaku (J)

President no Sentaku (Japan).nes

- MD5: 1946f4b1f546f20ec087cca3db4f0d5a
- SHA1: cd3bbd566b53ddbf080552e3e6509830702d8ea4
- SHA256: 86949444917cbdfdc131213012a4cdeb1cf96e44e91acce522e7ea10479710ff

## Secrets

### Button codes on the title menu

On the title menu the game counts how often you press **A** and **B**. The order does not matter. Do not wait too long, or the title goes away.

#### Sound test

1. On the title menu press **A** 2 times and **B** 2 times.
2. Press **Start**. SOUND TEST PROGRAM opens.
3. **Left** and **Right** go from music to sound effects, **Up** and **Down** change the number, **A** plays, **B** stops, **Start** leaves.

#### Staff scene

1. On the title menu press **A** 3 times and **B** 3 times.
2. Press **Start**. The names of the makers are shown.

#### Start in a later chapter

1. Put the marker on the first line (new game).
2. Press the buttons for the chapter:
   - Chapter 2: **A** 6 times and **B** 6 times
   - Chapter 3: **A** 10 times and **B** 9 times
   - Chapter 4 (the last): **A** 13 times and **B** 4 times
3. Press **Start**.

#### Extra events

Also with the marker on the first line: **A** 4 times and **B** 4 times, **A** 6 times and **B** 2 times, or **A** 8 times and **B** 2 times, then **Start**. Each one makes a different extra event happen now and then during the game. One of them gives you money. What the other two do exactly is not known.

Confirmed: the sound test, the staff scene and chapters 2, 3 and 4 were tried in the emulator. The three codes for the extra events are accepted, but we did not play long enough to see an event.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $F06D, RESET $FFB0, IRQ $F931.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find and Reset were read in the code; the rest of the game was not read line by line. The names and passwords, if the game has any, were not read for special words.

Pad routine: the controllers are read at bank 15 $F627. They are put into `$17` and `$18` (controllers 1 and 2); `$F58B` copies the ones of the player whose turn it is to `$00`. No other code than the ones below was found.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secrets: counted presses on the title menu

Title menu: bank 1 $85DB. `$04` counts A, `$03` counts B, `$5E` is the time limit. After Start:

- Bank 15 $C155: A 2, B 2: sound test $ECE6. A 3, B 3: staff scene ($C5B4, bank 1 $871C).
- Bank 15 $C761 (new game): A 6, B 6: `$6103` = 1. A 10, B 9: `$6103` = 2. A 13, B 4: `$6103` = 3.
- Same place: A 4, B 4: `$6108` = 1. A 6, B 2: `$6108` = 2. A 8, B 2: `$6108` = 4.

`$6108` is used in bank 13 with a chance of 10%: $A321 adds 100 to the money `$6140`; $A33E changes `$614A`; $A3A2 fills `$6286`-`$6288` from the table $A636. The meaning of the last two was not worked out.

To test: watch `$03`, `$04`, `$6103` and `$6108`.

Seen in MesenCE (26 December 2026): after the first Start (menu START / CONTINUE). A x2, B x2: SOUND TEST PROGRAM (`$03` = $64). A x3, B x3: a night picture with a glass of wine (`$03` = 3); the names were not waited for. A x6, B x6: a list of Japanese car makers, `$6103` = 1. A x13, B x4: a list with foreign car makers, `$6103` = 3.

Seen in MesenCE (26 December 2026): A x10, B x9: a list with フィアッド, ルノーウ, ワーケン and ベンズ, `$6103` = 2. A x4, B x4: `$6108` = 1. A x6, B x2: `$6108` = 2. A x8, B x2: `$6108` = 4. The start of the game looks the same as without a code.
