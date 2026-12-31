# Ultimate Air Combat (U)

Ultimate Air Combat (USA).nes

- MD5: 27deb0645eb17969c5b288ebaa248b14
- SHA1: dfa348607d7a20067747b60ea7911fea6d54d518
- SHA256: 21225aad005ebf200e8e5a34dbe7a7b1da856e23f06fe6371ab29eb8b03350c9

## Secrets

### Cheat screen: cannot be hit, choose the mission, sound test

1. On the title menu choose **PASSWORD** and enter **S3CR3T**. **Start** ends it.
2. The ULTIMATE CHEAT SCREEN comes ("Abandon all integrity, ye who enter here"). **Up** and **Down** choose a line. **Right** goes into the line, there **Up** and **Down** change the number, **Left** goes out.
3. For example INVULNERABLE: press **Down 7 times, Right, Up**. The 0 becomes 1. In the line SOUND, **A** plays the number.
4. Press **Start** for the second page. Press **Down once**, to ENTER AIR GAME, and press **Start**.
5. Choose a plane and press **Start**. You are in the air at once.

With INVULNERABLE you take no damage, and the fuel does not go down. By the code your weapons are filled up again too.

ENTER GROUND GAME starts the attack on the ground (from the code only). **Do not press Start at ENTER SHELL 0**: that starts the game again and all your choices are lost.

Confirmed: tried in the emulator with ENTER AIR GAME.

## Technical details

Mapper 4, 16x16K PRG, 32x8K CHR. NMI $E0F8, RESET $E03F, IRQ $E137.

Status: **from code; tests in MesenCE are noted below.** The part below was read in the code; the rest of the game was only scanned automatically.

Pad routine: the controllers are read at bank 1 $B48C, bank 9 $B7B5. Buttons in `$A4`, `$A2`, `$A3`, `$13`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Two controllers

**A + B on both controllers** at the same time sets `$05AE`. What it is for was not worked out. The word CHEATING in bank 10 is part of an ordinary text.

### Words in the program

These words were found as text: CHEAT. They can be part of an ordinary menu; see above.

### Read again: what the four buttons do

The buttons here are the ones read at bank 15 $D4BB, with A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01 (other order than above): `$A2` and `$A3` = controller 1 and 2 held.

Bank 8 $B468 is called at the end of $B168, and only when the four places `$0341` to `$0344` are $FF (none of your shots in the air); $B168 itself is called at $A164 in the main loop of the fight. With A + B held on both: the top bit of `$05AE` is set. If `$023F` = 0 only sound $12 comes. If not, `$023F` goes down by 1, sound $0B, and for the objects 4 to 15 whose kind has an entry in the table $BD83 the routine $B537 is called, which finds the targets.

`$023F` begins at $13 ($C885) and is also used as an index into many tables, so using this may change more than the enemies. That is still open.

To test: in an air fight hold A + B on both controllers: `$023F` goes down by 1 and enemies explode.

### Correction: no secret with controller 2

`$A3` is not controller 2 but the new presses of controller 1 ($D4BB works on both pads and the second pass writes over the first). So A + B at $B46A is a normal button: it throws out a decoy (`$023F` is how many are left), and rockets fly to it ($B537). The secret "shoot down everything" that stood here does not exist.

### Secret: password S3CR3T

Bank 10 $A99D compares the word at `$0399` with $AB20 `6E 77 61 6D 77 6F 4D` (keys $60 and up: B C D F G H J K, L M N P Q R S T, V W X Y Z 1 2 3, 4 5 6 7 8 9 0 !). Then $ACB0 shows page 1: mission `$0200`, flags `$0201`, weapons `$0207`-`$020D`, planes `$0239`, damage `$023A`, INVULNERABLE `$02FF`, sound `$02FD`. Page 2 is `$02E0`-`$02E2`.

$ADA3 makes `$0212` = $01, or $81 with INVULNERABLE. With bit 7 the fuel `$0242` does not go down ($9C03), the weapons are filled up ($C865) and the damage routine is left out ($8E13). $A0ED then writes CHEATING in place of the password. ENTER SHELL 0 goes to bank 9 $B920, which clears `$0200`-`$023F`.

Seen in MesenCE (26 December 2026): the six key codes were put in by hand, then Start: the cheat screen came. Steps as above: `$0212` = $81 in the air and `$0242` stayed at $B0 for 600 frames. Without INVULNERABLE: `$0212` = $01 and `$0242` went from $AD to $AA. Start at ENTER SHELL 0: `$0212` = 0 and the game started again.
