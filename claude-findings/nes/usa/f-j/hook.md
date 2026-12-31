# Hook (U)

Hook (USA).nes

- MD5: f625b7ceeaa2ddbc3015fc4df57cde5f
- SHA1: 2eaac08f5cf4636e66b5066003bc76074babe8b1
- SHA256: 795fe7cb519d802b7537abaa887401bc3839d3ce54a2e950a6f81468c5bd84ef

## Secrets

### Free choice of stage

1. On the title screen press **Right, Up, Up, Down, Down, Right, Left, Up**. A sound plays.
2. On the map you can now enter every place, open or not. (Hold **B** there to get the usual rule back.)
3. During a stage **Select** ends it.
4. On the title screen **Select** now shows the text of the ending at once.

Confirmed in the emulator. (The place on the map was set there by hand.)

It is the same as in the [Japanese version](../../japan/f-j/hook.md).

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E09B, RESET $FF64, IRQ $E106.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C265. new `$11`, held `$16`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: free choice of stage

On the title screen press **Right, Up, Up, Down, Down, Right, Left, Up** (bank 0 $96BF, table $96EB). A sound plays and `$0328` = 1. Then:

- on the map you can enter **every place**, open or not ($8264, $82E3; hold B there to get the usual check back),
- **Select** during a stage ends it ($9485 puts $FF into `$0483`).

The same as in the [Japanese version](../../japan/f-j/hook.md).

Seen in MesenCE (26 December 2026): after the code Select ended the first stage (Pirate Forest) and the map came back; the same place could be entered again. Select on the title screen showed the ending text at once; without the code Select does nothing there.

Seen in MesenCE (26 December 2026): place 4 on the map and the direction to place 5 were set by hand (`$0361` = 4, `$0477` = 1). Without the code the game refused ("RUFIO WILL NOT SEE YOU ... UNTIL YOU BRING HIM THE ONLY CLOCK", `$0483` = $80). With the code the stage began (`$0483` = 6).
