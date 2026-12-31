# Touchdown Fever (U)

Touchdown Fever (USA).nes

- MD5: 442be372ac0a20f221d369bf84aa571b
- SHA1: ddfb5ea5e0acc3b017f109ab162ce18a3704c208
- SHA256: 2028778f61031f6ffccf2f8ea2ea1bb205cab166a34bfcdcc86c507609370970

## Secrets

### Sound test after the ending

1. Win the championship and watch the whole ending with the names of the makers.
2. When the last page has come and nothing moves any more, press on controller 1: **Up, Down, A, B, Left, Right, B, A, Select, Start**.
3. In the sound test **Up** and **Down** choose a number, **A** plays it, **B** stops it.

The game waits for the code as long as you like. After a mistake enter it again.

The [Japanese version](../../japan/a-e/american-football-touchdown-fever.md) has the same code.

Confirmed: tried in the emulator. (The end of the ending was set there by hand.)

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $C047, RESET $C000, IRQ $C044.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $C0DE. new `$24`/`$25`, held `$22`/`$23`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test

After the staff roll of the ending press **Up, Down, A, B, Left, Right, B, A, Select, Start** (bank 5 $8365, table $88CC). You get a **sound test**: **A** plays a number, **B** stops it.
It is the same code as in the [Japanese version](../../japan/a-e/american-football-touchdown-fever.md).

Seen in MesenCE (26 December 2026): the code is not read in the opening but after the staff roll of the ending, as in the Japanese version. Bank 5 $8000 is the same sequence (state `$0786`, step `$0787`); step $0B of state 3 is $8365. `$077E` = 2 is set after the last match (bank 6 $AE5F). On the title the ten buttons did nothing. The last page was then set by hand during a match (`$077E` = 2, `$077D` = 0, `$0786` = 3, `$0787` = $0B, `$0772` = $80, `$28` = $10), so the picture of the field stayed on the screen. The ten buttons gave `$0787` = $0C, and each Up raised `$078D` (1, 2). With B instead of A as the eighth button nothing changed. The real last page and the sounds were not seen.
