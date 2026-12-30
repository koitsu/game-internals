# Chitei Senkuu Vazolder (J)

Chitei Senkuu Vazolder (Japan).nes

- MD5: f2a54b36df9d62f5bbcd3908dc34a442
- SHA1: d015f8df3d5feb9ec3436178dd6f174df9c2edce
- SHA256: 7080be0cf26f753adfe6f23d32698664ae7b5bdf8dac46912deaf02e3320070f

## Secrets

### Sound test

Lets you play the music (BGM) and the sound effects (S.E.) of the game.

You need two controllers.

1. Wait for the title screen (PUSH START BUTTON).
2. On controller 2, hold **A + B + Up**. The sound test opens at once.

In the sound test, use controller 1: **Select** changes between BGM and S.E., **Right** and **Left** change the number, **A** plays, **B** stops. **Start** goes back to the title screen.

Confirmed: tried in the emulator.

### Stage select and test mode

Start at any stage, and switch on a test mode in which you do not die when your energy runs out.

You need two controllers.

1. Wait for the title screen (PUSH START BUTTON).
2. On controller 2, hold **A + B + Down**.
3. Keep holding. On controller 1, hold **A + B + Up**. The words STAGE SELECT appear.
4. Let go. On controller 1, press **B** to change the stage. There are 20 stages.
5. If you want, press **Select** on controller 1. The word TEST appears; now running out of energy does not kill you. Press Select again to switch it off.
6. Press **Start**.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $EB4F, RESET $E000, IRQ $EEFA.

Status: **scanned automatically; the part below that has its own section was then read by hand.** Nothing was run.

Pad routine: the controllers are read at bank 7 $EC7C. Buttons in `$08`, `$04E7`, `$06`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test

On the title screen (state 9, part 3 at bank 7 $F565) the game calls $D2E3 in every frame: `lda $07; cmp #$C8`. `$07` is controller 2, held, with Select and Start masked out (`and #$CF` at $EC95). $C8 is A+B+Up, exactly. If it matches, the state `$35` becomes $16 ($D2EE), which draws SOUND TEST (text $27), BGM ($28) and S.E. ($29), and then $17 ($D322).

State $17: A plays ($D344: the number in `$0370`, plus $12 for the S.E. line), B stops (`jsr $C072` with 0), Select toggles the line `$0200`, Right/Left change `$0370`/`$0372` up to $12 and $1C ($D387), Start goes to $E2EF, which sets state 9 again.

### Secret: stage select and test mode

$F5B4, also called on every frame of the title screen: `$06` (controller 1, held) must be exactly $C8 (A+B+Up) and `$07` (controller 2) exactly $C4 (A+B+Down). Then `$34` goes up by one and text $14, STAGE SELECT, is shown. From then on ($F583): Select flips `$B3` (0 or $FF) and shows text $15, TEST, or $16, blanks; B adds 1 to the stage `$D2` (0 to $13). Start with `$34` not 0 goes to state $0D (the game) instead of $18.

`$B3`: when the energy `$CA` drops below 0, $C701 leaves without killing you if `$B3` is not 0.

The texts are found through the table at $C0F1: $C1FA STAGE SELECT is number $14, $C2BB SOUND TEST is number $27.

### Result of the automatic scan: no secret button code found

A script looked at every place in the program that uses the button variables above. It searched for lists of buttons, for several buttons that must be pressed together, for long chains of button tests and for comparisons with tables. It found only ordinary tests of single buttons. A code that is hidden in another way (buttons copied to other variables first, or counted without a table) could have been missed. The variables were also found by the script; if one of them is wrong, this result is worth nothing.

### Words in the program

These words were found as text: SOUND TEST, STAGE SELECT. They can be part of an ordinary menu; the scan found no button code that leads to them. See the section above, read by hand.

Seen in MesenCE (26 December 2026): SOUND TEST with BGM and S E opened (`$35` = $17). With both pads STAGE SELECT 11 stood over the title (`$34` = $1E). A game was not started from there.
