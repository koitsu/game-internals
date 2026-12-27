# Cobra Triangle (U)

Cobra Triangle (USA).nes

- MD5: 39a6b823659f85e11faa1de93f1007a4
- SHA1: 8fcfe79076a10d0de1398c7db70cd386b5e5d28c
- SHA256: 1e7b5be831deb01f76b080843d2f53171e9e86631e85e07db617ca1c9556c0aa

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

The game looks at **Select** on controller 2 during play, but it does nothing any more. It was probably a tool of the developers.

## Technical details

Mapper 7, PRG 4x32K, CHR RAM. NMI `$FE1A`, RESET `$FF90`, IRQ `$FFF2`; the program starts at bank 0 `$8020`.
Status: **from code, not yet run.**

Pad routine `$CDEA` (copy at bank 6 `$A942`): held `$36`/`$38`, new `$37`/`$39` (controllers 1/2).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.
Banks below are 16K halves of the 32K banks.

### Result: no secret codes found

I listed every read of the pad variables and the buttons each one tests. None checks a sequence of buttons or an unusual combination.
There are no passwords.

### Leftover controller 2 check

Bank 1 `$9C52` tests **Select on controller 2** during play, but the branch after it goes to the next
instruction either way (`F0 00`). Something was removed here, probably a debug feature. It does nothing now.

### Other checks

| Where | Input | Purpose |
|---|---|---|
| bank 0 `$80DE` | any button | leave the title |
| bank 0 `$8118`, `$8134` | Start | start the game |
| bank 6 `$A55D` | table `$A54E` | which buttons skip each still screen: any, any, A or B, any, none |
| bank 6 `$AA83` | Start | skip a scene |
| bank 6 `$8670` | Start | only acts when `$AB` = 4 |
| bank 6 `$AE50`-`$AF9D` | directions, A | high-score name entry |
| bank 1 `$A66D` | Select | take the chosen power-up |
| bank 1 `$959F` | A | normal in-game action |

The mask table at `$A54E` looked like a code sequence at first, but its index is the screen number `$03FB`.

A new game always starts at level index `$19` (`$8155`); no button changes it.

### Reset

No Reset trick: nothing compares leftover RAM at start-up.
