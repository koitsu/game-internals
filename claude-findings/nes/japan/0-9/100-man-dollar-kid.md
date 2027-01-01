# 100 Man Dollar Kid - Maboroshi no Teiou Hen (J)

100 Man Dollar Kid - Maboroshi no Teiou Hen (Japan).nes

- MD5: 9a3d56dc0f7dbb61e0e6dccdeba40160
- SHA1: bd3f155e1097ecc434fd1f0c6ae9f5c093eef83e
- SHA256: 8a506e04eceea3e7cd36f925c6116b05454224dfc35d6f18a5f64fc536d1f789

## Secrets

### Four special names

When you start a new game you enter a name. Four names do something special if you also hold the right buttons at the moment when you finish the name.

| Name | Hold | What you get |
|---|---|---|
| **おかねもち** ("rich person") | **A + Start** on controller 1 | 10,000,000 in money |
| **うと゛いかに** ("Nikaidou" backwards) | **A + Start** on controller 1 | 100,000,000 in money, the test mode, and a jump straight to the last game |
| **しんて゛い** ("dead") | **A + Start** on controller 1 | the Game Over screen at once |
| **もにたおん** ("monitor on") | **A + Start** on controller 1 and **A + Left** on controller 2 | the test mode |

1. On the title hold **Down** for a moment to choose QUEST, press **Start**, then choose START. After the story enter the name. The mark ゛ is a letter of its own in the last row (not the small circle beside it).
2. Put the cursor on おわる (end). Hold **Start** first (and **A + Left** on controller 2 for the last name), then press **A** and keep everything held. No other button may be held.
3. Let go when the name screen is gone.

In the test mode the casino machines give the result that you point at with your cursor.

Confirmed: tried in the emulator.

### A message from the makers

1. On the map, go to the place where you pay to travel to another area.
2. Hold **A + Left** on controller 2, and no other button on it, while you go in.
3. Instead of the travel menu you read a letter from the makers, who thank you for buying the game. **A** or **B** closes it.

Confirmed: tried in the emulator.

### Win any poker match at once

The makers left a menu for their tests in the poker games.

1. Begin with the name **うと゛いかに** or **もにたおん**, as in the table above. Both switch the menu on.
2. Play poker. When the dealer takes the table charge (てーぶる・ちゃーじを いただきます), press **Start** (not A).
3. A menu opens: はじめて, とちゅうでやめる ("stop in the middle"), こんぴゅーたのかち ("the computer wins"), ぷれーやのかち ("the player wins"). Go to a line with the d-pad and press **A**.

With うと゛いかに you sit in front of the emperor, the last opponent. There ぷれーやのかち (**Down**, then **Right**) wins the match: he drinks to you and shows who he is.

Confirmed: tried in the emulator against the emperor; for this test the name was put in by hand. The two choices for the computer ended in GAME OVER. The other poker matches were not tried, but they use the same code.

## Technical details

Mapper 1, 16x16K PRG, no CHR ROM. NMI $E5E4, RESET $C000, IRQ $E5F2.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: see below. `$F5`/`$F6`, held `$F7` (pad 1) / `$F8` (pad 2). Expansion controllers count as well ($E534).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: four names that work as cheats

The game compares your **name** (`$0559`) with four secret words when the map part begins (bank 13 $8CFE).
For the first three, **hold A+Start on controller 1** at that moment; for the last, **hold A+Left on controller 2**.

| Name | Meaning | Held | What you get |
|---|---|---|---|
| おかねもち | rich person | A+Start (1) | **10,000,000** instead of the normal money ($8D11) |
| うと゛いかに (*nikaidou* backwards, as stored) | the name Nikaidou | A+Start (1) | **100,000,000**, debug mode on, and a jump straight to a later part of the game ($8D26, bank 11 $93FE) |
| しんて゛い | *shindei*, or *idenshi* (gene) backwards | A+Start (1) | a jump to another part of the game (bank 11 $9681) |
| もにたおん | "monitor on" | A+Left (2) | **debug mode on** (`$A9` = 1) |

The letters are my reading of the tile numbers ($8D72-$8D8A), with あ = $0A and so on in the normal order. I did not check them on the screen;
the first and the last word make sense, so the order should be right.

Debug mode (`$A9`):
- in the casino games the machine waits less and takes your cursor position as the result (`$0561`; bank 9 $AF4E and $B790, bank 10 $900A and $AA46)
- on the map, A+Left on controller 2 calls a developer routine (bank 13 $80BE)

### Secret: skip the beginning (wrong place, see "Read again in the code")

**Hold A+Left on controller 2** when the game starts (bank 10 $801C, exactly those two): the normal opening menu is skipped and another screen is shown.
What that screen is and where it leads is not clear from the code alone.

### Unknown

Bank 13 $81F3 also tests A+Left on controller 2 and would move you from one special spot of the map to another. I found nothing that calls it directly.

### Read again in the code (26 December 2026)

Correction: the check at bank 10 $801C is not at the start of the game. Bank 10 $8019 is called through $C0FD from the map (bank 13 $809D). It is the place that takes you to another map: it returns the number of the new map, which goes to `$0556` (bank 13 $80A0 to $80A5; $FF = no change). With `$F8` = $82 it calls $8223, which prints the text at $8268 and waits until $C0A9 returns 7 or 8 (B or A).

The text at $8268 uses the tile order あ = $0A and so on. It reads まんきっと゛ まほ゛ろしのていおうへん を おかいあけ゛いたた゛き まことに ありか゛とうこ゛さ゛います ... (thank you for buying this game, from the makers' team). This proves the order of the letters, so the spelling of the four names is right.

The name: bank 11 $8673 (at most 6 letters, `$0559` on, $FF at the end). $816A reads the letter from the tile under the cursor, so the stored values are the tiles of the keyboard. ゛ is $3D there.

When the names are compared: bank 13 $8CFE is the first call of the map program ($8013: `$A9` = 0, then `jsr $8CFE`). $8CFE reads the controllers once itself ($C07C). The held byte must be exactly $90 (`$F7`) or $82 (`$F8`). The map program starts again after the opening (bank 11 $812D), after Game Over (bank 11 $9702) and when you change the map. Game Over ends with A + Start ($96E6), so there the buttons are already held.

- うと゛いかに: $C106 goes to bank 11 $93FE. It runs a casino game through $C0EE; result 3 leads to $9739 (ending), anything else to $9681.
- しんて゛い: $C109 goes to bank 11 $9681. This is also where bank 13 $81EA goes when the money is gone (`$0561` = $FF): Game Over.

Bank 13 $81F0 (the move between two special spots) still has no caller.

To test: new game, name もにたおん, hold A + Left on controller 2 until the map is there: `$A9` = 1. Name おかねもち with A + Start on controller 1: `$0562` to `$0565` are the money.

To test the letter: map, transport place, A + Left on controller 2 while going in: the text instead of the menu.

Seen in MesenCE (26 December 2026): QUEST, START, all four names typed on the name screen. The buttons are looked at only a few frames after A on おわる, so Start must be held before. おかねもち: `$0562`-`$0565` = 80 96 98 00 (10,000,000). うと゛いかに: 00 E1 F5 05 (100,000,000), `$A9` = 1 and a picture of a big house at night. しんて゛い: GAME OVER at once. もにたおん: `$A9` = 1, but only when A + Start is held on controller 1 as well: with $8D05 the routine ends for all four names if `$F7` is not $90. The casino machines were not tried in the test mode.

Seen in MesenCE (26 December 2026): first map (Las Vegas), the visit to the travel place was started by hand (`$0572` = $C2). With A + Left held on controller 2 the letter came, beginning with "$100まんきっど まぼろしのていおうへんを おかいあげいただき まことに ありがとうございます". Without the buttons the travel menu came.

### The menu in the poker games

Bank 9 $8DB7, the same routine as in [Casino Kid](../../usa/a-e/casino-kid.md) (USA; there bank 4 $899B): Start (5) counts only while `$A9` is not 0 ($8DF7). The line that you choose goes to `$0561` ($8559). After the last match `$0561` = 3 leads to $9739 (ending), anything else to $9681 (GAME OVER).

Seen in MesenCE (31 December 2026): name bytes 0C 1D 3D 0B 0F 1F FF written to `$0559` on the name screen, A + Start held on おわる: `$A9` = 1 and the house at night. After the talk Start opened the menu ($8DFB). Down and Right, A: the emperor said つよくなったね. こんぴゅーたのかち: $9681 ran, GAME OVER.
