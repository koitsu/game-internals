# Druid - Kyoufu no Tobira (J) (disk)

Druid - Kyoufu no Tobira (Japan).fds

- MD5: 4a894e9a99538498be80296a77128159
- SHA1: c3d9912603efaef76f000836491889c2c013a7c9
- SHA256: 2bf69697f34f6c59235e2e55c51716bf00bbae44dfddfeb4054e692b3a34d491

## Secrets

All of these need controller 2.

### One more life in the last fight

In the stage of the last enemy you can go on after your first three deaths. The fourth death ends the game. When it happens, hold exactly **A + Down + Right** on **controller 2**. You start the fight again with full energy, and you can do this as often as you like.

Confirmed: tried in the emulator, with the stage and the number of deaths set by hand. Without the buttons the game went back to the title.

### Messages from the makers

In the stage of the last enemy, when YOU ARE DEAD is shown with CONTINUE and RETRY, hold exactly **B + Down + Left** on **controller 2**. The line changes to one of four messages:

- MOTTO GOLEM WO TAISETUNINE ("take better care of the golem"): you have no golem left
- HAYASUGIRUYO MOTTO YATTE ("too early, play some more"): the number at the second picture is 0
- KAMISUGETA WA TOKAI DESUYONE ("Kamisugeta is a big city, isn't it"): otherwise, with **A** held on controller 1
- NAKAYAMA OTOUSAN GANBATTEYO ("do your best, father Nakayama"): otherwise

Confirmed: the first message was seen in the emulator. The other three come from reading the code.

### Things you do not have

Hold **Up + Left + Right** on **controller 2** and press **B** on controller 1. You can then use a thing even if you have none left, for example the golem. The number goes from 0 to 255, so you have plenty from then on. An ordinary controller cannot press Left and Right together, so this was probably meant for the makers.

Confirmed: tried in the emulator with the golem.

### The ending of the best rank

After the game your points give you a rank, and the ending depends on it. Hold **A** on **controller 2** while the page with the points goes over to the ending. You get the ending of the best rank, whatever your points are.

There are three endings:

- best rank: a castle, and YOU BECAME THE LIGHT MASTER
- middle ranks: the druid and the golem in a green field with a rainbow, COMING SOON
- lowest ranks: a dark picture with only the clothes left, BUT YOU DID NOT ... THE LIGHT MASTER

Confirmed: tried in the emulator. With the same points, A held gave the best ending, and without it the middle one came. The last stage and the win over the last enemy were set by hand. The lowest ending was seen with the rank set by hand.

### Leftover: a combination at the end

At the end of the ending for the lowest ranks the game looks for **A + B + Start + Up** on controller 1. By the code this does nothing: the next step needs the best rank, and with the best rank this place is never reached.

## Technical details

Famicom Disk System image, 2 sides. No mapper.

Status: **from code; run in MesenCE.**

Pad routine: the disk system BIOS reads the controllers. Buttons in `$F8`, `$F7`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

- File 7 (RAT4) $A3BA: `ldy $AB95; lda $F8; bpl; ldy #$00; sty $07FF`, then the file ENDING is loaded. `$F8` holds the held buttons of controller 2, bit 7 is A. `$AB95` is the rank, 0 to 15; $A452 finds it from the points in `$AB94` with the falling list at $AB42, so 0 is the best. This is the only place that writes `$07FF`.
- File 5 (ENDING): $A7BC goes to $A7C8 for rank 0, $A826 for 1 to 8, $A861 for 9 and up.
- File 5 (ENDING) $AE02: a loop reads the pads (`jsr EA1F`) and compares `$F7` (held) with `$D8` (A+B+Start+Up). If equal, it goes on at $AE30.
- Without the buttons a counter at `$ADFC`-`$ADFE` must reach `$01A5E0`. That is 108,000 frames, 30 minutes at 60 frames per second.
- The loop is only reached with `$07FF` of 9 or more ($AD1F, $AD2C), but $AE30 goes back to the loop unless `$07FF` is 0. So neither the buttons nor the 30 minutes change anything. The rest is never reached: it loads new sprite colours from $BE0A, shows the screen, and changes something with `jsr EC22` for up to 165 frames. After that the game would stay there.
- File 24 (GAMEB) $ADF7 holds an old copy of the same lines. It is probably only a rest of the ending on the disk.
- File 6 (SKULL2, the last stage, started at $C239): $B841 runs after a death. `$057E` counts the deaths; at 4 it goes to $B8B3, where `$F8` = $85 jumps to $B8A7 (`$04AE`, the energy, = $12, then $C239). Otherwise the title is loaded ($B8D1) after 128 frames.
- $B88F: `$F8` = $46 goes to $C4BB, which writes a text of 28 letters. Pointers at $C4E9: $C4F1 if `$0423` (golems) is 0, $C50D if `$0422` is 0, $C529 if `$F7` has A, else $C545.
- File 24 (GAMEB) $9189: `$F8` = $0B skips the test of the number `$0421`,x (x = `$0511`, the chosen thing); the number is then lowered from 0 to $FF.

### Seen in MesenCE (30 December 2026)

- Side B is needed after the title and side A again before the last stage.
- `$040E` = 8 at $DA79 by hand starts the last stage. After a death (`$A3` = 0 by hand) $B8A7 ran with A + Down + Right held at the fourth death and the energy was $12; without the buttons $B8D1 ran. With B + Down + Left $C4BB ran and the message appeared.
- With no golems and `$0511` = 2 by hand, B with `$F8` = $0B called a golem and `$0423` became $FF; B alone did nothing.
- Ending: `$62F0` = $11 by hand loads the page with the points. It crashed at first, because it switches the NMI on at $A038 while `$0100` is 0; with `$0100` = $C0 by hand the page came. With the rank `$AB95` = $0F and `$A003` = 7 by hand the ending was loaded with `$07FF` = 0 (A held on controller 2) or $0F (nothing held). The picture then stayed on the druid with rests of the loading text.

Seen in MesenCE (31 December 2026): `$040E` = 8 at $DA79 and, in the last stage, `$62F0` = $0E by hand (the last enemy is beaten). At NOW LOADING the disk must be taken out and put in again as side A, even if side A is in already; this was missing in the test above, so the picture stayed on the druid. Then the page with the points, ENTER YOUR NAME, NOW SAVING, side A once more, and the ending. Rank from the real points: `$07FF` = 5, $A826. With A held on controller 2: `$07FF` = 0, $A7C8. With `$AB95` = $0F by hand: $A861.
