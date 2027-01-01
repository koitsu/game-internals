# The versions of Koei's engine

Part of [README.md](README.md). This page says which version of the engine each game has, and what changed between them.

There is no version number in the ROMs. The numbers below are ours. The engine is made of parts that changed at different times, so each part has its own number.

**How sure is this?**

- The parts were compared in the code of all 27 ROM images, with `koeiversions.py`.
- Three differences were also tried in MesenCE in all 27 images (1 January 2027, `koeiversions.py test`): the time of a multiplication, the wait at Reset, and the check of the script stack. All 27 do what the table says.
- The **order** of the versions is a conclusion, not a fact from the ROMs. See [In which order?](#in-which-order)

## The table

| Game | Interpreter | System code | Music program | Stack check | Waits at Reset |
|---|---|---|---|---|---|
| Zenkoku Ban (J), Nobunaga's Ambition (U) | 1 | 1 (group A) | 0 | no | no |
| Genghis Khan (J and U), Sangokushi (J), Romance of the Three Kingdoms (U) | 1 | 2 (group B) | 1 | no | no |
| Famicom Top Management (J) | 1 | 3 (group C) | 2 | no | no |
| Sangokushi II (J), Suikoden (J), Ishin no Arashi (J) | 2 | 4 (group D) | 2 | yes | no |
| Sengoku Gunyuuden (J) | 2 | 4 (group D) | 2 | **there, but not used** | no |
| Nobunaga's Ambition II (U) | 2 | 4 (group D) | 2 | **there, but not used** | yes |
| Bandit Kings (U) | 2 | 4 (group D) | 2 | yes | yes |
| Romance of the Three Kingdoms II (U) | 2 | 4 (group D) | 3a | yes | yes |
| L'Empereur (J and U), Daikoukai Jidai (J), Uncharted Waters (U) | 2 | 5 (group E') | 3 | yes | yes |
| Royal Blood (J), Gemfire (U), Bushou Fuuun Roku (J), Genchou Hishi (J) | 2 | 6 (group E) | 3 | yes | yes |

The groups are those of [README-system.md](README-system.md). The Rev 1 images have the same versions as the first ones. Interpreter 1 is in all MMC1 games and interpreter 2 in all MMC5 games.

## The interpreter: two versions

The program that runs the scripts is the same in all games, except for one instruction.

- **Version 1** multiplies 16 bit numbers (`$B5`) with a loop of 16 turns. 1234 x 5678 (hexadecimal) took 635 cycles.
- **Version 2** uses the multiplier of the MMC5 (`$5205`, `$5206`). The same took 82 cycles, about 8 times less. The answer is the same.

In Zenkoku Ban (Rev 1) and Nobunaga's Ambition the loop took 650 and 661 cycles. The code is the same, but it lies across a page border, and there the 6502 needs one cycle more for a jump.

So the mistakes of the interpreter, which [README-script.md](README-script.md) lists, were never corrected: they are in all 27 images.

## The system code: six versions

How much of the 6502 code is the same (runs of 8 instructions, addresses left out, from `koeiversions.py shared system`):

- Inside one version: 94-95% (1), 81-98% (2), 78-100% (4), 90-100% (5), 99-100% (6).
- 1 and 2 have 52-61% in common, 5 and 6 65-74%, 4 and 5 24-36%, 4 and 6 21-28%.
- **3 (Top Management) is the step between the old and the new games.** It has an MMC1 and nearly the same list of functions as 2, but only 3% of the code of 1 and 2. About 20% of its code is in 4, and its music program is that of 4.
- 1 and 2 have almost nothing in common with 4, 5 and 6 (1-2%). The code was written anew there; the jobs stayed.

What changed inside the versions:

| Between | Change |
|---|---|
| Genghis Khan (J) and Sangokushi | two numbers (the bank of the music program); the rest of what we compared is the same code |
| Genghis Khan (J) and (U) | (U) has a blinking picture of 16 sprites (functions 30 to 32) |
| Suikoden and Ishin no Arashi | nothing: the same code, 100% |
| Suikoden and Bandit Kings | another way to copy between picture memory and work memory; the wait at Reset |
| Suikoden and Sengoku Gunyuuden | the NMI no longer calls the stack check, and it sets the colours at another moment |
| Sengoku Gunyuuden and Nobunaga's Ambition II | the wait at Reset; the sound effects of function 30 use the console's own two pulse waves and no longer the two of the MMC5 |
| Sangokushi II and Three Kingdoms II | the wait at Reset, which also empties the work memory; function 30 is a new one that plays an effect with the music program |
| L'Empereur (J) and (U) | "repeat" (function 22) only works while music plays. Three Kingdoms II has the same change (function 27) |
| L'Empereur and Daikoukai Jidai | seven routines, mostly for scrolling and the screen that is shown |
| Royal Blood, Bushou Fuuun Roku, Genchou Hishi | nothing: the same code, 100% |
| Royal Blood and Gemfire | nothing but one byte at the start |

**The wait at Reset.** Eleven of the 22 games first wait for 15 pictures. In MesenCE their first script begins after 15 pictures, in the others after 2 or 3. All American MMC5 games have it. Of the Japanese ones only versions 5 and 6 have it.

**The stack check.** It stops the game with the word OVERFLOW if the script stack sinks too low (see [README-6502.md](README-6502.md#overflow-e)). We put the stack at `$01F0` in every game: 15 images with the check stopped with the word, and the 12 others went on. In Sengoku Gunyuuden (both versions) and Nobunaga's Ambition II the check and the word are in the ROM, but nothing calls them.

## The music program: four versions

| Version | Where | Games |
|---|---|---|
| 0 | not in a bank of its own | Zenkoku Ban, Nobunaga's Ambition |
| 1 | bank $0E or $0D; the same code in all | Genghis Khan (J and U), Sangokushi, Romance of the Three Kingdoms |
| 2 | bank $0E in Top Management, $9C in the others; 98-100% the same | Top Management and version 4 of the system code, except Three Kingdoms II |
| 3 | bank $9B or $BB; 93-100% the same | versions 5 and 6 of the system code |

Version 3 is version 2 with a part for sound effects in front: an effect can play on two tracks while the music goes on. About 79% of version 2 is in version 3; nothing of version 1 is in version 2.

Three Kingdoms II (3a) has a form of its own, close to 3: 83-86% of it is in 3, and it keeps its variables in other memory. `koeimusic.py` only reads songs of version 2 in the MMC5 games.

## The script library

The shared script routines are much less the same than the 6502 code. Each game has 47 to 110 of them in its last two banks. Two versions of one game (J and U) have 44 to 82 of them in common. Other games have far fewer, with addresses and large numbers left out (`koeiversions.py shared library`):

- Bushou Fuuun Roku and Genchou Hishi 17; Suikoden and Royal Blood 15; Sengoku Gunyuuden and Ishin no Arashi 14.
- Royal Blood and Genghis Khan (J) 10; Royal Blood and Bushou Fuuun Roku 10; Sangokushi II and Sengoku Gunyuuden 10.
- Zenkoku Ban and Sangokushi 8; Top Management and Sangokushi 7.

So there was no fixed library that came with the engine. Each game seems to have started from the scripts of another one and changed them. The names that stayed are in [README-library.md](README-library.md).

## In which order?

What the ROMs say themselves:

- Years next to KOEI, in texts: 1989 in Bandit Kings; 1990 in Suikoden, Sangokushi II and Ishin no Arashi. The other games have none that we found. A year can be that of the first version on a computer: Suikoden says 1990 and its American version 1989.
- Names at the end of the ROM: NOBUNAGA10, NOBU-NES10, AOKI10, GENGHIS-NES10, SANGOKUSI10, ROMANCE-NES10, TOP10, SUKODEN10 (so spelled), BANDIT KINGS30, ROYAL BLOOD. In the other games the place is empty or has no readable name.
- **Gemfire, Bushou Fuuun Roku and Genchou Hishi also have the name ROYAL BLOOD there.** For Gemfire that is no surprise, it is the same game. The two others are different games. They probably took over the code of Royal Blood with its name, and are later.
- Functions 16 and 17 are left over in version 4 from versions with scrolling step by step, and do nothing there. In version 5 the function for a 6502 program in every picture (26) leaves its order, but nothing runs it; in version 6 it works.

What we conclude:

- **Likely:** MMC1 games before MMC5 games; 3 between 2 and 4; 5 and 6 after 4. Each step keeps part of the one before and adds something.
- **Likely:** Three Kingdoms II is the newest game of version 4. It has the music program and the "repeat" change of the later games.
- **Not known:** whether 1 is older than 2. The ROMs do not show it.
- **Not known:** whether 5 is older than 6. The code of 5 is nearer to 4 (24-36% against 21-28%), which speaks for 5 first; the left-over order of function 26 speaks for 6 first.
- **Not known:** whether the stack check was taken out in Sengoku Gunyuuden, or was not yet in use there.
