# The Adventures of Dino Riki (U)

Adventures of Dino Riki (USA).nes

- MD5: ab9a7e2d685364d2f37f364c4d344e8d
- SHA1: 93168f957e1fd339ea812ec7f45049586e77a68d
- SHA256: 604aa61528e4b104a6dc8a63fface0fff696d21f899829c2f4fccb528efdf32f

## Secrets

### Continue after GAME OVER

You start again at the beginning of the stage you died in, with all your lives. Your score goes back to 0. You can do this as often as you like.

1. On the GAME OVER screen hold any **direction** on controller 1.
2. Press **Start**. Do not wait too long; the title comes back by itself.

Confirmed: tried in the emulator.

## Technical details

Mapper 3 (CNROM), PRG 2x16K. NMI $8093, RESET $8000.

Status: **from code; the continue was run in MesenCE.**

Pad routine $83BD: held `$05` (pad 1) / `$06` (pad 2). Presses are worked out separately in $AFF4.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: continue after GAME OVER

**On the GAME OVER screen, hold any direction on pad 1 and press Start.** You restart from the
beginning of the stage you died in, with a full set of lives. Your score goes back to 0.

- $AF53 draws GAME OVER and waits. $AF77 looks for a new Start press.
- On Start, $AF8C does `lda $05 / and #$0F`. If no direction is held it goes to the title ($AED4).
- With any direction held it returns to $8632, which clears the score ($874B), sets lives `$7D`=2
  (the starting value) and restarts from stage `$48`. If you died in the second half of a stage,
  $8616 steps back to its first half.
- Waiting too long without pressing Start also goes to the title. The GAME OVER text strings
  give no hint of the trick.
- There is no limit on the number of continues.

Seen in MesenCE: Left + Start goes on in the stage I had set by hand (`$48` = 4) with 2 spare lives. Start alone goes to the title.

### Reset

$8480 checks for `$41,$93` in `$86/$87`. If present, RAM is not cleared, so the last score survives
Reset and the title screen can still show the rank it earned ($AEED). A new game clears the score.
Nothing counts Reset presses.

### Other input checks

- $8DC5 ORs pad 2 into pad 1 for controlling Riki, so either pad works during play.
  Start and Select are read from pad 1 only.
- Title: Start begins the game; otherwise the demo runs. Start or Select ends the demo ($85DB).
- In play: Start pauses ($864A). No buttons are checked during pause except Start.
- `$48` (stage) is only set to 0, moved on, stepped back after a death, or chosen by the demo.
  There is no stage select.
