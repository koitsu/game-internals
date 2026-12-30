# Knight Rider (J)

Knight Rider (Japan).nes

- MD5: f0b9f84d86a5a4e3bbeb1c6e9b6fcecf
- SHA1: fb275d4f0a07ec54151acfe061249a526625b0cb
- SHA256: be10b880fe3a6ff412e8b15822798fbd15c42da2a5689c12b9e1d41462a81c41

## Secrets

### Skip the stage (in the pause)

1. While you drive, press **Start** to pause.
2. Hold **A + B + Up + Left** and press **Select**.
3. Let go of everything and press **Start** to go on.

The road is over at once and the big truck, the boss of the stage, comes. You still have to beat it.

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 4x16K PRG, 16x8K CHR. NMI $D348, RESET $C6EC, IRQ $FEFE.

Status: **from code, not yet run.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 3 $F67B. Buttons in `$049C`, `$049B`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Stage skip

While you drive, hold **A, B, Up and Left** and press **Select** as well (held buttons `$049B` = $EA, new press Select): bank 2 $97DD sets `$0485` to 0, which ends the stage.

The American version also has a secret password; that check was not found here.

### Other places with more than one button

- bank 2 $97DD: `lda 049B; cmp #EA; bne 97F0; lda 049C; and #20; beq 97F0; lda #00; sta 0485` (A + B + Select + Up + Left)

### Read again: the stage skip works only in the pause

The check at bank 2 $97DD is inside the loop that runs while the game is paused (Japanese version: loop at $97A8, entered from $95CF when Start is newly pressed while driving; the pause sets the lowest bit of `$04A0`). Pressing the buttons while the car drives does nothing. Held buttons `$049B` must be exactly $EA, Select must be new in `$049C`.

`$0485` = 0 is "no road left". Bank 3 $CAC9 (Japanese version) then ends the stage in the same way as at the end of the road: `$0649` = $12, and the stage number `$0498` goes up by 1. (`$2B` = 0 is the other way out: no shield left.)

To test: drive, Start, hold A + B + Up + Left, new Select, let go, Start: `$0485` = 0, then `$0498` one higher.

Seen in MesenCE (26 December 2026): first stage, buttons in the pause: `$0485` went from $FF to 0, and the truck came a few seconds after the pause. In the same drive without the buttons only normal cars came. The car did not fight in the test, so DM EMP. came; the next stage was not reached.
