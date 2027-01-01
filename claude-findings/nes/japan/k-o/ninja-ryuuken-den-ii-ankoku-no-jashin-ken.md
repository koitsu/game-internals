# Ninja Ryuuken Den II - Ankoku no Jashin Ken (J)

Ninja Ryuuken Den II - Ankoku no Jashin Ken (Japan).nes

- MD5: 3f228c866fcc4fde639e90ba82ac608e
- SHA1: 2c31f79577138772f389dc75d359a1162c07b742
- SHA256: 92a0dbae318f014ba4ad4a249b1a68ac703c9bc29249bb3ebcde6ac8899b18b4

## Secrets

### A scene after the ending

1. Finish the game and watch the ending until the last picture, where Ryu holds Irene. The game stays there for ever, and no single button does anything.
2. Hold **B + Select + Right**, and nothing else.

The ending goes on. Two of the villains appear, one after the other, and talk. The first says: ごめんよ、アイリーン ("Sorry, Irene ..."). The second begins: 龍の一族とか、邪神をたおすとか、そんな ("The Dragon clan, defeating the evil god, things like that ..."), and his words run off the screen. After that the game starts over.

Confirmed: tried in the emulator. We did not play through the game: the ending was started by hand and run fast. With other buttons the picture stayed.

The American version does not have this: its program never looks for these buttons.

### Sound test

1. Press **Start** in the opening until the title says PUSH START BUTTON.
2. Hold **A + B + Select + Up + Left**.
3. Press **Start** as well.

A screen with a small ninja and the words NINJA II, MUSIC-00 comes.

Confirmed: tried in the emulator.

### Two more sound tests

1. Press **Start** in the opening until the title says PUSH START BUTTON.
2. Do not touch anything. The title goes away and the opening comes again. This counts as one wait.
3. Press **Start** to come back to the title. Now do the sound test code from above, or wait again first.

What you get depends on how many times you waited:

- **once**: the same sound test, with a small red-haired girl.
- **two or three times**: a music player called NINJA RYUKENDEN II MUSICRUISE. It shows both figures, the name of the song (for example CHAOSIUM SWORD) and five moving bars for the sound channels.
- **four times**: the ninja again, and so on.

Hold **A** and press **Left** or **Right** to choose a song. In MUSICRUISE, **Start** goes back to the title.

Confirmed: tried in the emulator.

## Technical details

Mapper 4, 8x16K PRG, 16x8K CHR. NMI $CE85, RESET $FB23, IRQ $CBF0.

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 7 $C63E. Buttons in `$12`, `$0C`.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Hidden screen on the title and sound test

- On the title screen hold **A + B + Select + Start + Up + Left** (held buttons $FA): bank 7 $D0C2 goes to a hidden part at $DB8C.
- Bank 7 $DCC3 has the controls of a sound test: A and B together with Left and Right change the numbers.

### Read again

The title loop $D0B1 runs 256 frames (`$E1`), then the demo comes and `$E0` goes up by 1. Held `$12` must be exactly $FA: hold five buttons, then Start. At $D0ED the value `$E0` AND 3 chooses: 0 gives `$CB` = $10 through $DB8C, 1 gives `$CB` = $11, 2 or 3 go to $DE2C. Then `$0700` = 1 and back to $D028. A normal Start makes `$CB` = 1.

To test: title, hold A + B + Select + Up + Left, press Start: `$CB` = $10.

Seen in MesenCE (26 December 2026): title about 180 frames after a Start in the opening, five buttons held, then Start: `$CB` = $10 and the screen NINJA II / MUSIC-00. So `$CB` = $10 is the sound test. Playing a song and the values $11 and above were not tried.

Seen in MesenCE (26 December 2026): one title that ran out (`$E0` = 1): `$CB` = $11, the girl and MUSIC-00. Two (`$E0` = 2, reached by waiting only): MUSICRUISE, 00 CHAOSIUM SWORD. `$E0` = 3 (set by hand): MUSICRUISE too. A + Right went to 05 THE DARK EMPEROR; Start went back to the title.

### The scene after the ending

- The ending is scene $0F (`$0300`, script at bank 5 $889F). Near its end the command $01 (bank 2 $A4C9) raises `$03CB`, and from then on $B14B runs in every frame.
- In scene $0F it goes to $B206: the timers `$0301` and `$0302` and `$03CB` are set to 2 again and again, so the script stands still. Only if `$12` is exactly $61 (B + Select + Right) are they set to 0, and the script goes on.
- $A19B: Start cannot skip scene $0F. At the end of the script $A1B4 jumps to Reset.

Seen in MesenCE (31 December 2026), `$CB` = $0F set by hand at $DB9C, both timers held at 0 until `$03CB` = 2: 300 frames later the picture was still there. B + Select + Right: `$03CB` = 0, the two faces and their words, then $A1B4. Control run with B + Right, Start, A and Select: 1500 frames later still the same picture.
