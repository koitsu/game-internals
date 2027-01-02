# Rambo (U) (PRG1)

Rambo (USA) (Rev 1).nes

- MD5: 3a980c100568048a45d1fdd943f67b38
- SHA1: be897dc81717cca9fdbde31527990c981f0e5948
- SHA256: d998ea91f8ba1b0ef88eaa3902010a5f2b02be6a09cadc5f83f6d0c4ad86b9e9

Rambo (USA).nes

- MD5: 4059412752557d1e3b3143c7381c33db
- SHA1: 317182cb853e8599a443f3fed840e99cfa275e73
- SHA256: 05496335bf125221d0107203eb902bdd53c5cacefb2f56d871baa9dec5049f4b

## Secrets

### 15 experience points

1. During play **tap Down 100 times**. Press nothing else in between.
2. A sound plays and you get 15 points. Repeat it as often as you like.

After any other button you must count again from the beginning.

Confirmed: tried in the emulator.

### A medicine bottle

1. During play press **Up, Right, Down, Left**, one after another, again and again. Tap each one only briefly.
2. After 16 complete rounds, or more if some did not count, a sound plays and you get one more medicine bottle. You can have up to 9.

Do not press A, B, Select or Start in between, or you begin again. The order of the four directions does not matter.

Confirmed: tried in the emulator, where it took 32 rounds.

Both versions of the game have the same secrets.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $EE55, RESET $C000, IRQ $C000.

Status: **from code; both secrets were run in MesenCE.**

Pad routine: bank 7 $C252, controller 1 only, result in $0133. A, B, Select, Start and Up are there for one step per press. Down, Left and Right stay as long as they are held.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Secret: tap Down 100 times for experience

During play, **tap Down 100 times and press nothing else in between**. You get **15 experience points** and a sound. You can do it again as often as you like.

At $C3C5 the code asks whether Down alone is pressed. Every new tap adds 1 to $0136; bit 7 of that byte stops a held Down from counting twice. At $64 (100) it adds $0F to the points in $010E/$010F. Any other button sets the count back to 0.

Seen in MesenCE: 100 taps give EXP 15.

### Secret: press all four directions for medicine

During play, **press Up, Right, Down, Left, one after another, again and again**. Do not press A, B, Select or Start in between. After **16 complete sets** you get one more **medicine bottle** ($0116), up to 9, and a sound.

- The order of the four directions does not matter. Down, Right, Up, Left works just as well.
- Tap each one briefly. If a set does not count, just keep going.
- A, B, Select or Start sets everything back to 0.

How it works: at $C40F each direction has one bit in the low half of $0135, and pressing the direction switches its bit on or off. When all four bits are on, the low half goes back to 0 and the high half counts one set. The 16th set gives the bottle. Up switches its bit once per press, but Down, Left and Right keep switching theirs at every game step while they are held. So a longer press can leave the bit off, and you may need more than 16 rounds.

Seen in MesenCE: with taps of two frames the bottle came after 32 rounds. After 16 rounds only half the sets had counted.

### Leftover

$C0CE compares the buttons with exactly Start + Up, but both outcomes go to the same place (`bne` to the next line). Something was there once and was taken out.

### Other checks

| Where | Buttons | What it does |
|---|---|---|
| $C2D7 | Start | Pause |
| $C2EB | Select | Next weapon |
| $C2FE | B while paused, medicine chosen | Uses a bottle, 100 more life |
| $D34B | Up only | Goes through a door |
| Bank 5 $8F58 | all | Password entry |

### Password

32 characters of 6 bits each. Bank 5 $9242 undoes the scrambling (exclusive-or with bytes of the program, starting at the checksum) and compares the sum with $010A. No fixed word is compared.

### Reset

$C000 clears all RAM. No warm-boot check.

### Version: PRG0

Same result, both secrets included: the button code is the same. The changes are in bank 5.

### The Japanese version

[Rambo (J)](../../japan/p-t/rambo.md) has both secrets too, and the same uses of the buttons.
