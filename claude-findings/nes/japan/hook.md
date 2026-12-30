# Hook (J)

Hook (Japan).nes

- MD5: 9354703e1ff7b40c306fb6c2743b0ecd
- SHA1: bd4b5ac91b7e1f5e0a766fafb9244cda37cea790
- SHA256: 32e62add9555dcb9a0cd866ed2087930ba542963b17f75e4f9007c05d5d5de2d

## Secrets

### Enter every stage, and skip stages

1. On the title screen press **Right, Up, Up, Down, Down, Right, Left, Up**. A sound plays.
2. On the map you can now enter every place, open or not. (Hold **B** there to get the normal rules back.)
3. During a stage, **Select** ends it.
4. On the title screen **Select** now shows the text of the ending at once.

Confirmed in the emulator. (The closed place was tried in the American version, which has the same code.)

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $E118, RESET $FF64, IRQ $E183.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C2E2. new `$11`, held `$16`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: free choice of stage

On the title screen press **Right, Up, Up, Down, Down, Right, Left, Up** (bank 0 $96A2, table $96CE). A sound plays and `$0328` = 1. Then:

- on the map you can enter **every place**, open or not ($8251, $82D0; hold B there to get the usual check back),
- **Select** during a stage ends it ($9468 puts $FF into `$0483`).

Seen in MesenCE (26 December 2026): after the code Select ended the first stage (Pirate Forest) and the map came back; the same place could be entered again. Select on the title screen showed the ending text at once; without the code Select does nothing there.

Seen in MesenCE (26 December 2026): in the American version a closed place was refused without the code and opened with it. It was not repeated here.
