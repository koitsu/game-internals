# Top Rider (J)

Top Rider (Japan).nes

- MD5: 3bd8707fd6a41c2150658ee4ae85f043
- SHA1: 487f4c3691e685c1918fbb796edf5b806511998e
- SHA256: e8a7c73223f73aa254ca076c6835749a9c8aa426692c7fe09adfc2833342af73

## Secrets

### Ride with an ordinary controller

The races are made for a special controller with a handlebar. With an ordinary controller you can use the menus, but the motorbike does not move. This code changes that:

1. On the title screen press **A, B, Right, Down, Left, Up, Right, B, A** on **controller 2**. After a wrong button start again.
2. After the last A the game goes on by itself, as if you had pressed Start.
3. In the race use controller 1: hold **A** for the gas and **B** for the brake. **Left** and **Right** steer.

The code holds until the title screen comes again.

Confirmed: tried in the emulator. With the code and A held the motorbike reached 123 km/h, and B stopped it. Without the code it stayed at the start with A held. Steering comes from reading the code.

### Five secret names

1. On the title choose GRANDPRIX with **Select** and press **Start**.
2. PLEASE INPUT YOUR NAME comes. **Left** and **Right** go through the letters, **A** takes one, **Start** ends the name.

| Name | What you get |
|---|---|
| **TAKUAN** | start in the ROAD RACING WORLD CHAMPIONSHIP, race 1 in Yugoslavia |
| **MISOZUKE** | start at race 5 of that championship, in Sweden |
| **TONBURI** | the whole game in black and white |
| **MOMIMAN** | you do not crash into the other riders |
| **YATUHASI** | the race runs in slow motion, at about half speed |

Confirmed: tried in the emulator.

## Technical details

Mapper 1, 8x16K PRG, 4x8K CHR. NMI $FFC8, RESET $FFC0, IRQ $FFCC.

Status: **read in the code; tests in MesenCE are noted below.** All places that look at the buttons were read.

Pad routine: the controllers are read at bank 6 $A55C, bank 7 $DC93. `$0310` / `$0311` = controller 1 held / new, `$0313` = controller 2 new. `$0491`-`$0494` = the handlebar.
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Five secret names

Bank 6 $A280 compares the eight-letter name you entered with five words at $A3C6 (all of them Japanese food):

| Name | Effect |
|---|---|
| takuan | bike or class number `$0434` / `$0435` = 4; the settings `$053E` are filled |
| misozuke | the same with number 8 |
| momiman | `$059E` = 1: bank 6 $8849 leaves out one check in the race |
| tonburi | sets bit 0 of `$23` |
| yatuhasi | `$059E` = 2: with it, Start on the other controller data (`$059F` bit 3) works at $9B16 |

What the numbers mean on the screen is not known.

Seen in MesenCE (26 December 2026): choose GRANDPRIX on the title (Select, then Start). PLEASE INPUT YOUR NAME comes. Right and Left go through the letters, A takes one, Start ends the name. All five names are accepted:

- **TAKUAN** starts at the ROAD RACING WORLD CHAMPIONSHIP, race 1 in Yugoslavia (Rijeka). A normal game starts at Suzuka in Japan. `$0434` was 5 when the race came up.
- **MISOZUKE** starts at race 5 of that championship, Sweden (Anderstorp). `$0434` was 9.
- **TONBURI** turns the **whole game black and white**: bit 0 of `$23` is the grey switch of the picture chip.
- **MOMIMAN** (`$059E` = 1) and **YATUHASI** (`$059E` = 2) start normally at Suzuka. What they change in the race was not seen.

### Other places with more than one button

- bank 7 $EB35: `lda 1A; eor (1D),y; sta 0202,x; iny; inc 19; dec 2D; bne EAE4; rts`

### Read again: MOMIMAN and YATUHASI

- `$059E` = 1: bank 6 $8849 returns at once. This routine, called at $862D in every round of the race, compares the places of the three other riders (`$0450`, `$0456`, `$045C` against your bike, $40 to $50, and `$034A`, `$0356`) and starts the crash ($88AC). So there are no crashes with others.
- `$059E` = 2: $9B16 waits as long as bit 3 of `$059F` is set. `$059F` is not a controller: it is a counter that $F000 raises in every frame. So the race stands still for 8 of every 16 frames: slow motion.

To test: MOMIMAN, ride into another rider: `$0450` never becomes $FF by a crash and `$04A2` does not become $11. YATUHASI: the race clock or the road moves only half as fast.

Seen in MesenCE (26 December 2026): race in Suzuka, `$059E` set by hand. YATUHASI (2): in 70 frames the counter of the race `$05A0` went up by 34; normally by 70. MOMIMAN (1): with another rider put right in front of you nothing happened (`$049C` stayed 1); normally you fall (`$049C` = 3, `$04A2` = $11).

### Ordinary controller

The handlebar is read from the expansion port (bits 3 and 4 of $4017, bank 6 $A549). On the title, bank 6 $998D calls $9F68: the new buttons of controller 2 (`$0313`) are compared with the list $9F8E `80 40 01 04 02 08 01 40 80`, position `$059D`. After nine right ones $99C2 makes `$0599` $FF. The race asks `$0599` everywhere: 0 = handlebar, otherwise controller 1 ($87AE, $89DE, $8A02, $8A27, $8ACE). $9914 puts it back to 0 when the title is built up.

Seen in MesenCE (31 December 2026): code, Start on DAY TOWN, A held for 500 frames: `$0599` = $FF and `$049F` = $A3; then B: `$049F` = 0. Control run without the code: `$0599` = 0 and `$049F` = 0 after the same time.
