# Seicross (U)

Seicross (USA).nes

- MD5: 3c89cfeea418f970867f509f7ed910ed
- SHA1: 761f7096ea440cd4aed81caebbc7df571909b38e
- SHA256: e756e1654324f4b19e1ca22c712a40f481c848401af1b4288076015a25f5adf4

## Secrets

### Continue

On the title screen hold **A** and press **Start**. You go on in the last stage that you reached.

Not tried yet: this comes from reading the game's code.

### Invincible

You need two controllers. The title screen must have been there for a moment.

1. On **controller 2** hold exactly **A + B + Left**, and keep holding.
2. On controller 1 press **Up** twice and **Down** twice.
3. Let go and press **Start**. You cannot crash any more. This stays until you switch the console off.

Confirmed: tried in the emulator.

### Choose the stage

1. Hold **A + B + Left** on **controller 2** in the same way.
2. On controller 1 press **B** to raise the stage; **A** changes a second setting. The screen shows nothing.
3. Let go and press **Start**.

Confirmed: tried in the emulator.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $8858, RESET $8000, IRQ $FD0E.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$AA`/`$AC` held, `$0650` previous. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

Continue: $89FE. Controller 2: $8A19 `lda $AC; cmp #$43`. Invincible: $9A1C. With controller 2 held, B on controller 1 steps `$063D` (0 to 2), A changes `$063C` and bit 6 of `$063F`, Up adds 1 and Down adds $10 to `$0501`. When `$0501` is $22, the crash flag is cleared in every frame. `$0500` = 1 means "go on".

Seen in MesenCE: `$0501` = $22 and 30 seconds of riding without losing a bike; `$063D` changed and another stage began.
