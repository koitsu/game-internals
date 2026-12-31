# Air Fortress (J)

Air Fortress (Japan).nes

- MD5: d53c72a4e4277d13b9d5ac601154fefe
- SHA1: b7defa0e48d4890d088e248d3ae8a2b834b2c548
- SHA256: 3411f8e6f170c734b0bfe8517d73512d3d9a762aae39efafc1cb3ebee771b6a0

## Secrets

### Start in the second quest

Three secret passwords, one after the other, open the harder second quest at once. You need not finish the game.

1. On the title screen choose **CONTINUE** with **Select** and press **Start**.
2. Enter the password **GYUW** and press **Start**. **Up** and **Down** change a letter, **Left** and **Right** move.
3. The game seems to refuse it. Enter **AGOG** and press **Start**. It is refused too.
4. Enter **OOON** (three times the letter O) and press **Start**. The second quest begins.

After this the game also starts in the second quest when you press **Reset**. Switching the power off takes this away again.

A wrong password in between means that you start again with GYUW.

Confirmed: tried in the emulator.

### Other secrets

No secret button code was found in the parts of the code that check the buttons. See also the [American version](../../usa/a-e/air-fortress.md).

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $D168, RESET $C000, IRQ $C08C.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $D724. held `$08`/`$09`, new `$0A`/`$0B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: the second quest stays after Reset

After the three passwords (see below) the game writes the word **URAMEN** (裏面, "the other side") into `$E5`-`$EA` (bank 0 $822A). If you then press **Reset**, the game finds the word
($C06E) and **starts in the second quest at once** (`$E3` = 1). After switching the power off it is gone.

### Result: no secret button codes

There is no table of buttons and no counter of correct presses. See also the [American version](../../usa/a-e/air-fortress.md).

Seen in MesenCE (26 December 2026): GYUW, AGOG and OOON were typed in as passwords. `$E4` went to 1, 2 and 3, $822A ran, `$E3` = 1 and the first fortress began. After Reset `$E3` was still 1. Nothing was set by hand. The difference to the first quest was not looked at.

This corrects the text about finishing the game. The passwords are compared at $81CD with ten entries of the list at $825C: I8TA, KA91, 6KAI, 8NYU, 2APP, OS85, SUGA (fortress 2 to 8) and then GYUW, AGOG, OOON. The last three count in `$E4` ($8212) and must come in this order; after the third the word URAMEN is written. In the second quest (`$E3` = 1) the list at $8284 is used: 11NA, 8AJI, TOBI, NDA4, MA1K, DOMO, 7NDE. $822A is the only place that writes the word. What happens after the ending was not looked at.
