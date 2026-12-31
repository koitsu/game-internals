# The Adventures of Gilligan's Island (U)

Adventures of Gilligan's Island, The (USA).nes

- MD5: c760cb48bdc0546f25d1090ab6914bb8
- SHA1: e010e3edf5601235010ffbe7975dd8d255153872
- SHA256: 6c4fcde6792ec1000839c310a2c363d736ccc2c2f8e12dc51aee5622a9ab4455

## Secrets

### Sound test after the ending

1. Finish the game and wait for the last screen, THE END.
2. Hold **Up + A** on controller 2.
3. On controller 1 press **B, A, B, A, B ...** in turn, **23 presses** in all. You begin and end with B.
4. A black screen with "NO" opens. Each press of **A** on controller 1 plays the next of 8 tunes and shows its number.

After a wrong button start counting again. To leave the sound test, press **Reset**.

Confirmed: tried in the emulator. (THE END was reached there by hand; the tunes were not listened to.)

### Leftover

A level select on controller 2 is in the game, but it is broken and cannot work.

## Technical details

Mapper 2, 8x16K PRG, no CHR ROM. NMI $FAF3, RESET $F9C7, IRQ $C0C0.

Status: **from code; the sound test was run in MesenCE.**

Pad routine: the controllers are read at bank 7 $D6A4. held `$6B`, new `$6C` (pad 1); held `$6D`, new `$6E` (pad 2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: sound test after the ending

On the last screen of the ending, **THE END**:

1. Hold **Up and A on controller 2**.
2. On controller 1 press **B, A, B, A, ...** in turn, starting with B, **23 presses** in all (so B is also the last).

This opens a **sound test**. Each press of A on controller 1 plays the next of 8 tunes and shows its number. After the last it begins again. There is no way out except Reset.

- $DF77 checks for `$6D` = $88 exactly and counts the presses in `$BC` up to $17. A wrong button starts the count again.
- The sound test is at $AE0A in bank 6, with its tunes in the table at $AE6C.

Seen in MesenCE: after 22 presses nothing had happened, and the 23rd opened a black screen with "NO". A then showed 0, 1 and so on up to 7, and then 0 again. Start did nothing.
Without Up and A on controller 2 the same presses did nothing. I reached THE END by writing 6 to `$D5` by hand, not by finishing the game, and I could not listen to the tunes.

### Broken: a level select

$DD85 looks for **B, Down and Right held on controller 2** (`$6D` = $45), and is then meant to raise the starting level `$1F` (0-3).
The next instruction is `bit $02`, which tests the memory at address $02 instead of a button. That byte is always 0, so the level never changes. **It can not work in this version.**

### Leftover: a stage select

$DE3B lets B on controller 2 count and A choose a starting stage from the table at $DE6D. Nothing calls it.

### Reset

RAM $0000-$07FF is cleared, no reset trick.
