# Hydlide 3 - Yami kara no Houmonsha (J)

Hydlide 3 - Yami kara no Houmonsha (Japan).nes

- MD5: 937b48bc01f89e5652c37ccd56906991
- SHA1: b6840a614185f7d0554ea730935bc72ead7cb073
- SHA256: 0c1ca79da880eeee44db44ed6dd34e22de6e182dd12e58703a013f745196764d

## Secrets

### Music room

There is a place in the game where you can listen to all 15 songs, with their names: OUT OF FREEDOM, MYSTERIOUS DIMENSION, CAOS SEPARATER, FAIRYLAND, LIGHT METAL, THE SKYSCRAPER, THEME OF PRODUCTION, DRAGON, GAYZAC, a title with special letters, BATTLE IN THE SPLASH CAVE, BIG MONSTER, MAIN THEME, DISAPPEAR and NEW CREATER. **B** ends it, another button plays the next song.

It is the **house with the blue roof next to a large green building**, with a pool in front of it. A player who knows the game calls this place the **Subterranean City**.

To get in, go to the cemetery on the world map. In the group of three gravestones close together at the lower left, stand below the right one and walk **Up** against it. It opens if your きょうよう (education) is 50 or higher, or if you are level 7 or higher. Go down the hole. The house is on the next screen to the left.

It only opens when you have finished the game once. The game saves by itself when the ending starts: reset, choose **CONTINUE** (not START, which begins a new game without the mark) and walk back to the house.

Confirmed in parts: the room opened in the emulator with the mark and the place set by hand, and without the mark the door did nothing. The ending was started by hand, without fighting the last boss; it set the mark, and the mark was still there after Reset and CONTINUE.

**Super Hydlide (Mega Drive) is different.** There you can get into the music room through the cave directly west of the starting town, without having finished the game. Going into the music room also heals you. The same cave has 10,000 gold, which you can find on the ground; in Hydlide 3 there is no money on the ground anywhere. What is said here about Super Hydlide comes from a player who knows the game; that game was not looked at.

### VIP card: free money every day

The **VIP card** (VIPカード) fills your 10-gold coins up to 255, worth up to 2,550 gold, and you keep the card.

1. Get the money changer (りょうがえき). One is in a chest on the world map.
2. Sell it to a shop. You get the VIP card as well as the payment.
3. Have a Morality (こころ) of **66 or higher**.
4. Press **B**, choose どうぐをつかう (use item), then the VIP card, then つかう (use).

It fills the coins to 255 and does not add 255, so spend the 10-gold coins before you use it again. It works 10 times a day; the count starts again at midnight.

Confirmed in parts: in the emulator, with the card and the Morality set by hand, the card filled the coins with Morality 66 and did nothing with 65. How to get the card, the 10 times a day and the new count at midnight come from the code only.

## Technical details

Mapper 19, 16x16K PRG, 16x8K CHR. NMI $DEA6, RESET $FFD0, IRQ $DDC2.

Status: **read in the code.** Run in MesenCE.

Pad routine: the controllers are read at bank 14 $BB0B. Buttons in `$0103`, `$0100`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

- Bank 11 $9C5C ($BC5C when it runs) is the screen. `$0300` = the song (0-14), the names are in a table at $9CBE.
- Bank 10 $A508: when the player's place `$058C` is between 68 and 87 and bit 2 of `$0540` is set, `$04ED` = 0D opens it.
- Bank 13 $A003 sets bit 2 of `$0540`.
- The word that the script found is the mark of the RAM (HYDLIDE-3).

Seen in MesenCE (30 December 2026): by hand `$0540` = $14, `$058C` = $70, `$81` = 3 (map), `$84` = $62, `$85` = 0 (place): $A508 and $A51C ran, `$04ED` = $0D, OUT OF FREEDOM, then with A MYSTERIOUS DIMENSION. With `$0540` = $10 $A508 ran, but not $A51C. The table of doors is at bank 10 $A06F, map 3 at $A0FC. Bank 13 $A003 sets the mark, calls $C12F ($C9E2), which writes to the save RAM of the cartridge, shows something and stops at $A05E. It is called through $FE53 with A = 1 from $E7FC (see "What sets the mark").

The name of the town and the way in come from the user of this project, who recognised the screenshot (30 December 2026). The comparison with Super Hydlide on the Mega Drive also comes from them (31 December 2026); that game was not looked at.

### Map data and the way to the house

- `$81` = map, `$82` / `$83` = column / row, `$84`-`$85` = number of the screen.
- The table of maps is at 8K bank 17 $8143: width, height, first screen number (2 bytes), then one byte per place (FF = nothing), added to the first number.
- Map 3 is at $8246, 4 x 3, first screen $62. Rows: -- 62 63 64 / -- 65 66 -- / 67 68 69 6A. The house is screen $62, column 1, row 0.
- A screen has 4 bytes at $E0BE + 4 x number: its blocks (16 x 12) and its colours. For $62 these are $8870 and $8F30, in 8K banks 3 and 10. `tools/hydlide3_map.py` draws all screens from the ROM.
- The cemetery is screen $12 of map 0, column 8, row 1. Bank 10 $A306 is the gravestone: level `$0512` >= 7 or education `$052D` >= 50 opens it and sets bit 0 of `$0585`. $A369 then goes to map 3, screen $63 (the eight bytes at $A379).

Seen in MesenCE (31 December 2026), with the place, the level and the education set by hand: at level 1 the stone stayed shut with education 40 and 49 and opened with 50; at level 7 it opened with education 4. The hole led to screen $63, and walking left from there led to $62.

### What sets the mark

- Bank 12 $9F84: when the hit points of a boss (`$05B4`-`$05B5`) run out, bit 3 of `$0583` is set. From the code this is the last boss; the fight itself was not played.
- $FD7B: in the fight mode `$05A7` = 3 this bit leads to $FE3B, which sets `$74` = 2. $E7F4 then calls bank 13 $A003.
- Bank 13 $A003 sets bit 2 of `$0540`, puts the player back at the start (map 2, screen $5F) and saves `$050A`-`$0586` with $C9E2.
- A new game sets `$0540` = $10 (bank 11 $8357), which clears the mark.

Seen in MesenCE (31 December 2026): with `$05A7` = 3 and `$0583` = 8 set by hand, $FE3B, $FE4E and $E7FC ran, the ending began and `$0540` went from $10 to $14. After Reset and CONTINUE it was still $14.

### Money and the VIP card

- Money is three counts of coins, 0-255 each, plain binary: `$0550` = coins of 10 gold, `$0551` = of 100, `$0552` = of 1000.
- Items are from `$0553`, two bytes each: number of the item (FF = empty) and how many. The VIP card is item $32, the money changer item $25.
- Bank 11 $A9CB uses the card: Morality `$0533` >= $42 (66) and `$A0` < 10, then `$0550` = $FF and `$A0` + 1. Bank 14 $BBB6 sets `$A0` to 0 at midnight; loading a game does too (bank 11 $80BF).
- Bank 11 $8E97: after the sale of item $25, item $32 is added. The chest with item $25 is on screen $20 of map 0 (list at bank 10 $B56F).
- The other places that add money: enemies (bank 12 $A158, at most 8000 gold) and selling (bank 11 $8D39). No spot on any map gives money; `tools/hydlide3_spots.py` lists all spots.

Seen in MesenCE (31 December 2026), with no coins, the card and the Morality set by hand: with Morality 66 `$0550` went from 0 to $FF, `$A0` from 0 to 1, and the card stayed; with 65 nothing changed.

### Status screen in RAM

The status screen is drawn at bank 14 $A0FC. Values are plain binary; those of several bytes have the low byte first.

| On screen | Meaning | RAM |
|---|---|---|
| なまえ | Name | `$050A`-`$0511` (tile numbers, あ = $91, 0 = empty) |
| クラス | Class | `$0513`, low 4 bits: 0 せんし, 1 ごうとう, 2 そうりょ, 3 しゅうどうし |
| レベル | Level | `$0512` |
| たいりょく | HP, current / max | `$0516`-`$0517` / `$0514`-`$0515` |
| まりょく | MP, current / max | `$051F`-`$0520` / `$051D`-`$051E` |
| こうげきち | Attack, with equipment / base | `$06F2`-`$06F3` / `$0525` |
| ぼうぎょち | Defence, with equipment / base | `$0526` / `$0527` |
| きびんさ | Agility, after equipment weight / base | `$0528` / `$0529` |
| けいけんち | Experience | `$0534`-`$0536` |
| もてるおもさ | Weight you can carry | `$0537`-`$0538` |
| わんりょく | Strength | `$06F1` (normal value in `$051B`) |
| きようさ | Dexterity | `$052B` |
| きょうよう | Education | `$052D` |
| こころ | Morality | `$0533` |
| みりょく | Charm | `$0531` |
| こううん | Luck | `$052F` |

#### The second page

Press a button on the status screen for the next page (drawn at bank 11 $8690).

| On screen | Meaning | RAM |
|---|---|---|
| じょうたい | Condition | `$051A`: 0 せいじょう (normal), 1 キケン!! (danger, HP very low), 2 どく (poison), 3 しょくじがしたい (hungry), 4 ねむい (sleepy); the causes are bits of `$0508`, see "Other RAM" |
| しょじきん | Money | `$0550` x 10 + `$0551` x 100 + `$0552` x 1000 |
| つかいこなす | Weapon weight you can handle | `$0539`-`$053A` (500 + strength x 42) |
| もてるおもさ | Weight you can carry | `$0537`-`$0538` |
| そうび | Weapon | `$0541` (0 = none, else item number + 1) |
| | Armour | `$0542` (item number - $0D) |
| | Shield | `$0543` (item number - $13) |
| | Helmet | `$0544` (item number - $18) |

Seen in MesenCE (31 December 2026): with `$0550` = $21, `$0551` = $22 and `$0552` = $23 set by hand the page showed 38,730, and `$0541`-`$0544` = 4, 2, 3, 2 showed せいなるけん, くさりのよろい, どうのたて and にほんのかぶと.

To change them:

- Attack, defence and agility: change the base value. Bank 14 $AA34 works out the other one from it and the equipment.
- Strength: change both `$06F1` and `$051B`. Bank 14 $BD0B halves `$06F1`; bank 10 $B2CC and bank 11 $8098, $9042 and $A663 copy `$051B` back into it.
- Weight limit: strength x 140, worked out only when the character is made (bank 11 $8317) and at a new level ($94D6). Change `$0537`-`$0538` for an immediate effect.
- Class: when the character is confirmed, the class is also put in the high 4 bits of `$0513` (bank 11 $842F), so a new そうりょ has $22.
- Starting values: `$051C`, `$052A`, `$052C`, `$052E`, `$0530` and `$0532` keep the first strength, agility, dexterity, education, luck and charm. The code for a new level (bank 11 $936F) uses them for the gains.

Seen in MesenCE (31 December 2026): on the screen shown when a character is made, a different number was written by hand to each address when $A0FC ran, and each number appeared in its place. For the weight and the experience only the low byte was changed, and for HP, MP and attack too. The name was not changed by hand: its address comes from the code ($D674) and from the RAM after あ was entered. The notes on how to change the values come from the code only.

### Other RAM

Values of two bytes have the low byte first. Times are in minutes of the game.

| What | RAM |
|---|---|
| Hour / minute | `$04FC` (0-23) / `$04FD` (0-59) |
| Day | `$0545`-`$0546` (up to 999) |
| Map / column / row | `$81` / `$82` / `$83` |
| Number of the screen | `$84`-`$85` |
| Place of the player on the screen | `$058C` (left to right), `$058E` (top to bottom) |
| Direction of the player | `$0590`, low 2 bits |
| Condition bits | `$0508`, see "The bits" |
| Time since the last meal | `$04F0`-`$04F1`; hungry after 360 (food in the bag is eaten instead); then, without food, you lose HP equal to your level about every 17 minutes |
| Time since the last sleep | `$04F2`-`$04F3`; after 960 you are sleepy and strength `$06F1` is halved, and it is halved again about every hour |
| Time left without magic | `$04F4`-`$04F5` |
| Time left of the potion of deception | `$04F6`-`$04F7` |
| Time left of the lamp / of the cat's eye | `$0502`-`$0503` / `$04FE`-`$04FF` |
| Items | `$0553`-`$057A`: 20 times 2 bytes, item number (FF = empty) and how many (bit 7 = equipped) |
| Chests | `$057C`-`$0582`: one bit each, 1 = not opened yet, see "The bits" |
| Things that happened in the story | `$0540`, `$0583`, `$0584`, `$0585`, see "The bits" |
| Where the game goes on after loading | `$0547`-`$054E`: map, column, row, screen (2 bytes), place (2 bytes), direction |
| Speed of the game (スピードをかえる) | `$06F0` (0-2) |
| Good kills | `$05AA`; at 10 the Morality goes up by 1 and it starts again |
| Uses of the VIP card today | `$A0` |
| Enemies | five places of $16 bytes from `$05AC`: +0 bit 7 = there is an enemy, +2 kind, +3 left to right, +5 top to bottom, +8 and +9 HP |

`$050A`-`$0586` is what the game saves.

Seen in MesenCE (31 December 2026): `$04FC` = $15, `$04FD` = $1E, `$0545` = $63 set by hand showed day 99 and 21:31, at night; the player went to the place written to `$058C` and `$058E`; `$051A` = 2, 3 and 4 showed the three conditions; two enemies on the screen were at the places in the list, with 30 and 50 HP. The rest comes from the code only.

### The bits

Bit 0 is the lowest one (value 1), bit 7 the highest ($80). "Unused" means that no code sets the bit or tests it.

| RAM | Bit | Value | Meaning when it is 1 |
|---|---|---|---|
| `$0508` | 0 | 01 | hungry |
| | 1 | 02 | magic does not work, for `$04F4`-`$04F5` minutes |
| | 2 | 04 | poison |
| | 3 | 08 | cannot move ("からだがうごかないぞ"); change direction 20 times (`$0591`) to get free |
| | 4 | 10 | enemies do not notice you |
| | 5 | 20 | sleepy |
| | 6 | 40 | danger: HP is very low (キケン!! on the status page) |
| | 7 | 80 | dead |
| `$0509` | 0 | 01 | magic: you can see in the dark (`$04FE`-`$04FF`) |
| | 1 | 02 | magic: you can carry a quarter more (`$0500`-`$0501`) |
| | 2-7 | FC | **unused** |
| `$0540` | 0 | 01 | the fairy is free and comes with you (screen $10A) |
| | 1 | 02 | the lock of her prison is open (screen $112) |
| | 2 | 04 | game finished: opens the music room |
| | 3 | 08 | **unused**; see below |
| | 4-7 | | the speed that you chose, copied to `$06F0` |
| `$0583` | 0 | 01 | the boss of map 26 is beaten |
| | 1 | 02 | the boss of map 14 is beaten |
| | 2 | 04 | the boss of map 13 is beaten |
| | 3 | 08 | the last boss is beaten; starts the ending |
| | 4-7 | F0 | **unused** |
| `$0584` | 0 | 01 | Jim's scroll was read: a building stands in the lake on the world map. Bank 14 $8682 loads screen $3F (with the building) in place of $3E (only the lake); its door leads to map 17, screen $E0 |
| | 1 | 02 | **unused** |
| | 2 | 04 | the power of the laser barrier was turned down (screen $E8) |
| | 3 | 08 | the lifts have power (switch on screen $A1) |
| | 4 | 10 | the door under the robot head on screen $F0 (map 19, lower right) works from that side; see below |
| | 5 | 20 | the computer on screen $F0 was read: the gate on screen $F3 stays open, and the computer shows its second set of messages; see below |
| | 6 | 40 | the computer on screen $D0 was read: a sound plays when you step on the hidden dimension charm on screen $B7; see below |
| | 7 | 80 | the dragon's fang was given away |
| `$0585` | 0 | 01 | the gravestone is open |
| | 1 | 02 | the PIN card opened the door on screen $33 |
| | 2 | 04 | the holy water opened the way on screen $59 |
| | 3 | 08 | the empty chest with the hidden stairs was examined once |
| | 4 | 10 | you went through screen $1D with the dimension charm; the world map gets other enemies |
| | 5 | 20 | the holy water was used; somebody has something else for you until you have the fairy armour |
| | 6-7 | C0 | **unused** |
| `$95` | 0-1 | 01, 02 | light of the lamp: 1 = oil, 2 = super oil |
| | 2-3 | 0C | **unused** |
| | 4-5 | 10, 20 | the light has changed, draw the screen again |
| | 6 | 40 | cat's eye works |
| | 7 | 80 | the lamp is on |

Danger (`$0508` bit 6): bank 15 $EB2F compares HP `$0516`-`$0517` with the maximum `$0514`-`$0515` (called from $D42C when HP is filled up and from $EA12 in the normal running of the game). HP at or below an eighth of the maximum sets the bit (below 3 when the maximum is under 10); above that it is cleared. It does this through $D92C with A = 1 or $FF. The bit and `$051A` = 1 only choose the word that is shown (bank 11 $868C, bank 7 $B0C7); no code was found that makes you weaker or stronger because of them. Several conditions can be there together, but the page shows only one: danger first, then poison, hungry, sleepy. Seen in MesenCE (31 December 2026): maximum 40, HP 5 and 1 set the bit and showed キケン!!, 6 did not; maximum 9, HP 2 did and 3 did not; with full HP the bit went away.

The stairs (`$0585` bit 3) are part of the story, not a secret: in the Subterranean City (map 3, screen $67) the chest at the upper left is empty, and looking at it a second time shows stairs to a cave (map 13, screen $B9). Bank 10 $BDCA. Seen in MesenCE, with the player put on that screen by hand.

The door on screen $F0 (`$0584` bit 4): it joins screen $F0 of map 19 with screen $CC of map 16. From $F0 it does nothing until you have come through it once from map 16 (screens $CB and $CC, bank 10 $AA97, which sets the bit). After that it works both ways (bank 10 $ABD4, the only place that tests the bit). Going back to map 16 without the space suit (`$0542` = 7) kills you; the bit has nothing to do with that. Seen in MesenCE (31 December 2026), with the player put there by hand: with the bit off the door did nothing; with it on and the suit, screen $CC; with it on and no suit, screen $CC and dead; from $CC with the suit, screen $F0 and the bit was set.

The gate on screen $F3 (`$0584` bit 5): the gap in the wall in the middle of the screen (`$058C` = $98, `$058E` = $78-$8F). With the bit off, stepping into the gap shuts it (bank 10 $AC0D, which sets `$A1` to 1): from above you are stopped, from below you get through and it is shut behind you. Leaving the screen clears `$A1` and it is open again, until you step into it. With the bit on it never shuts. Bank 14 $84C0 decides whether you can pass, $8169 draws the shut gate.

The computer on screen $F0 (bank 10 $B857) sets the bit when you read it. The first time it shows six messages: the people of the palace flee from the ruler of darkness into space, dig through the ground of Fairyland with their ship and sink the palace in the lake. When the bit is already on it shows six others: the ship is broken, they drift in space and ask for help; the space compass shows the place.

Seen in MesenCE (31 December 2026): the gate from both sides with the bit off and on, the gate open again after leaving the screen, and both sets of messages. The player was put there by hand, and the messages were started from another screen.

The hidden dimension charm (`$0584` bit 6): it lies on screen $B7 of map 13, at `$058C` = $A0, `$058E` = $78, and cannot be seen. The computer on screen $D0 (bank 10 $B7B2) sets the bit and tells you where it is: deep in the cave, from the old writing 3 steps south and 5 steps west. The only place that tests the bit is bank 10 $A85C: with the bit on, and without the charm in the bag, stepping on the place plays sound 3 ($A86A). The bit does not decide whether you can have the charm: しらべる on that place gives it with the bit off too (bank 10 $B723 does not look at the bit).

Seen in MesenCE (31 December 2026), with the player put there by hand: the charm was found with the bit off and with it on; walking over the place ran $A86A only with the bit on and no charm in the bag. The sound itself was not listened to. The ten messages of the computer were started from another screen.

The unused bits: all code that reads `$0540` looks at bits 0, 1, 2 or 4-7. A new game writes $10, so the bit starts as 0, and the code that changes the other bits leaves it as it is. Seen in MesenCE (31 December 2026): the same buttons were played twice for some seconds (walking, attacking, status screen) with $10 and $18; all 2 KB of RAM were the same afterwards, except `$0540`. With $18 the bit was still there after changing the speed, and after saving, Reset and CONTINUE. The same test with only bit 1 of `$0584` on, and with all unused bits of `$0509`, `$0583`, `$0584`, `$0585` and `$95` on, also changed nothing else in RAM. Some of these are cleared together with their neighbours: bits 6-7 of `$0585` when you go to another map, bits 2-3 of `$95` when you put oil in the lamp.

Bits 0-2 of `$0585` are cleared when you go to another map, camp or finish the game, so those three close again. Writing 1 to a story bit skips that step, but not the things that you get there.

Chests: the item number is followed by the screen. Set a bit to 1 to fill the chest again. "Unused" = no chest has this bit; a new game sets these bits to 1 like the others.

| RAM | bit 0 | bit 1 | bit 2 | bit 3 | bit 4 | bit 5 | bit 6 | bit 7 |
|---|---|---|---|---|---|---|---|---|
| `$057C` | 25 ($20) | 08 ($67) | 00 ($67) | empty ($67) | empty ($67) | empty ($67) | 38 ($6F) | 0B ($6F) |
| `$057D` | 3B ($6F) | 37 ($70) | 20 ($70) | 38 ($70) | 33 ($70) | empty ($70) | 35 ($72) | empty ($72) |
| `$057E` | 2C ($73) | 1E ($73) | 27 ($73) | empty ($73) | 2A ($93) | unused | unused | 06 ($9D) |
| `$057F` | 3D ($122) | 3A ($AE) | 22 ($B0) | 34 ($B2) | 12 ($B5) | 2B ($B6) | 43 ($B7) | 11 ($B8) |
| `$0580` | 38 ($BB) | 05 ($C0) | 3F ($C2) | unused | 1C ($CA) | 0A ($D3) | 3E ($D7) | 39 ($DD) |
| `$0581` | 20 ($DF) | 42 ($E2) | 41 ($F0) | 1F ($F2) | 18 ($FA) | 28 ($114) | 3C ($71) | 45 ($9A) |
| `$0582` | 04 ($3E $3F) | unused | unused | unused | unused | unused | unused | unused |

Seen in MesenCE (31 December 2026): the messages of `$0540` bits 0 and 1, `$0584` bits 2, 3, 5 and 6, `$0508` bit 3 and the hidden stairs. For most of them the code was started from another screen by changing an address in the memory of the emulator, so the way to these places was not played. The bits changed as in the list. `$0584` bit 0 was tried by walking off the lake screen and back: with 0 only the lake, with 1 the building; reading the scroll there set the bit and made the building appear. The rest comes from the code only.

### All items

The item table is at bank 7 $A3CF, 8 bytes for each item: weight (2 bytes), price / 10 (2 bytes), attack, defence, reach, sort. What an item does when you use it: table of addresses at bank 11 $A056. Item numbers are hexadecimal. The price is the basic price, before the shop changes it for your charm; * = shops do not buy it. "Chest" gives the screens that have it in a chest; shops and enemies are not in the list.

| No. | Item | English | Attack / defence | Weight | Price | Effect | Chest on screen |
|---|---|---|---|---|---|---|---|
| 00 | ナイフ | Knife | attack 7 | 500 | 50 |  | $67 |
| 01 | たんけん | Short sword | attack 15 | 2000 | 1000 |  |  |
| 02 | ながいけん | Long sword | attack 30 | 4000 | 5000 |  |  |
| 03 | せいなるけん | Holy sword | attack 50 | 6000 | 20000 |  |  |
| 04 | ぎんのつるぎ | Silver sword | attack 70 | 8000 | 20000 |  | $3E $3F |
| 05 | ほのおのつるぎ | Flame sword | attack 50 | 3000 | 50000* |  | $C0 |
| 06 | ひかりのつるぎ | Sword of light | attack 100 | 3000 | 100000 |  | $9D |
| 07 | スリング | Sling | attack 20 | 1000 | 100 |  |  |
| 08 | やり | Spear | attack 30 | 3000 | 3000 |  | $67 |
| 09 | こがたのゆみ | Small bow | attack 50 | 3000 | 5000 |  |  |
| 0A | いだいなゆみ | Great bow | attack 180 | 6000 | 10000 |  | $D3 |
| 0B | こんぼう | Club | attack 10 | 1000 | 500 |  | $6F |
| 0C | オノ | Axe | attack 40 | 5000 | 4000 |  |  |
| 0D | たたかいのオノ | Battle axe | attack 80 | 10000 | 8000 |  |  |
| 0E | かわのふく | Leather clothes | defence 10 | 3000 | 500 |  |  |
| 0F | くさりのよろい | Chain mail | defence 20 | 5000 | 5500 |  |  |
| 10 | どうのよろい | Copper armour | defence 40 | 10000 | 20000 |  |  |
| 11 | ぎんのよろい | Silver armour | defence 80 | 20000 | 50000 |  | $B8 |
| 12 | まほうのよろい | Magic armour | defence 30 | 5000 | 20000 |  | $B5 |
| 13 | ようせいのよろい | Fairy armour | defence 60 | 10000 | 50000* |  |  |
| 14 | たて | Shield | defence 5 | 2000 | 450 |  |  |
| 15 | せいしんのたて | Spirit shield | defence 10 | 5000 | 1000 |  |  |
| 16 | どうのたて | Copper shield | defence 20 | 10000 | 5000 |  |  |
| 17 | いのちのたて | Shield of life | defence 30 | 10000 | 30000 |  |  |
| 18 | ようせいのたて | Fairy shield | defence 40 | 5000 | 60000* |  | $FA |
| 19 | かぶと | Helmet | defence 3 | 1000 | 400 |  |  |
| 1A | にほんのかぶと | Japanese helmet | defence 10 | 3000 | 1500 |  |  |
| 1B | ほしのかぶと | Star helmet | defence 15 | 5000 | 10000 |  |  |
| 1C | ようせいのかぶと | Fairy helmet | defence 25 | 3000 | 20000* |  | $CA |
| 1D | きずぐすり | Healing salve |  | 100 | 50 | HP +20 |  |
| 1E | どくぬき | Antidote |  | 100 | 100 | cures poison | $73 |
| 1F | やくそう | Medicinal herb |  | 300 | 1000* | MP +20 | $F2 |
| 20 | たかいきずぐすり | Expensive healing salve |  | 100 | 300 | HP +60 | $70 $DF |
| 21 | すごいきずぐすり | Amazing healing salve |  | 100 | 1000 | HP +100 |  |
| 22 | ケガナオール | Kega-naoru ("heals wounds") |  | 100 | 5000 | HP full | $B0 |
| 23 | いのちのみず | Water of life |  | 300 | 10000 | equip it: when you die it is used up and you come back with HP = level x 2 |  |
| 24 | まやかしのくすり | Potion of deception |  | 300 | 1000 | enemies do not notice you for 15 minutes (60 at most) |  |
| 25 | りょうがえき | Money changer |  | 500 | 5000 | changes small coins into bigger ones; sell it to get the VIP card | $20 |
| 26 | かみのじゅうじか | Cross of God |  | 1000 | 10000 | equip it: defence +15 |  |
| 27 | せんしのいし | Warrior's stone |  | 1000 | 5000 | equip it: attack +15, and holding A keeps attacking | $73 |
| 28 | キャンプのどうぐ | Camping gear |  | 5000 | 200000 | saves the game where you are, HP full, next morning 7:00 | $114 |
| 29 | キャッツアイ | Cat's eye |  | 1000 | 5000 | 30 minutes (60 at most); probably lets you see in the dark |  |
| 2A | まほうのおまもり | Magic charm |  | 1000 | 25000 | carry it: magic that runs for a time lasts twice as long | $93 |
| 2B | しょくりょう | Food |  | 500 | 250 | HP +30 and no hunger; eaten by itself when you are hungry | $B6 |
| 2C | ランプ | Lamp |  | 1000 | 5000 | equip it for light; needs oil | $73 |
| 2D | オイル | Oil |  | 500 | 500* | lamp burns 120 minutes more (480 at most) |  |
| 2E | スーパーオイル | Super oil |  | 500 | 1000* | the same as oil, with a different light |  |
| 2F | 10コイン | 10-gold coin |  | 10 | 10* |  |  |
| 30 | 100コイン | 100-gold coin |  | 10 | 100* |  |  |
| 31 | 1000コイン | 1000-gold coin |  | 10 | 1000* |  |  |
| 32 | VIPカード | VIP card |  | 100 | 0* | 10-gold coins to 255 (see the secret above) |  |
| 33 | ニベアんクリーム | Nivea-like cream |  | 1000 | 2000 | joke: "your chapped skin is healed" | $70 |
| 34 | アツタのおまもり | Atsuta charm |  | 1000 | 500 | joke: "you feel happy" | $B2 |
| 35 | りょうまくんにんぎょう | Ryoma doll |  | 500 | 1000 | joke: "don't mope!" | $72 |
| 36 | T&Eパック | T&E pack |  | 1000 | 10000 | joke: "you won a T&E sweatshirt!!" |  |
| 37 | おどレーター | Odo-reetaa (like Odor-Eaters) |  | 1000 | 30 | joke: "the smell of your feet is gone" | $70 |
| 38 | つけもののいし | Pickling stone |  | 10000 | 10* | joke: "it was heavy" | $6F $70 $BB |
| 39 | たいようのオイル | Sun oil |  | 500 | 500 | joke: "it will protect you from the sun" | $DD |
| 3A | ドラゴンのキバ | Dragon's fang |  | 500 | 20000* | somebody takes it from you (bit 7 of `$0584`) | $AE |
| 3B | ジムのまきもの | Jim's scroll |  | 1000 | 10* | read it at the lake, screen $3E of the world map: a building appears in the lake; used up | $6F |
| 3C | あんしょうカード | PIN card |  | 100 | 1000* | use it on screen $33 of the world map | $71 |
| 3D | くものいし | Cloud stone |  | 200 | 500* | carry it; needed in map 7 | $122 |
| 3E | つのぶえ | Horn |  | 500 | 10000* | blow it on screen $4C of map 1 | $D7 |
| 3F | バラリスのぞう | Statue of Varalys |  | 500 | 5000* | use it on screen $49 of map 1; somebody gives you the exit charm if you have it | $C2 |
| 40 | でぐちのおまもり | Exit charm |  | 500 | 10* | use it on screen $F7 (map 20); without it no camping in maps 20-24 |  |
| 41 | うちゅうコンパス | Space compass |  | 1000 | 5000* | works only in map 15 | $F0 |
| 42 | うちゅうふく | Space suit | defence 40 | 10000 | 10000* | equip it instead of armour, shield and helmet | $E2 |
| 43 | じげんのおまもり | Dimension charm |  | 500 | 10* | equip it; it cannot be taken off again | $B7 |
| 44 | せいすい | Holy water |  | 500 | 10 | use it on screen $59 of map 2; elsewhere no effect |  |
| 45 | ナムコットグッズ | Namcot goods |  | 1000 | 12750 | joke: "you got Namcot goods!!" | $9A |

Enemies that can leave an item (byte $15 of the enemy, bank 12): 24 (number 24), 16 (25), 27 (28), 1F (29), 2B (30, 33 and 39), 21 (31), 38 (36), 0B (40).

Seen in MesenCE (31 December 2026): all names were read from the item menu, with the items put in the bag by hand. The messages of items 33-39, 44 and 45 were seen by using them, and the VIP card was tried. The other effects come from the code only. The English names are translations made for this file, and the effect of item 29 is a guess.
