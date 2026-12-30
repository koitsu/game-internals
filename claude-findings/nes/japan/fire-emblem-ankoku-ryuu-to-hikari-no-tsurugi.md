# Fire Emblem - Ankoku Ryuu to Hikari no Tsurugi (J)

Fire Emblem - Ankoku Ryuu to Hikari no Tsurugi (Japan).nes

- MD5: dcf3887d32bec83a5c0a85c314579c56
- SHA1: dbb7c47ae41fb1a2ad1c7188946233027dc9e29f
- SHA256: 2a58a10be334f9cc0be0c678b6c1082b0a936de20dc39f528c46d32f3a6a3376

## Secrets

### Sound test

1. Finish a chapter and save. The game then asks a question (probably if you want to go on playing). Choose the **second answer**.
2. The game shows its last message and then waits for you to switch off. Do not switch off.
3. Press **Up, Down, Left, Right, Up, A** on controller 1. The page SOUND TEST MODE opens.
4. **Up** and **Down** choose a number from 0 to 80, **A** plays it, **B** stops.

Two more things are hidden on this page:

- **Start** shows fights between soldiers, one after the other, and then the game starts again from the beginning.
- **Select** shows the text of the ending, "A long long war is over". After that only Reset helps.

Confirmed: the code, the page, the fights and the ending were seen in the emulator. (The step where the game waits was started by hand. That you get there with the second answer after saving is from the code only.)

### Leftovers that cannot be used

The program still has a page to choose any of the 25 chapters, and another code (Up, Down, Right, Left, Left, Right, Select, Up) for a page that deletes the saves. Nothing in the finished game leads to them.

Confirmed: the chapter page was opened in the emulator by a change in memory. The other code was only read, not tried.

## Technical details

Mapper 10, 16x16K PRG, 16x8K CHR. NMI $C163, RESET $C075, IRQ $C075.

Status: **from code; the sound test was run in MesenCE.**

Pad routine: the controllers are read at bank 15 $C2E5. new `$14`, held `$18`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret 1: sound test

(It was first read as belonging to the ending. That was wrong, see the end.) Press **Up, Down, Left, Right, Up, A** (bank 11 $9BA9, table $9BC9).
A **sound test** opens: Up and Down choose a number from 0 to 80, **A** plays it, **B** stops, Start and Select lead on ($9C17).

### Secret 2: a second code whose place I did not find

There is another code in bank 6 $B9F1: **Up, Down, Right, Left, Left, Right, Select, Up** (table $BA17). It sets `$25` = 5 and `$05EE` = 1: the page that erases the saves (bank 11 $B369).
I found no place in the program that calls this routine, so it may be unused.

### Read again in the code (26 December 2026)

The routine at bank 6 $B9F1 has no caller, and its address does not stand in any table. It is unused, there is nothing to test.

The loop that reads the six presses is $9BA0/$9BA9.

### Where the sound test is (26 December 2026)

The check $9BA0 is step 10 of bank 11 function 5 ($995F, step in `$05EE`, table $9965). Its only caller is bank 6 $B7CB, state `$24` = $0E with `$84` = 4: the save after a chapter. Answer 2 to the question ($9B35) gives steps 8 (message), 9 (wait for the text) and 10 (waits for ever, the code is read here). Steps 11 and 12 are the sound test. The real ending is bank 6 $B752, bank 15 $F2B4, bank 4 $9EC6 and has no such check.

- `$775B` counts the right presses. The number is in `$775C`; A writes to `$06F0`.
- Start: step 13, bank 7 $AA2B, fights (`$7731`, `$7732`), then $C075 (reset).
- Select: steps 14 and 15 ($9CF0, $9D0C), the ending routine $9EC6.
- Unused chapter select: bank 13 $B04F, state 9 in `$057A`. Up or Right next chapter, Down or Left the one before (`$7674`, 1 to 25), A or Start plays it. Nothing writes 9.

Seen in MesenCE: `$775B` = 0, `$D1` = 0, `$84` = 4, `$05EE` = $0A, `$24` = $0E set by hand during the talk of chapter 1. After the six presses `$05EE` was $0C and SOUND TEST MODE, SOUND NO 0 stood on the screen; three times Up gave 3. With B in place of the last A nothing opened. Started from the title in the same way, Start gave the fights (`$05EE` = $0D) and Select the ending text ($0F). `$057A` = 9 on the title: three times Right made `$7674` 4, and Start left the title.
