# Bonk's Adventure (U)

Bonk's Adventure (USA).nes

- MD5: 153ec6c74d3e3497f573937a051f76a0
- SHA1: 53fc27361a7994b2abde7382f38297d04318cabc
- SHA256: 2f10f75ac5ea2a660e95ce24f5a0de50acc652794ded9623204589edbf04af1f

## Secrets

### Stage select and sound test

1. Wait on the title screen until its animation has finished.
2. Hold **A + B + Select + Down + Left** on controller 1.
3. Press **Start** while you hold them. If Start comes too early, the game simply begins.
4. A menu with ROUND R1-1S opens.

**Stage select:**

- **Left**: next stage, **Right**: previous stage
- **Up**: start there
- **Select**: go to the sound test

The list also has bonus stages, the two endings, the opening and the names of the makers.

**Sound test:**

- **A**: next number, **B**: previous number
- **Start**: play
- **Select**: back to the stage select

Confirmed: tried in the emulator.

## Technical details

Mapper 4, PRG 256K, CHR 128K. NMI $C19A, RESET $FFC0 (-> $C020), IRQ $C281.
(Bank numbers below are the 16K banks of our split.)

Status: **from code; the title screen code was run in MesenCE.**

### Pad routine

`$C38C`. Held `$35` (pad 1), `$36` (pad 2); new presses `$42` (pad 1 only).
The bits are reversed from most games:
A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: stage select and sound test

**On the title screen, hold A + B + Select + Down + Left, then press Start** (all six held
together on controller 1).

```
85EA  lda #0 / sta $52
85EE  lda $35 / cmp #$6F       ; exactly A+B+Select+Start+Down+Left
85F2  bne $85FB
85F4  lda #1 / sta $52         ; menu flag
85FB  lda $42 / and #$08       ; otherwise plain Start starts the game
...
809D  lda $52 / beq $80AA      ; bank 0: flag set?
80A1  jsr $836F / jsr $871D    ; yes: show and run the menu
```

- The match is exact, so Up and Right must not be held.
- Press Start last: if Start arrives before the others, the game simply starts.
- The check runs only in the final title loop, after the title animation has finished. That loop
  lasts 512 passes, then the demo begins. Holding the buttons through the animation should work,
  because the test uses held buttons.

#### Stage select (`$871D`)

| Button | Action |
|---|---|
| Left | next entry |
| Right | previous entry |
| Up | start at the entry shown |
| Select | go to the sound test |

Each of these must be a new press on its own. There are 59 entries (`$0459` = 0-$3A, names at
`$83DD`): the rooms of rounds 1 to 5, then `BONUS-00S` to `BONUS-02S`, `KAIFUKU` (Japanese for
"recovery"), `ENDING1`, `ENDING2`, `OPENING`, `CONTINUE`, `START`, `STAFF` and `ROUND`.

#### Sound test (`$8768`)

| Button | Action |
|---|---|
| A | next number (hold to repeat) |
| B | previous number (hold to repeat) |
| Start | play |
| Select | back to the stage select |

60 sounds (0-$3B).

Seen in MesenCE: the menu opens with ROUND R1-1S and 00. Ten presses of Left show R2-4S, and Up begins there. Select adds the sound number.

### Other button checks

| Where | Buttons | Purpose |
|---|---|---|
| bank 6 $80F9 | Start; Select/Up/Down | player menu: accept; move |
| bank 6 $8256 | Start | leave pause screen |
| bank 0 $8C94 | Start | leave the demo |
| bank 0 $8CB1 | Start | pause |
| bank 1 $9B68 | Up | action at certain objects |

The other reads are ordinary movement, jump and attack. No password.

### Reset

`$C020` adds up page 3 into `$38` as a random seed, then clears all RAM. No signature, no press
counter, so no Reset trick.
