# Mad City (J)

Mad City (Japan).nes

- MD5: e745a7a261ad11ed47b232260dbd3186
- SHA1: 852cc8fa0f16c1945a706200486631f359648791
- SHA256: 9cd1e3cf7955771637ff2e5040fbca6dd8646fcfb1814d7dcc2b1b8de845de71

## Secrets

### A funny ending in Osaka dialect

1. Finish the game for the first time (not in a second round), and catch Annabelle in time (see below).
2. Hold exactly **Up + Select** when the ending begins, before the text comes. Keep them held until the text starts.

Billy asks「なあ きす して ええやろ」 ("Come on, a kiss is all right, isn't it?") and Annabelle ends with 「ええかげんに していや…やめてんか」 ("That's enough… stop it"). The American version does not have this.

Confirmed: tried in the emulator.

### The sad ending

1. In the last boss scene, let Annabelle fall: do not go to her.
2. After about 8 and a half seconds it is too late.

In the ending she asks why you did not catch her, and says goodbye. For the normal ending go and stand right beside her in time.

Confirmed: tried in the emulator. The last boss scene itself was not played: Annabelle was put into the first stage by hand.

## Technical details

Mapper 1, 8x16K PRG, 16x8K CHR. NMI $D9A5, RESET $FFF2, IRQ $DA49.

Status: **from code; tests in MesenCE are noted below.**

Pad routine: the controllers are read at bank 7 $E085. `$F5` new, `$F1` held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

This is the Japanese version of The Adventures of Bayou Billy.

### Secret: another text in the ending

**Hold exactly Up+Select during the ending** (bank 4 $A376).

Billy and Annabelle then talk in **Osaka dialect**, as a comedy version of the ending. In the normal ending he says「あなべる… すきだよ」 ("Annabelle… I love you"). Here he asks
「なあ きす して ええやろ」 ("Come on, a kiss is all right, isn't it?") and she ends with 「ええかげんに していや…やめてんか」 ("That's enough… stop it").
The American version does not have this check.

`$5C` becomes 1 and the ending uses the texts listed at $A6FF instead of $A6F7. It only works on the first round: from the second one on (`$07DE` = 2 or more) this
part is skipped.

There is also a **sad ending** ($A707). Annabelle asks why Billy did not catch her and says goodbye: 「さようなら びりー もうあうことは ないでしょう」 ("Goodbye, Billy. We will
not meet again"). You get it when `$07ED` is set. That is cleared when a certain object in a boss stage appears (bank 3 $B678) and set when its timers run out
($B722), so going by the text you have failed to catch her in time. The normal and the Osaka text come only when `$07ED` is 0.

The texts are in bank 5 (pointers at $AF4E and $B103). I read them by working out the letters from the code, not from the screen.

### Other checks

| Where | What it does |
|---|---|
| Ending | From the second round on, A skips it, as in the American version |

### Read again: when the buttons and the sad ending count

- The check at $A376 is ending step 1 (`$35` = 1). It lasts about 80 frames, while the picture is shown and before the text. Held buttons `$F1` must be exactly $28, `$07DE` below 2, `$07ED` = 0. Result: `$5C` = 1 (Osaka text), 2 (sad text), 0 (normal).
- The object at bank 3 $B678 is Annabelle in the last boss scene. In its step 4 ($B717) `$0510` counts down from $80, one every fourth frame: 512 frames, about 8.5 seconds. At 0, `$07ED` = 1. To save her: distance across (`$1B`) below $10, up and down (`$1D`) below 4, and on the ground (`$0530` = 0).

To test: hold Up + Select from the end of the boss fight until the text: `$5C` = 1. Sad ending: wait 9 seconds beside the scene: `$07ED` = 1, then `$5C` = 2.

Seen in MesenCE (26 December 2026): the ending was started by hand from play (`$34` = 5, `$35` = 0). With `$07ED` = 1: `$5C` = 2 and she asks why he did not catch her; then the list of names came. With `$07ED` = 0 the two talk together as usual. That a late catch sets `$07ED` is read from the code only.

Seen in MesenCE (26 December 2026): GAME A started, then `$34` = 5 and `$35` = 0 by hand in the first scene with text. Up + Select held for 100 frames from $A376 on: `$5C` = 1, and the talk was "Annaberuhan daijoubudekka ... eekagen ni shiteya ... yametenka". Without the buttons `$5C` = 0 and the usual talk. Select during the demo only goes on to the next demo scene; it is not a stage skip.

Seen in MesenCE (26 December 2026): Annabelle (object type $13, slot 3: `$04C3` = $13, `$04B3` = 0) was put into the first stage by hand. Step 4 began at frame 3309; at frame 3819, 510 frames later, $B722 ran, `$07ED` became 1 and the scene ended by itself. The ending followed.
