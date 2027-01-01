# Koei's engine: text, graphics, records and saved games

This is not a list of secrets. [README-script.md](README-script.md) explains the script language, [README-6502.md](README-6502.md) the 6502 code and the music, [README-library.md](README-library.md) the shared script routines.

**All parts but the last are about Suikoden - Tenmei no Chikai (J).** The last one, [The other games](#the-other-games), says what is different in the other 21.

**How sure is this?** `koeidata.py` reads all these formats from the ROM. Lines marked (E) were also tried in MesenCE on 31 December 2026 with `koeilibtest.py`, which calls the game's own routines and compares: 88 of 88 checks came out as expected.

## Banks of data

Banks that hold only data begin with `4C 00 00 00`; the data starts at address 4. Banks that hold a part of the game begin with a jump and then the first script routine.

| Bank | Holds |
|---|---|
| $F1 | kanji list; pictures |
| $F2 | the 100 ready-made portraits |
| $F3 | tile lists of most pictures (101 of the 162 places in the scripts that draw a window) |
| $F4 | parts of the composed portraits; other lists |
| $F7-$FA | the four starts of the game |
| $FB | people, regions, map |
| $FC, $FD | music |

## Text

A text is a row of bytes that ends with 0. There are two printers: a small one (rows of 1 tile, no kanji) and a big one (rows of 2 tiles, with kanji). (E)

| Byte | Meaning |
|---|---|
| $20-$7E | ASCII: tile = byte - 32 |
| $A0-$DF | kana in Shift-JIS (half width). Normally shown as hiragana, after `ESC K` as katakana |
| $DE, $DF | the marks ゛ and ゜. Small text: changes the letter before. Big text: in the row above |
| $80-$9F, $E0-$FC | first byte of a kanji in Shift-JIS; only in big text |
| $0A | new line: to the left edge, 1 row down. Big texts therefore have two of them |
| $1B | ESC, a code follows |
| other bytes below $20 | nothing. In many texts a `01` stands behind a colour number: it keeps a digit that follows apart |

| Code | Meaning |
|---|---|
| ESC `=` y x | place; both numbers + 32 |
| ESC `R` x | left edge, + 32 |
| ESC `E` x | right edge, + 32. Not used in the texts that were found |
| ESC `C` n | colour 0-3, as a digit |
| ESC `K`, ESC `H` | katakana, hiragana. Every text starts with hiragana |
| ESC `T` | clears to the end of the row (column 29) |
| ESC `W` | waits, longer with a slower text speed; a held button ends it |
| ESC `*` | clears the screen. Not used in the texts that were found |
| ESC `M` n | a digit to `$7998`, which nothing reads |

A text that reaches the right edge goes on at the left edge, 1 row down (small) or 2 rows down (big).

**Numbers and texts in a text** work as in the language C: `%d`, `%s`, `%c`, with width, `-` and `.` (E). Two mistakes, neither of which shows in the texts that were found:

- Negative numbers come out wrong: -7 is written as `)` (E).
- `%ld` (32 bits) takes two words, but the next number starts one word too early (E). None of the texts that were found uses it.

**Check:** the 533 texts that scripts hand to a printer directly or through a list were all read. 520 have only the bytes above and kanji that the game has. The other 13 need kanji that are not in the game. All of them belong to the DEBUG menu, which no player can open. 45 more print calls get a text that is calculated; those were not followed.

## Kanji

- Bank $F1, address $A004: 457 kanji, sorted by their Shift-JIS code, 10 bytes each: 2 bytes code (low byte first), then 4 times tile number and picture bank, in the order top left, top right, bottom left, bottom right. (E)
- The codes EB9F-EBAF are not in ordinary Shift-JIS: 17 kanji that Koei added, such as the second one in the name of Gao Qiu (高俅, number 0 of the people).
- The first "kanji" is a wide figure 2. Behind the last one is an entry FDFC that can never be found.
- `python koeidata.py kanji` draws all of them.

## Pictures

There is no compression. A picture of w x h tiles is two lists of w x h bytes, row by row: the tile numbers, and the attributes. An attribute has the picture bank in the low 6 bits (4K each, 32 in this game) and the colours in the top 2 bits. Lists are drawn with system function 8. (E)

**Portraits** are 5 x 6 tiles with 8 colours of their own (E). The number of a portrait is in the record of the person.

- 0-99: ready-made. Bank $F2 has three lists of addresses: tiles at $B774, attributes at $B83C, colours at $BC24.
- From 100 on: put together from 5 parts. The lists of addresses are in bank $F0 from $BE10 on, 80 bytes for each kind, and the parts in bank $F4:

| Bits | Part |
|---|---|
| 10-12 | kind, 0-4; it also chooses the colours ($F4:A5C4, 8 bytes each) |
| 8-9 | the upper four rows |
| 6-7, 4-5, 2-3 | three small pieces of 1 to 3 tiles, in the rows 2, 3 and 4 (counted from 0), for example the eyes |
| 0-1 | the lower two rows |
| 15 | set for some people; the drawing routine ignores it |

The 255 people use 95 ready-made and 160 composed portraits. `python koeidata.py faces` draws all of them.

**Windows** that open over the screen keep what was there: the library reads it back and stores it in cartridge RAM bank 1 from $17DA on, directly behind the saved game (E).

## Records

**People in the ROM**, bank $FB from $8004, 25 bytes each, 255 people:

| Byte | Meaning |
|---|---|
| 0-6 | name in kanji (E) |
| 7-16 | name in kana (E) |
| 17-18 | portrait (E) |
| 19 | 0-4: which kind of sentences they say |
| 20 | bit 7: another set of sentences; the rest not worked out |
| 21-23 | three abilities (E) |
| 24 | not worked out |

**People in memory**, from `$6005`, 18 bytes each:

| Byte | Meaning |
|---|---|
| 0-1 | address of the next person in the same list |
| 2 | age: the game adds 1 for everybody |
| 3 | number of their leader |
| 4 | number of the region |
| 5 | strength ("Body" in Bandit Kings): goes down, and comes back with rest and feasts |
| 6 | the highest strength: rest and feasts stop there |
| 7-9 | the abilities now |
| 10-12 | experience: 100 points make the ability one higher |
| 13 | loyalty (compared with 40; stands under "Loyalty" in Bandit Kings) |
| 14-15 | one number of 16 bits, popularity: on the hero's own screen it stands next to the strength, with a heart. The game compares it with 30, 100, 250 and 400 |
| 16 | soldiers ("Men"), up to 100 |
| 17 | bits 0-5 status, one number: 3 leader, 4 rules a region for him, 5 follower, 2 left his leader, 32 dead, 33 caught, 55 sent away (read from the messages next to it). Bits 4 and 5 are part of this number, not switches. Bit 6 = has a boat, bit 7 = is in a list |

**Regions in the ROM**, bank $FB from $98EB, 21 bytes each, 49 regions: 0-4 name, 5 number of castles, 6-7 place on the map, 8-11 not worked out, 12-19 neighbours (255 = none) (E), 20 two flags. The map for the cursor is at $9D1A: 28 x 17 bytes, each the number of the region + 1.

**Regions in memory**, from `$733A`, 24 bytes each: 0, 2, 4 = starts of its three lists of people (E); 6 gold; 8 food (both up to 9999); 10 metal; 12 furs (both up to 999); 14 price level (a price is the base price x (this + 50) / 100); 15, 16, 17 flood control, fertility and prosperity (ﾁｽｲ, ﾋﾖｸ, ﾊﾝｴｲ), up to 100; 18 support of the people; 19 weapons; 20 training; 21 wild beasts and snow (bits 0-2 how many beasts, bits 3-4 which kind, bit 6 heavy snow blocks the roads; no use found for bits 5 and 7); 22 address of the ruler. The others were not worked out. The names come from the status screen of the game (ｷﾝ, ｼｮｸﾘｮｳ, ｷｮｳﾒｲ, ﾌﾞｿｳ, ｸﾝﾚﾝ).

**Units in a battle** (Suikoden and Bandit Kings), 7 bytes each, from `$77F4` (Suikoden); a person number 0 ends the list of a side: 0-1 address of the person; 2 switches (bit 3 sails well, bit 4 is on the field, bit 6 caught, bit 7 lost with its boat); 3 arrows; 4 bits 0-3 how many turns it stays bewildered; 5, 6 place. The battlefield is 14 x 12 cells: the ground at `$7A8C`, switches at `$7BDC` (bits 4 and 5 the side of the unit there, bit 6 burns, bit 7 marked).

Other places: `$71F4` year, `$71F6` month, `$71F9` level, `$71FB` switches (bit 2 = music), `$71FC` text speed, `$7231` the 7 players.

## Title pictures and maps (E)

A full picture is two lists, one with tiles and one with attributes, a byte for each place; `koeiscreen.py pictures ROM -v` lists and draws them. In the MMC1 games the tile pictures are copied
to picture memory first, and there is one list of tiles. Written as bank:address, width x height:

| Games | Title | Map |
|---|---|---|
| Suikoden / Bandit Kings | $F1:B9BE / $F1:B6F8, 28 x 24 (Bandit Kings: only the dragon, the letters are drawn separately) | $F3:A004, 28 x 17 |
| Royal Blood / Gemfire | $F9:A844, 21 x 9 / $F9:B802, 24 x 9 | $F4:A6E8, 14 x 19 |
| Bushou Fuuunroku | $EE:A640, 24 x 14 | $F5:A1A8, 30 x 26 (with the frame) |
| Genchou Hishi | $D0:9874, 25 x 11 | $ED:A004, 32 x 30 |
| Daikoukai / Uncharted | $E2:A40C, 24 x 6 / $E2:A264, 22 x 10; ship $E2:A19C, 14 x 20 / $E2:A12C, 10 x 12 | no single picture |
| L'Empereur (J / U) | $F0:99C8, 24 x 4 / 25 x 4; portrait 16 x 12, $F0:974C / $F4:A614 | put together in cartridge RAM, 26 x 25 |
| Sangokushi II / Romance II | $F2:9C7C, 20 x 6 / $F2:9D2E, 21 x 9 | $F5:B062 / $F5:B404, 28 x 18 |
| Sengoku / Nobunaga II | no single picture | two halves, $F3:AF04 and $F3:A004, each 32 x 30 |
| Ishin no Arashi | $F3:B404, 14 x 12 | $F4:A31E, 24 x 18 |
| Sangokushi / Romance | $09:8044, 32 x 30 | - |
| Zenkokuban / Nobunaga's Ambition | $06:8004, 32 x 19 (with the first question) | - |
| Genghis Khan (J) | - | $08:A3EC, 20 x 16 |
| Top Management | $06:8118, 32 x 30 | - |

"-": not found with this method; the picture may be put together from parts.

- An address of 0 for one of the lists means "leave these as they are": so a game can change only the colours of a picture, or only its tiles.
- `koeiscreen.py start` runs a game from Reset without an emulator and draws every screen that stands still, in the game's own colours, up to the first menus.
- The sheets of `pictures` have four stand-in greys instead of the game's colours. An outline can look like a soft edge there. The dots are exact; `-z 4` enlarges them without smoothing.
- Tested on 1 January 2027 with `koeiscreen.py test`: the same start in MesenCE, 22 games, 117 pictures. The attributes (MMC1: the tile pictures) were the same in all 117, all colours in 115, and every tile in 108. In the other 9, 91% to 99% of the tiles were the same; in Genghis Khan (J) these are pictures with abilities that the game throws at random, the others were not looked into.
  (E) in the heading is about these starts. The addresses were read from the scripts, and the title pictures and maps of the MMC5 games were drawn from them and looked at

## Saved games (E)

There is one saved game, in cartridge RAM bank 1. The running game uses bank 5.

| Offset in the bank | Meaning |
|---|---|
| $0004-$17D2 | a copy of `$6004`-`$77D2`: people, date, settings, regions |
| $17D3-$17D4 | sum of all these bytes, 16 bits, low byte first |
| $17D5-$17D8 | the letters `KOEI` |

- Loading looks for `KOEI` first. If it is not there, the game says セーブされていません (nothing is saved). Then it copies, adds up and compares. If the sum is wrong, it says データがこわれています (the data is damaged).
- We saved, changed the memory and loaded: everything was back. One changed byte gave "damaged", a broken mark gave "nothing saved".
- The sum is only an addition: two changes that cancel each other out are not noticed.
- The four starts of the game in the banks $F7-$FA are the same copy of `$6004`-`$77D2`, without sum and mark. Their dates are month 12 of 1100, 1102, 1103 and 1104.
- In a battery file of MesenCE (`.sav`) the saved game is at the same offsets from the start. `python koeidata.py save FILE` checks it.

## The other games

Everything above is Suikoden. This part is about the other 21 games. `koeiformats.py` reads all of it from the ROMs; `koeirun.py` runs a game's own routines in Python, so the same reader works for every game.

**How sure is this?** Lines marked (E) were tried in MesenCE on 1 January 2027 with `koeidatatest.py`:
213 samples (up to 8 texts without commands for each of the 22 games, and 1 to 4 portraits for 17 of them) looked on the screen exactly as `koeirun.py` said, and all 121 checks of saved games in 20 games were right. The rest is from the code only. All portraits were also drawn with `koeiformats.py faces` and looked at: no broken ones.

### Texts (E)

All texts end with 0. Byte 10 starts a new line. Letters are ASCII, kana are half-width Shift-JIS, kanji are two bytes of Shift-JIS. The differences are in the commands after byte 27 (ESC):

| Games | Commands | Kanji |
|---|---|---|
| Suikoden, Bandit Kings | `= R E C K H T W M *` | 10 bytes each, list at PRG 22004 |
| Nobunaga - Sengoku Gunyuuden, Nobunaga's Ambition II, Ishin no Arashi | `= R E C K H T W *` | Sengoku 2EDBE, Ishin 2A004; Nobunaga II none |
| Royal Blood, Gemfire | the same and `F`; Gemfire also `D` | 273C6, used as large letters |
| Nobunaga - Bushou Fuuunroku, Genghis Khan II (J) | the same and `F`, `I` | Bushou 60004, Genghis II 74004 |
| Daikoukai Jidai, Uncharted Waters, L'Empereur (J, U) | `= R E C K H T W *` | none in this form |
| Sangokushi II, Romance II | `= R E C K H W` | Sangokushi II 2A004; Romance II none |
| Genghis Khan (J) | `K H W` | none |
| Genghis Khan (U) | `W` | none |
| Sangokushi, Romance, Top Management, Nobunaga - Zenkokuban, Nobunaga's Ambition | none, only new line | Sangokushi: 32 bytes each from $8004 in bank 8, one colour |

- In most MMC5 games ESC and a byte of $E0 or higher prints the tile with that number ($F2 to $F4 are year, month and day).
- The MMC1 games have no Shift-JIS table: a small routine turns each letter into a tile number.
- **A mistake in Sangokushi II and Romance II (E):** some texts contain ESC `B` and a digit, a command that their printer does not know. It drops the `B` and prints the digit.
- Suikoden and Bandit Kings still contain texts for the programmers that the game cannot show properly, because their kanji are not in the font: for example an error about the owner of a person, at PRG 0FA08-0FB26.

Number of texts found through the print calls: Suikoden 704, Bandit Kings 633, Royal Blood 387, Gemfire 415, Bushou 828, Genghis II 334, Daikoukai 1031, Uncharted 1073, L'Empereur 319 (J) and 346 (U), Sangokushi II 671, Romance II 717, Sengoku 585, Nobunaga II 599, Ishin 836,
Genghis 424 (J) and 492 (U), Sangokushi 677, Romance 679, Top Management 856, Zenkokuban 429, Nobunaga 415. Texts whose address is calculated are not in these numbers.

### Portraits (E)

A portrait is 5 x 6 tiles; in Zenkokuban and Nobunaga's Ambition 6 x 6. The MMC5 games keep 30 tile numbers and 30 attributes, as Suikoden does. The MMC1 games have no picture ROM: they copy the tiles themselves into picture memory.

| Games | Routine | Portraits | Where |
|---|---|---|---|
| Royal Blood / Gemfire | 3DB3B / 3DBAC | 64 | bank $F5: tiles $A004, attributes $A784 |
| Sangokushi II, Romance II | 0024E | 228 | $F6: $A004, $AFF4 (1-136); $F7: $A004, $A784 (137-200) and $B8CC, $BC14 (201-228) |
| Sengoku, Nobunaga II | 3CF92 | 90 | $F4: $A004, $A7A2 (0-64); $F2: $A264, $A552 (65-89) |
| Ishin no Arashi | 00496 | 87 | $F0: $A004, 62 bytes each: first tile / 64, colours, 30 tiles, 30 attributes |
| Bushou Fuuunroku | 74174 | 72 in the first list, more after it | pointers at $AAA6 and $ABC6 |
| Genghis Khan II | 60660 | 80 | $EE: $A004, 60 bytes each |
| L'Empereur (J, U) | 001F6 | 93 | $EF: $A956, 60 bytes each |
| Daikoukai Jidai, Uncharted Waters | 46049 | 46 | packed; a routine of its own ($8003) unpacks them |
| Genghis Khan (J / U) | 28003 | 83 / 61 | list at $BCB4 / $8234: bank, address, colours |
| Zenkokuban / Nobunaga's Ambition | 3E73B / 3E76F | 17 | list at $BBD0 in bank 8 |

Unimportant people get a face put together from parts: the number has bit 15 set in Sangokushi II, Romance II, Bushou and L'Empereur. The routines are 0006D (L'Empereur), 2802B (Genghis Khan) and 6049B (Genghis Khan II).
Sangokushi and Romance have no portrait routine that we found. Top Management has pictures of companies instead (NEG, PUJITSU, TOCHIBA, CHARP, IBN).

### Records of people and regions

The start values lie in the ROM as tables with names; `koeiformats.py records ROM -v` prints them. The number of records in this table is from the ROM, not from the emulator.

| Games | Tables: number of records x bytes, PRG offset |
|---|---|
| Suikoden / Bandit Kings | people 255 x 25 / 24, 36004; regions 49 x 21, 378EB / 49 x 27, 377EC |
| Royal Blood, Gemfire | people 65 x 14, 26004; regions 29 x 21, 26392; troops 23 x 18, 265FA; families 41 x 11, 26798 |
| Bushou Fuuunroku | people 250 x 20, 42004, and 348 x 20, 44004 (two scenarios); regions 48 x 13, 416AC |
| Genghis Khan II | wives 14 x 17, 70004; countries 145 x 17, 3E8CE |
| Daikoukai / Uncharted | ports 70 x 19, 752D4 / 74FD8 |
| L'Empereur (J / U) | countries 15 x 9 / 10, 34004; towns 46 x 31 / 32, 3408B / 3409A; people 255 x 16 / 17, 3461D / 3465A |
| Sangokushi II | people 352 x 15, 34004. Romance II has a list of addresses there, because its names have different lengths |
| Sengoku / Nobunaga II | people 255 x 22 / 30, 30004 and 32004 (two scenarios); regions 38 x 30, 2E004 |
| Ishin no Arashi | family names 156 x 7, 2F166; first names x 10, 30328 |
| Genghis Khan (J, U) | countries 14 x 17, 1C004; J: rulers 14 x 32, 1C1DB |
| Sangokushi / Romance | people 256 x 15 / 13, 3A304; provinces 15 x 12 / 10, 3B530 / 3B330 |
| Zenkokuban, Nobunaga's Ambition | 50 fiefs: lords 53 x 9, 0D7AB, fiefs 50 x 10, 0D988; 17 fiefs: lords 17 x 9, 0F7AB, fiefs 17 x 10, 0F988 |

In memory the games use shorter records without names. `koeifields.py` follows their addresses through the scripts and lists what the code does with each byte.
Named here are only bytes that the game prints with a word or changes together with one. This is from the code only. For most status screens
we also filled the records with known numbers and let the game's own routine draw the screen in `koeiscreen.py`.
`koeidatatest.py records` did the same in MesenCE for 24 screens, and every tile was the same: Suikoden and Bandit Kings (region), Romance (province), Romance II (person), Gemfire (region, person), Nobunaga II (two fief screens), Ishin no Arashi (person), Bushou Fuuunroku (region), Genchou Hishi (person), Top Management (two) and Genghis Khan (eleven). The bytes that these screens do not show, above all the switches, are from the code only.
Many screens have small pictures instead of words. For Nobunaga II, Bushou Fuuunroku and L'Empereur we started a game in MesenCE and looked at them.

| Games | Record in memory | Bytes |
|---|---|---|
| Suikoden, Bandit Kings | person, region | see "Records" above; the same in both |
| Sangokushi, Romance | person, 17 bytes from $6001 | 0 age; 1 health; 2 intelligence; 3 power; 4 charm; 5 luck; 6 loyalty; 7 switches: 0 naval, 1 master, 2 serves nobody, 3 dead, 5-7 used during a battle; 8-9 men; 10 province; 11 number of the ruler; 12, 13, 14 loyalty, weapons and training of the troops; 15 a hidden value that helps to get away when a province falls (*); 16 battle: bits 0-3 number of the unit, 4 takes part, 5 came with the attacker, 6 the player gives its orders, 7 commander |
| | province, 22 bytes from $7391 (number 1: $73A7) | 0-1 gold; 2-3 rice; 4 value of the land; 5 chance of a flood; 6-7 people / 100; 8 loyalty; 9-10 horses; 11 what the place is like: bit 0 snow in winter, 1 no merchant in one season, 2 always a merchant, 3 on a river, 4 metal; 12 bit 0 locusts, bit 2 a governor is in charge, bit 7 a merchant is here now; 13 number of the ruler, 0 = empty; 14 number of the person in charge; 15 place of the rice store on the battle map ($FF none); 16 price of rice; 17 ruler of the army that attacks (0 none), 18-19 and 20-21 its gold and rice |
| Sangokushi II, Romance II | person, 21 bytes from $6031 (J $6032) | 0-1 next person; 2 switches: 0 has acted, 1 spy of the ruler in byte 10, 2 has promised that ruler to change sides, 3 was talked into a revolt; 3 bits 0-3 months until he is free again, bit 6 was deceived by a forged letter (*); 4 intelligence; 5 war; 6 charm; 7 number of the ruler ($FF none); 8 loyalty; 9 years of service; 10 secret ruler ($FF none), 11 years with him (*); 12-13 soldiers; 14-15 arms; 16 skill; 17 how far he moves in a battle (*); 18 place in the battle; 19-20 number of the name (-1 free place, -2 the player's own name) |
| | province, 25 bytes from $73F4 (J $73F5) | 0-1 next province of the same ruler; 2-3 first person; 4-5 first free person; 6-7 first person of a third list (open); 8-9 gold; 10-11 rice; 12-13 people; 14 number of the ruler, 15 ruler who attacks now ($FF none); 16 bits 0-1 policy of a province that rules itself, bit 2 rules itself, bit 4 the battle goes on, bits 5-6 notes of the computer, bit 7 turn done; 17 bits 0-1 disaster, bit 2 special tax taken, bit 3 little food, bits 4-5 months without riots; 18 and 19 provinces the computer aims at ($FF none); 20 value of the land; 21 loyalty of the people; 22 flood control; 23 horses; 24 price of rice |
| | ruler, 34 bytes from $71D4 (J $71D5) | 0-1 his person; 2-3 first province; 4-5 advisor; 6 trust, 50 at the start; 7 switches (open); 9 enemy the computer aims at; 10-11 a bit per ally; 12-13 strength for the ranking; 14-29 how he gets on with each of the 16 rulers, 50 at the start; 30 partner and 31 province of a joint attack; 33 ruler he is married to, printed after "Marriage". 8 and 32 are other rulers too (open) |
| Sengoku, Nobunaga II | person, 14 bytes from $6AD8 | 0-1 next person; 2 politics; 3 war; 4 charm (*); 6 body; 7 number of the fief; 8 number of the daimyo ($FF none); 9 loyalty; 10 soldiers; 11 skill; 12 arms; 13 bits 0-1 kind of soldiers (0 foot, 1 horse, 2 rifles), 2 daimyo, 3 stays with the family, 4 without a lord, 5 has acted, 6 not yet found, 7 open. No use found for 1 alone and 5 |
| | fief, 25 bytes from $604D (number 1: $6066) | 4 gold; 6 food; 8 value of the land; 10 flood control; 11 trade (the town); 13 culture (*, a fan): training is worth more with it; 15-16 people; 17 loyalty of the people; 18 strength of the castle; 20-21 address of the daimyo; 22-23 address of the governor; 24 bit 0 the governor rules alone, bit 3 a merchant is here. 0-1 first person, 2-3 first person without a lord |
| | daimyo, 46 bytes, J $6431, U $6403 | 0-1 his person; 2, 3, 4 targets of the computer ($FF none); from 5 on how he gets on with the others; 43-44 debt (the red bag on the fief screen); 45 bit 2 is a player |
| Zenkokuban, Nobunaga's Ambition | fief, 26 bytes from $7001, all words | 0 gold; 4 town; 6 rice; 8 output; 10 dams; 12 loyalty; 14 wealth; 16 men; 18 morale; 20 skill; 22 arms; 24 tax; 2 debt: it is paid back from the gold |
| | daimyo, 7 bytes from $752F | 0 age; 1 health; 2 drive; 3 luck; 4 charm; 5 IQ; 6 is 1 for an heir with a chance name and face |
| Genghis Khan (J, U) | all records | see the table below |
| Royal Blood, Gemfire | region, 36 bytes from $632D | 0-1 first person; 2 gold; 4 food; 6 troops (these three up to 999); 8 loyalty; 9 cultivation; 10 protection; 11-12 balance of kind orders (+1) and harsh ones (-1), never shown; 13 number of orders counted: at the third there is a chance of 40% that something good happens (balance above 0) or something bad (below 0), then both start again at 0 (Gemfire 05DBF, Royal Blood 05CE0; tried with `koeidatatest.py events`, the events are in the write-ups of both games); 14 number of the family ($FF none); 15 bit 1 rules itself; 16-35 five hired troops of 4 bytes: kind ($FF none), 1-2 men, 3 state (1 = here) |
| | person, 10 bytes from $60AD | 0-1 next person; 2 politics; 3 war; 4 charm; 5 region and 6 family ($FF none); 7 bits 0-3 status (1 prince, 2 vassal, 4 stays at home); 8 family that has made an offer ($FF none, a mark on the screen); 9 fame, only printed for a prince: +3 for a conquest, -3 for a defeat |
| Bushou Fuuunroku | region, 32 bytes from $6007 | 0-1 first person, 2-3 first person without a lord; 4 gold; 6 rice; 8 fields; 10 flood control; 11 town; 13 culture (*, an eye): tea gatherings raise it; 14 skill of the gold miners; 16 loyalty of the people; 17 strength of the castle; 19 action points (行動力); 20 bits 0-1 months until the guns are ready, 2-3 rules itself, 4-7 how many guns are being made; 21 bits 0-5 gold found (63 = used up), 6-7 searches left; 22-23 address of the daimyo; 24 soldiers; 26 guns; 28 training; 29 morale; 30 bit 4 typhoon, 5 riot, 6 epidemic, 3 and 7 during a battle, 0-2 open; 31 bits 0-1 months of work left, 2 has a gun smith (*), 4 has acted, 5 and 7 during a long battle, 6 tea things or a building ordered, 3 open |
| | person, 13 bytes from $6C98 | 0-1 next person; 7 bit 0 has horses, 1 guns, 2 an iron ship, 4 has acted, 5 has secretly changed sides; 8 bit 4 has a name of his own, 7 during a battle; 9 place in the battle; 11 number of the daimyo ($FF none); 12 loyalty. 2-6 and the other switches are open |
| Daikoukai, Uncharted | person, 10 bytes from $6BBE | 0 age; 1 charisma; 2 wisdom; 3 intelligence; 4 courage; 5 strength; 6-7 battle experience; 8-9 sailing experience |
| | the same people, 7 bytes from $6549 | 0 ship; 2 battle level; 3 sailing level; 4-5 portrait ($1000 and more: put together from chance parts, no two the same); 6 bit 0 is with you, bit 1 open. No use found for 1 |
| | ship, 7 bytes from $6C90 | 0 durability; 1 handling; 2 power; 3 guns; 4-5 crew (all five: the most it can have); 6 bits 0-3 type of ship, bits 4-5 kind of guns, bit 6 the ship exists |
| | what is on a ship, 24 bytes from $6AA4 | 0 number of its captain; 1-5 five kinds of goods ($FF none), 6-15 how much of each; 16-17 food x 10; 18-19 water x 10; 20-21 crew now; 22 training of the crew. 23 is open |
| L'Empereur | person, 15 bytes from $6005 | 0-1 next person; 2 country; 3 city; 8 age; 4, 5 eight grades A-D of 2 bits each (politics, finance, supply, building; leading, infantry, cavalry, guns); 6 experience; 7 loyalty; 9 soldiers / 100; 10 above 0 cavalry, 11 above 0 artillery; 12 training; 13 morale (*); 14 bits 0-3 status (8 dead, the others open), bit 7 has acted |
| | city, 28 bytes, U from $7176 | 20 men; 22 horses; 24 cannons; 26 ships; 0-1 next city; 2-3 first person; 4 country ($FF none); 5-6 people; 7 medical care, up to 100: it ends the plague; 8 industry; 9 commerce; 10 agriculture (these four are the menu Invest); 11 food and 12 goods of the people; 13 their loyalty; 14-15 gold; 16-17 food; 18-19 material; 27 switches: 0 much supply, 1 plague, 2 bad harvest, 3 strike, 4 has called up recruits, 5 high national tax, 6 and 7 less food and more goods for the people |
| | country, 18 bytes, U from $7068 | 0-1 first city; 2-3 and 4-5 two lists of people; 6-7 its ruler; 8 gold; 10 food; 12 material; 14 cannons in reserve; 16 a sum of gold that the computer compares with its gold (open) |
| Genchou Hishi | country, 42 bytes from $6B18 | 3-4 gold; 5-6 grain; 7-8 people; 9-12 town, fields, herds and crafts; 13 castle; 16 support of the people; 17-32 units of 16 kinds of soldiers, in the order of the army screen; 33 arms; 34 training; 35 bits 0, 1, 2 disasters (0 fewer births, 1 a poor year, 2 half the harvest), 3 its orders are finished, 4-7 which of four merchants is here; 36-39 the work of 9-12 that was ordered last; 40 four marks of 2 bits for the orders; 41 bit 0 the player has given it a written order (0 = it was left to its governor). 14 and 15 stand on the first screen behind a picture of gold and of grain, up to 200: how much gold and how much grain it yields. The screens have pictures, no words: these names are our reading of the pictures |
| | person, 26 bytes from $6005 (109 of them: for each of the 33 countries its ruler or governor and then its counselor, 政治顧問; then 43 others; the 8 generals of each player have the same form from $749E, 338 bytes per player) | 0-15 name; 16 number of the ruler it serves, 17 number of its country ($FF: none); 18 strength, bits 0-3 now, bits 4-7 highest; 19 and 20 four abilities, 0-4 for E to A: 19 bits 4-6 war, 19 bits 0-2 politics, 20 bits 0-2 command, 20 bits 4-6 popularity; 21 age; 22 bits 0-1 tie to the ruler (3 child, 2 by marriage), bits 2-4 culture, bits 5-7 way of speaking; 23 bits 0-1 post (0 general, 1 counselor, 2 governor, 3 ruler), bit 5 stand-in without a name, bit 6 ill or wounded, bit 7 empty place; 24-25 portrait |
| | child of a player, 22 bytes, 5 for each player from $756E | 0-15 name; 16 age; 17 and 18 the four abilities as in 19 and 20 of a person; 19 bits 0-1 strength, bits 2-4 way of speaking, bit 5 daughter, bit 7 no longer there; 20-21 portrait |
| Ishin no Arashi | person, 15 bytes from $6005 | 0 highest strength (体力), 1 strength now, 2 spirit (精神; these three up to 200); 3 learning (学力); 4 fighting (武力); 13 open to new things (先進性); 5-6 money in ryo; 7 special products (特産品) that can be sold; 8-9 post: bits 12-15 kind, bits 8-11 rank, low byte the domain or group (17 shogunate, 90 海援隊, 91 新撰組); 10, 11, 12 the opinions 尊王, 公議 and 佐幕; 14 number of the family name and face |
| | domain, 6 bytes from $7999 | 0-1 gold and rice (金米); 2 yield (石高); 3 sympathy (共感); 4 arms; 5 opinion x 2, bit 0 set when its leader is open to new things |
| | what each does, 8 bytes, 247 from $6C56: 201 people, then two troops per domain | 0 place on the map of Japan, 1 position there; 2 and 3 where it is going; 4 bits 0-3 what it does (0 nothing, 2 goes to a place, 1, 3, 6, 7 goes to a person, 3 to attack or threaten, 4 and 5 stays); 5 what the talk is about (0 ideas, 1 trust); 6 the person it is aimed at; 7 switches: 0-1 comrade (同志), 2 dead, 3 already met, 4 the troops wait, 6 is angry after a refusal (*), 7 has acted today |
| | trust, 7 bytes per person from $740E | three times a person ($FF none) and how much he is trusted; 6 trust not given to anyone. Together 100 |
| | troops of a domain, 3 bytes, two per domain, from $6BCC | 0-1 soldiers; 2 training, up to 200 |
| Top Management | company, 98 bytes from $65FB | 0 state (2 and 3: out of business); 2, 4, 6 places in the sales list of earlier years, 8 last year, 10 now; 24-27 cash, 38-41 sales, 42-45 sales of last year (32 bits, in 10000 yen); 32 debts; 34 savings; 46, 48, 50 shares; 58 name; 76, 78, 80, 82 and 96 addresses of its five tables, see below |

Top Management's five tables, one of each per company. The addresses are start values in the ROM (2FDFB, 98 bytes per company). "x 3" means one number for each of the three products. All are 16-bit words, in the accounts 32 bits up to byte 99.

| Table | Numbers |
|---|---|
| +76 staff, 34 bytes from $614B | 0 x 3 sales staff; 6 x 3 factory staff; 12 x 3 development staff; 18 people without a department (new ones start here); 20 wage; 22 bonus; 24 and 26 money per person spent this month on morale and on training (back to 0 afterwards); 28 ability (能力); 30 ability when the last round of results was shown; 32 morale. 28 and 32 go up to 100 |
| +78 development, 24 bytes from $61F5 | 0 x 3 quality of the product in development, up to 100; 6 x 3 is 1 when an improvement (改良) was ordered this month; 12 x 3 development money; 18 x 3 quality of the product on sale, which falls with time |
| +80 factory, 40 bytes from $626D | 0 x 3 made this month; 6 production lines, up to 100; 8 x 3 lines per product; 14 x 3 average of 20; 20 x 3 number ordered from the factory; 26 x 3 people needed per line; 32 x 3 stock; 38 production rate (生産率), up to 100 |
| +82 sales, 32 bytes from $6335 | 0 x 3 price; 6 image of the company, up to 100; 8 x 3 is 1 after advertising (宣伝) this month; 14 x 3 sold; 20 x 3 sales target per product, 1-100: a lower one raises morale; 26 x 3 customers |
| +96 accounts, 110 bytes from $63D5 | this month: 0 training, 4 morale, 8 advertising, 12 x 3 development, 24 fees for shares; 28 x 3 price paid for the shares; 40 result of share trading; 44 capital; 48 cost of the goods sold; 52 staff; 56 expenses; 60 money spent in the other menus (factory, hiring, dismissing, entertaining, development); 64 interest paid; 68 interest received; 72 and 76 profit and loss on shares; 80 x 3 sales; 92 profit and 96 loss of the term; 100-108 the last five places in the sales list, the newest at 108 |

The words printed next to the numbers give most of these names. Names with (*) are our own reading of what the code does, without a word on the screen. "Open" means that the code uses it but we could not tell what for. Most names were read in the routines of one version only. In the other one (J or U, and Suikoden or Bandit Kings) the records have the same size, and we compared how often each byte is used: nearly the same everywhere. In Royal Blood the numbers differ more from Gemfire's, so its routines were compared one by one: 459 of its 570 have a partner in Gemfire, 327 of them the same apart from addresses and texts, and where the records are used they have the same places and meaning. The record of a side in a battle is the exception: $6775 in Royal Blood, $6777 in Gemfire. Our own reading too: image, morale and sales target in Top Management (its special letters are hard to read), and in Genchou Hishi the four abilities (small pictures, no words), the ties, the posts and the culture.

Genghis Khan's records. Both versions have the same ones. In the country, the orders and the battle every byte has the same place. The Japanese name fields are one byte longer, so all bytes after a name are one higher there; the table gives the American places.

| Record | U | J | Bytes |
|---|---|---|---|
| Country, 83 bytes | $6DCD | $6E13 | 0-19 ten army units, two bytes each: kind (0 cavalry, 1 infantry, 2 archers, $FF none) and share of the soldiers in %; 20 arms; 22 skill; 24 soldiers; 26 economy; 28 people who build the town; 30 defense; 32 masons; 34-53 stock of ten kinds of goods; 54 food; 56 goods made since the last autumn (added to the stock in autumn); 58 artisans; 60 food grown, in the same way; 62 people who grow food; 64 gold; 66 morale; 68 tax in %; 70 extra tax already taken (until autumn); 72 share in % of 73-74 that can be called up; 73-74 men for new soldiers; 75, 77, 79 a merchant of China, Islam and the Uighurs is here; 81-82 address of the governor |
| Ruler or governor, 31 bytes (J 32), 27 of them | $65BF | $65C1 | 0-12 name; 13 age; 14 leadership; 16 judgment; 18 planning; 20 charm; 22 body; 24 battle; 26 loyalty: 0 family (the star in the lists), never rebels; 1 and 2 others, 2 rebels more easily; 27-28 picture; 29 number of the ruler; 30 kind: 100 ruler, 101 governor, 102 ruled directly from the home country |
| Prince, 29 bytes (J 30), 5 for each player | $6904 | $6921 | 0-28 as above |
| Child, 20 bytes (J 21), 5 for each player | $6C3D | $6C6F | 0-12 name; 13 age; 14 a value from which the six abilities are thrown later; 16 1 = boy; 18 picture |
| Capable man of a country, 8 bytes | $6B65 | $6B97 | offered to the player who takes the country. 0 age at the start; 1-2 value for the abilities; 3 how easily he rebels; 4 still there; 6 picture |
| Woman, 22 bytes, 40 of them | none | $7C16 | only in the Japanese version. 0-13 name; 14 number of her ruler ($FF none); 15 successful visits; 16, 18, 20 pictures |
| Orders to a governor, 19 bytes, one per country | $77D2 | $7818 | 0 orders given; 2 tax in %; 3 give gold when morale is low; 5 extra tax when money is short; 7 recruit soldiers; 9 buy arms; 11 and 12 treaty: kind (0 vassal, 1 tribute, 2 peace) and country; 13 country to attack; 14 pay when tribute is demanded; 16 accept when told to become a vassal; 18 country to send supplies to. $FF = no country |
| Map, 12 bytes per country | $768E | $76D4 | 0 and 2 place on the map; 4 number of its goods; 5-11 neighbours ($FF none) |
| Treaties, 4 players x 27 rulers, 1 byte | $79E6 | $7A2C | years that the treaty still lasts (one less every spring) |
| Prices | $7A8A | $7AD0 | 0 price level, new every spring; from 2 for each of the three merchants 11 words: has he this kind of goods? |
| Battle, one side, 27 bytes | $6001 | $6001 | 0-1 address of its general; 2 his kind (100-102); 3 country; 4 soldiers x 10; 6 food x 10; 9 volleys of arrows left; 10 ambushes left; 11 a duel was already tried |
| Battle, one unit, 11 bytes, 10 for each side | $6060 | $6062 | 0 soldiers; 2 and 3 place; 4 kind; 5 steps left; 6 has acted; 8 hunting; 9 hidden; 10 country |

Not read by any routine that we found: bytes 8 and 13-26 of a side in a battle (they are only set to 0).

Still without a name: what is marked "open" in the table of the other games.
`koeifields.py fields ROM ADDRESS` shows what is known about those bytes.

### Saved games

The saved game is a copy of the working memory in another bank of cartridge RAM.

| Games | Bank | Copied | Check |
|---|---|---|---|
| Sengoku, Nobunaga II (E) | 1 | $6004-$78D1 | the last 7 bytes: 16-bit sum of all bytes before, then `KOEI` and 0 |
| L'Empereur (E) | 1 | $6004-$7683, U $7685 | the same, but the byte after `KOEI` is not 0 |
| Sangokushi II, Romance II (E) | 3 and 2 | $6004-$7859 (R2 $7858) and $6004-$7DAC | the same, in both parts |
| Genghis Khan II (E) | 1 and 2 (two places) | $6004-$7745 | $7742 = $0DEF; $7744: 16-bit sum of $6004-$7743 |
| Genghis Khan (E) | 1 | $6001-$7FAA, U $7F08 | 16-bit sum at $7FAB, U $7F09, then `KOEI`; the byte $7000 does not count |
| Sangokushi, Romance (E) | 1 | $6001-$7FCB | sum at $7FCC, `KOEI` at $7FCE, without $7000 |
| Zenkokuban, Nobunaga's Ambition (E) | 1 | $6001-$7FEA | sum at $7FEB, `KOEI` at $7FED, without $7000 |
| Top Management (E; the first place) | 0, two places, $7004 and $7804 | $6004-$67F1 | begins with `KOEI`; sum of the words at $67E7 |
| Royal Blood, Gemfire (E; the first place) | 0, two places, $7000 and $7800 | $800 bytes | `KOEI` at + $765; **no sum** |
| Daikoukai, Uncharted (E) | 1 | $6000-$7060 | the letter `K` at $7060; **no sum** |
| Ishin no Arashi (E) | 1 | $6004-$7A3A | the letter `K` at $7A3A; **no sum** |
| Bushou Fuuunroku (E; only the part in bank 0) | 0 and 3 | $6004-$7D5D and $A004-$AC53 | the letter `k` at $7D5D; **no sum** |

- The games with `KOEI` and 0 answer 0 when the sum is wrong, 1 when there is no mark, and 2 when all is good (E). Suikoden and Bandit Kings have the same form.
- A single wrong byte is enough for the games with a sum to refuse the saved game (E). Zenkokuban and Nobunaga's Ambition then show a message and ask again (E).
- The games without a sum load a damaged or changed saved game without noticing it (E).
- `koeiformats.py save ROM FILE` checks a save file of an emulator.
