# Meikyuu-jima (J)

Meikyuu-jima (Japan).nes

- MD5: a541f2ff8de42d4336351d06246514ef
- SHA1: 43959be16a89c4605dfa7b4148758c734d54ad0a
- SHA256: 2ff67e227ba6f0f38446d5286ac5b0b9cc475fe01575c311de42c3bf63c3d35d

## Secrets

### Sound collection

A screen called SOUND COLLECTION, where you can play the game's music.

1. On controller 2, hold **A + B**.
2. Keep holding and switch the console on, or press **Reset**. Hold until the screen appears.

In the sound collection use controller 1: **A** raises the number, **B** lowers it, any **direction** plays it. To leave, press **Reset**.

Confirmed: tried in the emulator.

### Hidden bonus fields with vegetables

1. Switch the game on and hold **A on controller 2** while the title is built up. Do not skip it with Start. Let go when START and PASSWORD are there. A sound tells you that it worked.
2. Start a game. In three rooms of the game, wait about **20 seconds** after you land. A hole opens for about 10 seconds. The three rooms are one on the first island, one on the second, and the **first room of the fourth island** (the toy land). In that room the hole is near the top, in the middle.
3. Stand on the hole. You come to a hidden field where vegetables grow. Collect them. After about 20 seconds you leave it.

Without the code the hole comes only when the last digit of your score is right for the round.

Confirmed: tried in the emulator on the fourth island. The two other rooms come from reading the game's code.

## Technical details

Mapper 32, 8x16K PRG, 16x8K CHR. NMI $C190, RESET $FFD0, IRQ $FFD0.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Tests in MesenCE are noted below.

Pad routine: not found by the scan.

### Buttons, read by hand

Correction: the scan did not find the pad routine. It is at bank 7 $C931 and $C98D. It writes three bytes for each controller: controller 1 `$86` (new presses and repeat), `$87` (held), `$88` (which buttons repeat); controller 2 `$89`, `$8A`, `$8B`. A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound collection

The start-up code jumps to bank 3 $8000 (`jmp $8000` at bank 7 $D959). It sets `$8B` = $FF, so that all buttons of controller 2 repeat, waits 3 frames and does `bit $89; bpl; bvc`: with A and B of controller 2 it jumps to $8121, else to the normal start $8082.

$8121 draws three lines (letters +$C9): "MEIQJIMA", "SOUND COLLECTION", "NUMBER". Loop at $8187: B lowers `$010A`, A raises it, any direction plays it.

A test loop at $8034 (controller 2 Up and B, controller 1 Select and Start) is a leftover: nothing leads to $8019 to $8081 from outside.

### Secret: A on controller 2

Bank 3 $A360: `bit $89; bpl`: with A of controller 2, `$010F` gets bit 10 and sound 4 is played. The choice that follows ($A3BE) ends by itself after a while. Bit 10 is used at bank 2 $BC7B: without it, the last digit of the counter at `$B3` must be equal to the last digit of `$010C` + 1; with it, this check is skipped and treated as right. The bit is cleared at $A2BB. Not read further.

### Result: not checked

The scan did not find where this game keeps the buttons, so nothing can be said about secret codes. The code has to be read by hand.

Seen in MesenCE (26 December 2026): MEIQJIMA SOUND COLLECTION NUMBER 00 opened. The buttons were held through a Reset.

### Read again: the hidden hole

- The choice at bank 3 $A3BE is the title menu. A of controller 2 is read at $A35E just before the menu is written.
- Bank 2 $BC7B runs when the player lands. With bit 10 (hex) of `$010F`, or with the right last digit of the score, object $47 is put into `$0450`. It waits (`$045A`, bank 1 $A020), then takes the place from the table $A6D9 by the room number `$0119`: only rooms 07, 0E and 16 have one. The bonus field is object $32 ($A2EB).
- Room 07 is cell 1E (`$0101`) of island 1, room 0E cell 14 of island 2, room 16 cell 35 of island 4 (`$010A` = 3).

Seen in MesenCE (26 December 2026): A of controller 2 held until the menu: `$010F` = 10 (without: 00). Game started on island 4 (PRG $C1D8 = 3), B to land: `$0450` = $47, after about 1200 frames the hole at the top (`$045D` = 2). The enemies were taken out and the player was put on the hole by hand: `$0450` = $32 and a field with growing vegetables; afterwards the player flew on with the balloon. Without the code `$0450` stayed 06.
