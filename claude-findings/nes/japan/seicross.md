# Seicross (J)

Seicross (Japan) (Rev 1).nes

- MD5: 12931641fb0794346dce71c95777a86b
- SHA1: 11ac6aa4ad7102dbe626514c8693abfe3880925f
- SHA256: e53bac33367762e66447d0736a32b5466957f20b4fcb4838251be16163feb348

Seicross (Japan).nes

- MD5: 4948f589ed732efbbe783a4953caa798
- SHA1: cd16b9ed1324352f43b6534e9c9cb67c87d996b2
- SHA256: b2d274fa404b85673712cde0ea717810ede2e3177ad612ff5213a5733b3fcb4f

## Secrets

### Continue

On the title screen hold **A** and press **Start**. You go on in the last stage that you reached.

Not tried yet: this comes from reading the game's code.

### Invincible

You need two controllers. The title screen must have been there for a moment.

1. On **controller 2** hold exactly **A + B + Left**, and keep holding.
2. On controller 1 press **Up** twice and **Down** twice.
3. Let go and press **Start**. You cannot crash any more. This stays until you switch the console off.

Not tried yet: this comes from reading the game's code. It works in the American version.

### Choose the stage

1. Hold **A + B + Left** on **controller 2** in the same way.
2. On controller 1 press **B** to raise the stage; **A** changes a second setting. The screen shows nothing.
3. Let go and press **Start**.

Not tried yet: this comes from reading the game's code. It works in the American version.

## Technical details

Mapper 185, 2x16K PRG, 1x8K CHR. NMI $8851, RESET $8000, IRQ $FCF8.

Status: **from code.** Nothing was run.

Buttons: `$AA`/`$AC` held, `$0650` previous. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Continue: $89EF (Rev 1). Controller 2: $8A03 (Rev 1) or $8A04 (first release). Invincible: $9A06 (Rev 1). With controller 2 held, B on controller 1 steps `$063D` (0 to 2), A changes `$063C` and bit 6 of `$063F`, Up adds 1 and Down adds $10 to `$0501`. When `$0501` is $22, the crash flag is cleared in every frame. `$0500` = 1 means "go on".
