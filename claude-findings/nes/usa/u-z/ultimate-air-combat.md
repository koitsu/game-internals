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

Status: **read in the code and tried in MesenCE.** Every use of the button variables that the tools find, Reset and the names or passwords were read in the code; the rest of the game (enemies, levels) was not read line by line.

Pad routine: the controllers are read at bank 1 $B48C, bank 9 $B7B5. Buttons in `$A4`, `$A2`, `$A3`, `$13`.
Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Secret: password S3CR3T

Bank 10 $A99D compares the word at `$0399` with $AB20 `6E 77 61 6D 77 6F 4D` (keys $60 and up: B C D F G H J K, L M N P Q R S T, V W X Y Z 1 2 3, 4 5 6 7 8 9 0 !). Then $ACB0 shows page 1: mission `$0200`, flags `$0201`, weapons `$0207`-`$020D`, planes `$0239`, damage `$023A`, INVULNERABLE `$02FF`, sound `$02FD`. Page 2 is `$02E0`-`$02E2`.

$ADA3 makes `$0212` = $01, or $81 with INVULNERABLE. With bit 7 the fuel `$0242` does not go down ($9C03), the weapons are filled up ($C865) and the damage routine is left out ($8E13). $A0ED then writes CHEATING in place of the password. ENTER SHELL 0 goes to bank 9 $B920, which clears `$0200`-`$023F`.

Seen in MesenCE (26 December 2026): the six key codes were put in by hand, then Start: the cheat screen came. Steps as above: `$0212` = $81 in the air and `$0242` stayed at $B0 for 600 frames. Without INVULNERABLE: `$0212` = $01 and `$0242` went from $AD to $AA. Start at ENTER SHELL 0: `$0212` = 0 and the game started again.

### Read in the code

- Bank 15 $D4BB reads the pads for the fight: `$A2` = held, `$A3` = new presses of controller 1 (A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01). The second pass of the loop writes over the values of controller 2, so controller 2 does nothing here.
- A + B (bank 8 $B46A, and bank 0 $8000) throws out a decoy; `$023F` and `$0384` are how many are left. It is a normal function.
- S3CR3T is the only word that the password screen compares with ($A9D2).
- CHEATING, TRICHERIE and BETRUG (bank 10 $A17A) are the same word in three languages, for the line that replaces the password.
