# Rygar (U) (PRG1)

Rygar (USA) (Rev 1).nes

- MD5: 8b50dea3b7ae2cb8bc91f6197fcd6079
- SHA1: 1be8831373bc22708e0d35444fa94c69c821280b
- SHA256: 520ef6d7f6beb0eec5f67b57f8ecef284534ba50bfccd751a6be04b512cf9d32

Rygar (USA).nes

- MD5: 140cd3e701cdacd222ab1a0caa1ec9ca
- SHA1: d6a1c22b8674ec931d676ad6c339e6ec33e5df66
- SHA256: 965330fed9f5b8492452f3b53084752e83b7f899a1f88f3c475ece2fde6f9231

## Secrets

No secret button code was found. The parts of the game's code that check the buttons were read, but the game was not run to look for more.

## Technical details

Mapper 2, 8x16K PRG, CHR RAM. NMI $C0F6, RESET $C000, IRQ $C0F6.
Status: **from code, not yet run.**

Pad routine: bank 6 $8000. Held buttons in $28/$29, changed buttons in $2A/$2B ($2B is reused as a timer).
Bits: A=80 B=40 Select=20 Start=10 Up=08 Down=04 Left=02 Right=01.

### Result: no secret codes found

### Other checks

| Where | What |
|---|---|
| $9900, $81CA | Start: title, and the pause/inventory screen |
| $802D | Select turns a status display on and off |

### Reset

Reset clears all RAM, so no reset trick is possible.

### Version: PRG0

Same result. Only 2 bytes differ, none in button code.
