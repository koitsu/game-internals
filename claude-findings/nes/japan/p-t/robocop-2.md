# RoboCop 2 (J)

RoboCop 2 (Japan).nes

- MD5: 8164ba64125570ff4d5539f37a49eff1
- SHA1: a400edf8392cb8b56d5a6c5bf0710314069fcee4
- SHA256: b8880fef90f4c1c9c198fa5cc04f42f41d018d220c8801d506d8c0bd5f706669

## Secrets

### Level select

You need two controllers.

1. On the title screen hold **Up + Right** on controller 1 and exactly **Down + Left** on **controller 2**.
2. Press **B** on controller 1 once for each level that you want to skip. A sound plays every time. **A** goes back to the first level.
3. Let go. The arrow has moved; bring it to **CONTINUE**. (START would begin at the first level.)
4. Press **Start**.

Not tried yet: this comes from reading the game's code. It works in the American version.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $FE4B, RESET $FF64, IRQ $FE76.

Status: **from code.** Nothing was run.

Buttons: `$44`/`$46` held, `$45`/`$47` new. Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Code

$EB08: `$44` and #$09, `$46` = $06; B raises the level `$59` (0 to 13, then 0 again), A sets it to 0.
