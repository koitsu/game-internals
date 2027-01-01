# Lagrange Point (J)

Lagrange Point (Japan).nes

- MD5: 363594c901eedb0ba16be97ea193f41f
- SHA1: 750b7ea5b31a303f9bea37f4e4749958e48e675a
- SHA256: 843cfa8d691879dee4436dd57494bdc0e583fa93f79a806a1891042a91ed69c1

## Secrets

### Other special abilities for each character

The menu のうりょく (abilities) shows up to four special abilities for each character. When you get a thing that teaches a new ability, the game works out again who can use which. If you hold a combination on two controllers at that moment, it uses a different set for every character. Most characters get abilities that they cannot normally use, and some lose others.

1. On controller 1 hold **A** and **Select**. On controller 2 hold **A** and **B**.
2. Keep holding them, and no other button, while you get the new thing.

Example, when everything has been learned: ジン normally has HPかいふく2, はげまし, げんわく and かなしばり. With the buttons the list is HPかいふく4, はげまし, かそく and しっかり1. All ten characters are in the table under the technical details.

The next time you get such a thing without the buttons, the normal sets come back.

Partly confirmed: in the emulator the two sets came out as described, but the part of the game that makes them was started by hand. Getting such a thing in the normal game was not tried.

## Technical details

Mapper 85, 32x16K PRG, no CHR ROM. NMI $EA19, RESET $E92D, IRQ $E2AA.

Status: **read in the code; the routine was run in MesenCE, started by hand.**

Pad routine: the controllers are read at bank 31 $F1CF. Buttons in `$FC`, `$F4`, `$01`, `$42`, `$035A`, `$00`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

`$F4` holds the buttons of controller 1 and `$F5` those of controller 2.

- Bank 27 $8511 calls bank 18 $9D9E after the player gets item `$9C` or higher. It sets the bit for that item in the list at `$6080`.
- Bank 18 $9DC9 then fills ten lists, one per character, at `$60C7`, `$60F2`, `$611D` and so on. It combines the owned bits with a table at $9F21, 6 bytes per character.
- $9DE4: if `$F4` = `$A0` (A+Select) and `$F5` = `$C0` (A+B), the table pointer is moved 3 bytes on, so every character gets the second half of their row.
- $9E28 / $9EA6 use 24 bits, in groups 0-4, 5-7, 8-10, 20-22 and the others one by one, and take the highest owned one of each group. The number is the number of the item minus `$9C`.
- The names, by number: 0 HPかいふく1, 1 HPかいふく2, 2 HPかいふく3, 3 HPかいふく4, 4 HPかいふく5, 5 ロボかいふく1, 6 ロボかいふく2, 7 ロボかいふく3, 8 BPでんそう1, 9 BPでんそう2, 10 BPでんそう3, 11 はげまし, 12 げんわく, 13 かなしばり, 14 なえるん, 15 まもれな, 16 もたつき, 17 かそく, 18 きめまさ, 19 やられな, 20 しっかり1, 21 しっかり2, 22 しっかり3, 23 ロボしゅうり. They were read from the screen, with the numbers written to `$60C7` by hand.

With everything learned, the lists are (computed from the table; the second list is with the buttons; character 0 is ジン, who starts the game):

| Character | Normal | With the buttons |
|---|---|---|
| 0 | HPかいふく2, はげまし, げんわく, かなしばり | HPかいふく4, はげまし, かそく, しっかり1 |
| 1 | HPかいふく1, もたつき | HPかいふく1, ロボかいふく1, かなしばり, もたつき |
| 2 | かそく, しっかり1 | HPかいふく1, はげまし, げんわく, しっかり1 |
| 3 | きめまさ, しっかり2 | HPかいふく1, もたつき, きめまさ, しっかり2 |
| 4 | HPかいふく4, しっかり3 | HPかいふく4, ロボかいふく2, しっかり3, ロボしゅうり |
| 5 | HPかいふく3, げんわく, なえるん, ロボしゅうり | HPかいふく3, げんわく, なえるん, ロボしゅうり |
| 6 | ロボかいふく3, はげまし, かなしばり, やられな | ロボかいふく3, はげまし, かなしばり, やられな |
| 7 | none | HPかいふく4, はげまし, ロボしゅうり |
| 8 | HPかいふく5, BPでんそう3 | HPかいふく5, BPでんそう3, まもれな, ロボしゅうり |
| 9 | HPかいふく5, まもれな | HPかいふく5, BPでんそう2, まもれな, しっかり3 |


Seen in MesenCE (31 December 2026): the bank call at bank 31 $EE97 was changed in memory for a moment so that it went to $9D9E, with `$42` = $9C and `$6080` to `$6082` = FF. `$F4` = A0 and `$F5` = C0 (both controllers held): $9DF0 ran, ジン got 3, 11, 17, 20 and character 1 got 0, 5, 13, 16. Only A + Select on controller 1 (`$F5` = 00): $9DF0 did not run, ジン got 1, 11, 12, 13 and character 1 got 0, 16.
