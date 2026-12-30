# Xevious (J)

Xevious (Japan) (En) (Rev 1).nes

- MD5: 93b4f2b16c689044093216182e267b3c
- SHA1: 529f0cf8a899929894af0525038b177b0b84b67d
- SHA256: a75c2d1166eedaad23c83dc52ce0216fa620737d9bc61ab61b9bed6b87d00090

Xevious (Japan) (En).nes

- MD5: 174e61f6047d48f60ceb2807777d9435
- SHA1: c4a36c14de32424f0ee2f9cd3fa8ec28103f9bf0
- SHA256: 699db8d3e397da083a15dee240b14efaf1593777fc790f23729f46ca6156538c

## Secrets

### Hidden settings, with invincibility

Everything here is done on **controller 2**, on the title screen.

1. Hold **A** the whole time. (**B** works too.)
2. Press **Right** 9 times, **Up** 2 times, **Left** 2 times and **Down** 9 times. After a wrong press start again.
3. Eight digits, all 0, appear at the top. Let go of A.
4. **Left** and **Right** choose a digit, **A** or **B** changes it between 0 and 1.
5. Press **Reset**. The game only takes over the settings then. Do not switch the console off; that forgets them.

What the digits do, from the left:

- **Digit 1**: 1 = nothing can hurt you.
- **Digits 7 and 8**: lives. 00 = 3, 01 = 1, 10 = 2, 11 = 5.
- **Digits 2 to 4** (probably the points for a bonus ship) and **5 and 6** (probably how hard the game is) were not worked out.

Confirmed: tried in the emulator. The effect of the lives comes from reading the code.

## Technical details

Mapper 0, 2x16K PRG, 1x8K CHR. NMI $FC95, RESET $FB3D, IRQ $FF64.

Status: **from code; checked in MesenCE in December 2026.**

Buttons: `$06` held, `$09` new; controller 2 `$0A` held, `$0D` new. Bits: A=01 B=02 Select=04 Start=08 Up=10 Down=20 Left=40 Right=80.

### Code

The list of presses is at $FF4A (first release) or $FF4D (Rev 1), compared at $FD09 or $FCFB; `$ED` counts, and `$E8` = 0 when it is done. Editor: $BFED-$C04E, value in `$63`, cursor `$64`. At the start $FC37 spreads `$63`: digit 1 to `$EE` (0 = the hit flag `$3B` is cleared all the time), digits 7 and 8 to `$5F`, 2 to 4 to `$53`-`$56`, 5 and 6 to `$40`/`$66`.

Seen in MesenCE: the digits appeared, digit 1 became 1, and `$EE` was 0 after Reset (first release).
