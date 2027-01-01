# Koei's engine: routines that only one pair of games has

This is not a list of secrets. [README-library.md](README-library.md) has the routines that most games share; here are the others from the last two banks: people, regions, countries, ships, companies, windows, maps. They differ from game to game, but sister games (a Japanese game and its American version) have the same ones. The tables are made by `python koeinames.py pairs` from `koeinames.json`.

- The addresses are CPU addresses in the last two banks. `6502` = not a script but 6502 code. `~` = the code in the sister game is a little different. Empty = not found there, or the game does not have it.
- The five "Rev 1" images have the same routines; their addresses are only in `koeinames.json`.
- "Byte 7" and so on are bytes of a record, counted from 0. A name with a number in it (`word_15`, `table_AF5C`) says only where the value comes from: what it means was not worked out. The same goes for descriptions with "not worked out".

**How sure is this?** The names were made by reading the code of the first game and, where it was not clear, of the places that call the routine. In the sister game they were found by the likeness and the order of the routines. The 936 checks in MesenCE (`koeilibtest.py games`) include those that could be tried without a running game: records and their numbers, lists, bits, texts, small calculations. Everything else here is from code only, so a description can be too narrow or wrong in details.

## Names that several games use

| Name | What it does |
|---|---|
| `crash_screen()` | writes the place in the program and the numbers of the two banks on the screen, and stops: for the programmers |
| `list_6502()` | never called; its only work is to name the 6502 routines that the game needs |
| `both_buttons()` | the buttons of both controllers together: buttons(0) |
| `wait_while(button, n)` | waits as long as the same buttons stay down, but at most n times |
| `draw_text_cursor(y)` | draws the small cursor sprite at the x of the text and at height y |
| `text_cursor(n)` | shows cursor picture n at the place of the text; 0 hides it |
| `letter_tile(c)` | the tile number of a letter |
| `locate_y(y)` | only y |
| `push_screen(x, y, width, height)` | keeps a part of the screen in the second RAM bank; several parts can be kept on top of each other |
| `pop_screen(x, y, width, height)` | puts the last part back |
| `show_page(n)` | switches to screen page n |
| `second_page(on)` | 1 keeps the whole screen and goes to the second page, 0 comes back |
| `set_palette(n)` | sets all 32 colours from list n |
| `hide_sprites(first, n)` | moves n sprites below the screen |
| `unlock_ram()` | makes the cartridge RAM writable ($5102 and $5103) |
| `random_seed(n)` | sets the start of the random numbers |
| `random_step()` | makes the next random bits |
| `fill_rising(where, n, first)` | writes n bytes that go up by one: first, first + 1, ... |
| `list_length(list)` | how many records hang together in a list (the first word of each is the next one) |
| `list_remove(record, list)` | takes a record out of such a list |
| `list_append(record, list)` | puts a record at the end of such a list |
| `bits(n, mask)` | the bits of n in the mask, moved down to the right end |
| `new_screen()` | hides the sprites, clears the screen and its colours |
| `clear_attributes()` | sets the colour areas of the whole screen to 0 |
| `press_any_button()` | writes that line at the bottom and waits for a button |
| `ask_yes_no_cancel(text, cancel)` | 1 yes, 2 no; if cancel is set, B answers 0 |
| `text_area(left, top, right, bottom)` | the part of the screen in which texts go round to the next line |
| `draw_date()` | writes year and season or month |
| `nothing_4()` | an empty routine |
| `sound_a_or_b(n)` | one of two sounds |
| `window_colours(left, top, right, bottom, n)` | sets the colours of a part of the screen |
| `tile_address()` | the address in picture memory of the place of the text |
| `is_digit(c)` | 1 for the characters 0 to 9 |
| `sys_...(...)` | only calls the system function of that name |

## Bandit Kings of Ancient China

Records: as in Suikoden: person = 18 bytes from $6005, region = 24 bytes from $733A.

| Bandit Kings | Name | What it does |
|---|---|---|
| CF35 | `messagef_2(format, ...)` | small letters with numbers and texts put in, in the message window |
| CF55 | `messagef_3(format, ...)` | the same program once more |
| CF99 | `message_2(text)` | the same program as message |
| CFCC | `copy_text_2()` | two calls without arguments; not used |
| D134 | `draw_region_name(x, y, n, region)` | the name of a region as a picture of 5 x 2 tiles |
| D50A | `draw_person_name(x, y, n, person)` | the name of a person as a picture of 9 x 2 tiles |
| D535 | `draw_status(x, y, n, person)` | the status of a person as a picture of 10 x 2 tiles |

## Royal Blood, Gemfire

Records: region = 36 bytes from $632D, person = 10 bytes from $60AD, family = 4 bytes from $6035: 0 number of the name, 1 head, 2 ally.

| Royal Blood | Gemfire | Name | What it does |
|---|---|---|---|
| C003 | C003 | `wait_mark()` | shows a blinking mark until all buttons were up and one is pressed |
| C032 | C032 | `start_screen()` | sets up picture tables, sprites and colours |
| C063 | C063 | `start_values()` | clears the memory and copies its first values from bank $F2 |
| C094 | C094 | `no_players()` | 1 if neither player has a family (both $6028 and $6029 are 255) |
| C0B3 | C0B3 | `family_is_player(family)` | 1 if a player has this family |
| C0E0 | C0E0 | `player_of(family)` | 0 or 1, the player with this family; 255 if none |
| C105 | C105 | `start_part(n)` | keeps n in $676B and starts that part of the game |
| C524 | C524 | `random_seed` | see above |
| C531 | C531 | `random_next()` | the next random number from 0 to 32767 |
| C781 | C784 | `menu_row(n, x, y)` | a menu of n + 1 places side by side, 4 apart |
| C7C4 | C7C7 | `pick_on_map(region)` | lets the player choose a region on the map with a cursor, starting at the given one |
| D0B8 | D0B4 | `region_record(n)` | address of region n |
| D0C8 | D0C4 | `region_number(region)` | its number |
| D0D6 | D0D2 | `first_person(region)` | the first word of a region: the first person there |
| D0DE | D0DA | `count_troops(region, bits)` | how many of the five troops of a region have one of these bits in byte 3 |
| D10D | D109 | `region_data(region)` | address of its 21 bytes in the ROM, bank $F3 |
| D165 | D14D | `person_record(n)` | address of person n |
| D174 | D15C | `person_number(person)` | its number |
| D198 | D180 | `person_data(person)` | address of its 14 bytes in the ROM, bank $F3 |
| D1D8 | D1AC | `person_age(person)` | the years since the start + the age in the ROM |
| D1F7 | D1CB | `troop_data(n)` | address of the 18 bytes of a kind of troops in the ROM, bank $F3 |
| D207 | D1DB ~ | `troop_name(troop)` | the name of a kind of troops |
| D238 | D1F8 | `troop_byte_12(n)` | byte 12 of its data |
| D258 | D218 | `troop_word_13(n)` | bytes 13 and 14 of its data |
| D276 | D236 | `troop_byte_11(n)` | byte 11 of its data |
| D296 | D256 | `special_family(family)` | 0 to 6 for the seven families with the names 15-20 and 22, 255 for all others |
| D2C9 | D289 | `family_number(family)` | its number |
| D2D6 | D296 | `family_record(n)` | address of family n |
| D2E5 | D2A5 | `family_head(n)` | the person who leads family n |
| D2FC | D2BC | `family_of(n)` | byte 6 of person n: the family |
| D30E | D2CE ~ | `family_name(n)` | its name |
| D363 | D30F | `set_byte_5(list, n)` | sets byte 5 (the place) of all people in a list |
| D37B | D327 | `add_person(list, person)` | puts a person into the list of a region, sorted by address, and sets status 4 |
| D3AC | D358 | `remove_person(list, person)` | takes a person out of the list of a region |
| D3CB | D43F | `is_empty(region)` | 1 if the region has no family and no people |
| D3E5 | D459 | `is_unled(region)` | 1 if the region has a family but no people |
| D3FF | D473 | `same_family(a, b)` | 1 if two regions belong to the same family; 0 if one is empty |
| D420 | D494 | `other_family(a, b)` | 1 if they belong to two families; 0 if one is empty |
| D441 | D4B5 | `head_is_here(region)` | 1 if the first person there is the head of a family |
| D45B | D4CF | `are_allies(a, b)` | 1 if the families of two regions are allies of each other |
| D497 | D50B | `reset_person(person)` | status 0, no place, family and lord |
| D4B8 | D52C | `join_byte_3(from, to)` | adds the bits of byte 3 of the one to the other and clears them |
| D4D0 | D544 | `remove_family(n)` | ends a family, and its alliance |
| D517 | D58B | `new_family(person)` | makes the person head of a new family; the answer is its number |
| D561 | D5D5 | `set_family_head(family, person)` | writes the number of the head |
| D577 | D5EB | `leave_region(region)` | no owner any more: gold and food are halved, men, loyalty and troops go to 0 |
| D5ED | D661 | `better_person(a, b)` | the one with the higher sum of politics, war and charm |
| D630 | D6A4 | `best_heir(person)` | the best person who can follow the head of a family |
| D66F | D6E3 | `person_window(person)` | window with portrait, age and the three abilities |
| D71E | D792 | `choose_heir(person)` | lets the player choose who follows |
| D86B | D8DF | `new_head(person)` | choose_heir for the player's own family, best_heir for all others |
| D889 | D8FD | `put_block(tiles, attributes, width, height, bank, to, to, width of all, x, y)` | copies a block into a bigger picture in memory |
| D920 | D994 | `show_marks(n, region, region)` | puts a sprite mark on one or two regions of the map |
| D9ED | DA61 ~ | `draw_date` | see above |
| DAC1 | DB32 | `draw_regions()` | draw_region for all 30 |
| DB19 | DB8A | `draw_arms(x, y, family)` | the coat of arms, 3 x 4 tiles |
| DB62 | DBD3 | `draw_main_screen()` | frame, map and regions |
| DBAE | DC1F | `region_head(region)` | the upper window: owner, number and name of a region |
| DC11 | DCB3 ~ | `region_window(region)` | the window with all numbers of a region |

## Gemfire: only there

Records: the same as above.

| Gemfire | Name | What it does |
|---|---|---|
| D377 | `is_woman(person)` | 1 for the people 34, 35, 61 and 62: their titles are Princess and Lady instead of Prince and Lord |
| D3AE | `is_king(person)` | 1 for person 29, whose window says "King" |
| D3BC | `title_number(person)` | 0 to 3, from the status (byte 7) |
| D3F4 | `name_with_title(person)` | title, space and name |
| DC82 | `print_title(person)` | writes King, Princess or Prince in the region window |

## Daikoukai Jidai, Uncharted Waters

Records: ship = 7 bytes from $6C90 and 24 bytes from $6AA4 (5 in a fleet), port = 14 bytes from $67BA.

| Daikoukai Jidai | Uncharted Waters | Name | What it does |
|---|---|---|---|
| C78C | C78C | `locate_y` | see above |
| C7C9 | C7C9 | `both_buttons` | see above |
| CD12 | CD12 | `ask_number_b(text, lowest, highest)` | ask_number with 1 as the fourth argument (not worked out) |
| CD2E | CD2E | `draw_text_cursor` | see above |
| CD5F | CD5F | `wait_cursor()` | like wait_blink, but the routine at [$7290] is called before the first look at the buttons |
| CDF7 | CDF7 | `crash_screen` | see above |
| CE4D | CE4D | `wait_while` | see above |
| CEAD 6502 | CEAD 6502 | `random_step` | see above |
| CFC0 6502 | CFC0 6502 | `random_seed` | see above |
| D003 6502 | D003 6502 | `direction_distance(a, b)` | how far two of the eight directions are apart, 0 to 4 |
| D026 6502 | D026 6502 | `list_ships(fleet, list)` | the numbers of the ships that the fleet has; the answer is how many |
| D08C 6502 | D08C 6502 | `read_big(&place, where, n)` | reads n bytes at a 32 bit address from the other 8K banks and moves the address on |
| D1B0 6502 | D1B0 6502 | `find_port(a, b, c, d)` | the port with these four bytes 15 to 18 in the ROM: its place on the world map |
| D230 6502 | D230 6502 | `list_ports(a, b, list)` | the ports whose first two bytes of these are a and b; the answer is how many |
| D29B 6502 | D29B 6502 | `fleets_at(a, b, list)` | the numbers of the 16 records of 21 bytes at $6662 that stand at place a, b, without those with bit 1, 3 or 5 in byte 15; the answer is how many |
| D30C 6502 | D30C 6502 | `read_byte(address)` | a byte; from $A000 on it comes from bank $FA |
| D326 6502 | D326 6502 | `read_word(address)` | the same for a word |
| D4A5 | D4A5 | `start_part(n)` | starts a part of the game; the bank depends on n |
| D4FA | D4FA | `start_part_b(n, how)` | starts another group of parts, in bank $C9 and others |
| D532 | D532 | `ship_type(n)` | address of the 21 bytes of a kind of ship, bank $FA |
| D550 | D550 | `name_of(n)` | address of a person's name; 31 is the player's own name at $6B9D |
| D56B | D56B ~ | `print_far(text)` | print_kanji, also for texts in bank $FA |
| D59E | D59E | `fleet_crew(fleet)` | adds byte 4-5 of its ships |
| D5D3 | D5D3 | `average_22()` | average of byte 22 of the own ships |
| D615 | D615 | `ship_of(person)` | the own ship that this person commands; if none, the player's ship |
| D652 | D652 | `best_item(kind)` | the highest value of the items of one kind that the player has |
| D6A6 | D6A6 | `companions(list)` | copies the list of up to 10 companions; the answer is how many |
| D6D6 | D6D6 | `companions_here(list)` | only those on the player's ship |
| D718 | D718 | `companions_away(list)` | only those on other ships |
| D75A | D75A | `captains(list)` | the people who command the own ships |
| D791 | D791 | `best_navigator()` | the one on the player's ship with the highest sailing level; 255 if nobody |
| D7D8 | D7D8 | `add_influence(port, nation, n)` | more influence for one of three nations, less for the others: the sum stays at 100 or below |
| D87B | D87B | `ship_percent_1(ship)` | 20 and ten times two numbers in byte 20 of its kind |
| D8BE | D8BE | `ship_percent_2(ship)` | another percentage from the same byte |
| D92F | D92F | `ship_percent_3(ship)` | a third one, at most 100 |
| D9A8 | D9A8 | `ship_sum(ship)` | a sum from the same byte |
| D9EA | D9EA | `cargo(ship)` | all goods, shot, and a tenth of food and water |
| DA2A | DA2A | `cargo_2(ship)` | the same once more |
| DA6A | DA6A | `load(ship)` | cargo + guns + crew |
| DA89 | DA89 | `fleet_sum(fleet)` | adds word 15 of the kinds of its ships |
| DAD1 | DAD1 | `new_face(n)` | a random face that none of the 41 people has |
| DB4B | DB4B | `new_fleet(n)` | fills in the 51 bytes of fleet n at the start |
| DC72 | DC72 | `list_6502` | see above |
| DC96 | DC96 | `draw_icon(x, y, a, b)` | 2 x 2 tiles from a table of pairs |
| DCC8 | DCC8 | `draw_icon_2(x, y, n)` | 2 x 2 tiles from another table |
| DDB5 6502 | DDB5 6502 | `fill_rising` | see above |
| D394 6502 | D394 6502 | `sea_cell(block, x, y)` | in 6502 code: one byte of the sea map in memory: $70A9 + 49 x block + 7 x y + x |
| D405 6502 | D405 6502 | `sea_is_free(column, row, x, y)` | in 6502 code: 0 if the map says that this place is not free for a fleet; 1 if it is free, and also when the place is not in the block that $7265 and $7266 name |

## L'Empereur (U), L'Empereur (J)

Records: person = 15 bytes from $6005, city = 28 bytes from $7176, country = 18 bytes from $7068; in the Japanese game some addresses differ.

| L'Empereur (U) | L'Empereur (J) | Name | What it does |
|---|---|---|---|
| C003 | C003 | `crash_screen` | see above |
| C09A | C09A | `list_6502` | see above |
| C1D6 | C1D6 | `raise_a_grade(person)` | makes one of the eight grades better, beginning at a random one |
| C232 | C232 | `add_experience_1(person)` | experience + 1; at 100 it goes back to 0 and a grade gets better |
| C250 | C250 | `add_experience_n(person, n)` | the same n times |
| C26E | C26E | `city_of(person)` | the city where the person is; 0 if nowhere |
| C28D | C28D ~ | `person_rank(person)` | a word from the ROM; for person 0 it is 1 or 2 in the last years. Probably the rank |
| C2D2 | C2D1 | `country_of(city)` | the country that owns it; 0 if none |
| C30B | C30A | `record_7BC9(n)` | address of an 8 byte record |
| C31F | C31E | `is_rank_7_special(person)` | 1 for grade 7 in the lower half of byte 14, if bit 0 of byte 9 of the country's data is set |
| C34C | C34B | `leave_city(person, city)` | takes the person out of the city's list (bytes 2-3) |
| C35A | C359 | `leave_city_2(person, city)` | the same once more |
| C368 | C367 | `leave_list_4(person, city)` | takes the person out of the list at bytes 4-5 |
| C69C | C69B | `show_cursor(on)` | shows or hides the text cursor sprite |
| C6DF | C6DE | `blink_cities(on)` | shows or hides the marks of the one or two chosen cities |
| CA11 | CA10 | `input_number_0(lowest, highest)` | input_number with 0 as the third argument |
| CA1E | CA1D | `input_number_1(lowest, highest)` | with 1 |
| CA86 | CA85 | `ask_yes_no_must()` | yes or no; B does nothing |
| CA91 | CA90 | `ask_yes_no_or_b()` | yes or no; B answers -1 |
| CA9C | CAAB | `wait_while` | see above |
| CAC4 | CAD3 | `end_blink()` | hides the cursor, shows the marks, and waits until the buttons are up |
| CC76 | CC85 | `draw_city_mark(how, city)` | the sprite of a city on the map, in one of three ways |
| CD33 | CD42 | `show_city_mark(city)` | the same with the way that fits its owner |
| CE3D | CE4C | `push_screen` | see above |
| CED5 | CEE4 | `pop_screen` | see above |
| CF41 | CF50 | `show_page` | see above |
| CF5F | CF6E | `forget_screens()` | empties the memory of push_screen |
| CF6F | CF7E | `set_palette` | see above |
| CFC9 | CFD8 | `text_edges(left, right)` | the edges for texts; 255 keeps the old one |
| D019 | D028 ~ | `country_name(country)` | its name |
| D04F | D072 ~ | `city_name(city)` | its name |
| D0BB | D106 ~ | `country_byte_9(country)` | byte 9 of its data in the ROM |
| D0E6 | D131 ~ | `city_neighbours(city, where)` | copies 7 bytes: the cities next to it |
| D10B | D157 ~ | `city_fact(city, n, map)` | a byte from the ROM; n = 1 and 2 are x and y on a map |
| D17A | D1CA ~ | `person_fact(person, n)` | a byte from the ROM |
| D1C4 | D212 | `second_page` | see above |
| D25C | D2AA | `count_7D14()` | how many of the 16 bytes at $7D14 are 1 |
| D27F | D2CD ~ | `open_text_window(n)` | clears text window n and sets its edges and the place of the text (list at $F4:AD4E) |
| D383 6502 | D3D1 6502 | `unlock_ram` | see above |
| D38D 6502 | D3DB 6502 | `raise_grade(where, n)` | makes grade n (2 bits) in a byte one better; 0 if it is already the best |
| D402 6502 | D450 6502 | `city_soldiers(city)` | adds the soldiers of all people there |
| D43B 6502 | D489 6502 | `list_length` | see above |
| D460 6502 | D4AE 6502 | `bits` | see above |
| D47C 6502 | D4CA 6502 | `list_append` | see above |
| D4CD 6502 | D51B 6502 | `list_remove` | see above |
| D53C 6502 | D58A 6502 | `city_group(city)` | which of the four lists at $DF58 has this city; 255 if none |
| D69D 6502 | D6EB 6502 | `random_step` | see above |
| D7B0 6502 | D7FE 6502 | `random_seed` | see above |
| E003 | E003 | `run_bank(bank, second)` | starts a part of the game with a second bank next to it |
| E025 | E025 | `start_screen()` | sprites, black colours and first values of the memory |
| E075 | E075 ~ | `load_scenario(n)` | copies the values of scenario 1, 2 or 3 into memory |
| E0B3 | E09C | `run_F0()` | starts the part in the banks $F0 and $F4 |
| E0C3 | E0AC | `run_EF()` | starts bank $EF |
| E0D2 | E0BB | `run_EA()` | starts the banks $EA and $EB |
| E0E2 | E0CB | `restart_EF()` | clears $6FEB and starts bank $EF |
| E0F5 | E0DE | `run_E1()` | starts the banks $E1 and $E2 |
| E105 | E0EE | `run_F1()` | starts the banks $F1 and $F2 |
| E115 | E0FE | `after_part()` | looks at $6FEB and starts bank $EF or $F0 if it is set |
| E155 | E13E | `start_banks()` | sets the four banks at the beginning |
| E1B8 | E1A1 | `fill_call()` | only calls fill; not used |
|  | CA9B | `ask_sure_must()` | writes the question of ask_sure and calls ask_yes_no_must; only in the Japanese game, and not used |

## Three Kingdoms II, Sangokushi II

Records: person = 21 bytes from $6031, province = 25 bytes from $73F4, ruler = 34 bytes from $71D4; one more in Sangokushi II.

| Three Kingdoms II | Sangokushi II | Name | What it does |
|---|---|---|---|
| C003 | C01F | `name_error()` | writes "bno get err": a person without a number for his name. For the programmers |
| C019 | C035 | `person_fact_b(person, n)` | byte n of the person's 9 bytes in the ROM, or of the player's own ruler |
| C05F | C07B | `person_fact_w(person, n)` | a word of them (n = 0 or 1) |
| C0C1 | C0DD | `person_fact_c(person, n)` | the byte before that word |
| C234 | C1D0 | `province_place(province, n)` | x (0) or y (1) on the map |
| C272 | C20E | `province_fact(province, n)` | one of four bytes from the ROM |
| C311 | C2E7 | `rank(person)` | 0 ruler, 1 first person of a province, 2 the one in bytes 4-5 of the ruler, 3 other, 4 serves nobody |
| C34D | C323 | `arms_percent(person)` | arms x 100 / soldiers, at most 100; 100 without soldiers |
| C371 | C347 | `arms_per_soldier(person)` | arms / soldiers, at most 100; 100 without soldiers |
| C400 | C3D6 | `locate_y` | see above |
| C41D | C3F3 | `locate_safe_2(x, y)` | only calls locate_safe |
| C429 | C3FF | `locate_x_2(x)` | only calls locate_x |
| C434 | C40A | `locate_y_2(y)` | only calls locate_y |
| C43F | C415 | `text_colour_2(n)` | only calls text_colour |
| C6AE | C684 | `digits(&where, n)` | writes the digits of n as the numbers 0-9; the answer is how many |
| C6DE | C6B4 | `print_big_number(width, n)` | a number in big digits |
| C86E | C844 | `draw_text_cursor` | see above |
| C896 | C86C | `marks_off()` | takes the blinking marks off the map |
| C8B3 | C889 | `marks_begin()` | keeps what is under the marks of the one or two chosen provinces |
| C917 | C8ED | `draw_mark(province, n)` | draws such a mark, or what was under it |
| C958 | C92E | `marks_blink()` | the other picture of the marks |
| CC5E | CC34 | `ask_yes_no_here()` | yes or no on the same line: ask_yes_no(1) |
| CC69 | CC3F | `ask_yes_no_below()` | yes or no on the next line: ask_yes_no(0) |
| CCEB | CCC1 | `wait_while` | see above |
| CE8A | CE60 | `push_screen` | see above |
| CF2C | CF02 | `pop_screen` | see above |
| CF98 | CF6E | `show_page` | see above |
| CFAD | CF83 | `second_page_on(colours)` | keeps the whole screen and goes to the second page |
| CFE3 | CFB9 | `second_page_off()` | comes back |
| D002 | CFD8 ~ | `keep_colours()` | keeps the 32 colours |
| D033 | D009 | `colours_back()` | sets them again |
| D183 | D158 | `random_2(n)` | only calls random |
| D191 | D166 ~ | `sound_2_wait()` | sound 2, then time to read |
| D1A2 | D17B ~ | `sound_1_wait()` | sound 1, then time to read |
| D1B3 | D190 | `province_song(province)` | plays the song of the province, again and again |
| D1E4 | D1C1 | `battle_song()` | plays the song 5 places after the one of the province at $7BF2 |
| D218 | D1F5 | `set_palette` | see above |
| D24F |  | `print_entry(n)` | writes text n of a list in bank $FA |
| D33B | D2D8 | `forget_screens()` | empties the memory of push_screen and the list of open windows |
| D371 | D30E | `draw_date` | see above |
| D3C9 | D37B | `locate_in(x, y)` | the place of the text, counted from the corner of the window that is open |
| D3EF | D3A1 | `locate_x_in(x)` | only x |
| D407 | D3B9 | `locate_y_in(y)` | only y |
| D41F | D3D1 | `menu_in(...)` | menu with its place counted from that corner |
| D48B | D43D | `person_is_free(person)` | 1 if neither of the two next tests is true |
| D4A6 | D458 | `person_3_clear(person)` | 1 if the lower half of byte 3 is 0; lists show the others in colour 1 |
| D4B9 | D46B | `person_15_set(person)` | 1 if byte 15 is not 255 |
| D4CE | D480 | `is_delegated(province)` | bit 2 of byte 16: the player does not give the orders himself |
| D4E2 | D494 | `ruler_is_player(ruler)` | 1 if a player has this ruler |
| D4FC | D4AE | `has_advisor(ruler)` | 1 if the person in bytes 2-3 of the ruler's record leads the same list and byte 15 is 255; the map shows the province in another colour. The meaning is not sure |
| D524 | D4D6 | `is_ally(ruler, ruler)` | 1 if the bit of the second one is set in bytes 10-11 of the first |
| D541 | D4F3 | `person_2_bit_0(person)` | bit 0 of byte 2; lists show these people in colour 3 |
| D554 | D506 | `province_16_bit_7(province)` | bit 7 of byte 16 |
| D56A | D51C | `is_in_province(person, province)` | 1 if the person is in its list |
| D5A0 | D552 | `is_unowned(province)` | 1 if no ruler owns it |
| D5B3 | D565 ~ | `is_ruler(person)` | 1 if the person is a ruler himself |
| D63C 6502 | D6CB 6502 | `unlock_ram` | see above |
| D646 6502 | D6D5 6502 | `hide_sprites` | see above |
| D8A3 6502 | D932 6502 | `ruler_of_person(person)` | the record of his ruler, from byte 7; 0 if he has none |
| D8BA 6502 | D949 6502 | `ruler_of_province(province)` | the record of its ruler, from byte 14; 0 if it has none |
| D92F 6502 | D9BE 6502 | `list_length` | see above |
| E003 | E003 | `two_far_calls()` | the first routine after Reset: two calls into other banks |
| E00F | E00F | `run_E0()` | starts bank $E0 |
| E037 | E037 | `run_F2()` | starts bank $F2 |
| E04C | E04C | `call_E0()` | the same as run_E0, then back to the old banks |
| E07B | E07B | `call_EF()` | starts bank $EF and comes back |
| E0B4 | E0B4 | `call_E8()` | starts bank $E8, then run_E0 |
| E1B4 | E1A9 | `list_6502` | see above |
| E1C6 | C2BB | `ruler_number(ruler)` | its number |
| E1D4 | C2C9 | `province_number(province)` | its number |
| E1E2 | C2D7 | `province_record(n)` | address of province n |
| E1F2 | C003 | `clear_page_0()` | empties the first screen page |
| E200 | C011 | `clear_page_1()` | empties the second one |

## Nobunaga's Ambition II, Sengoku Gunyuuden

Records: person = 14 bytes from $6AD8, fief = 25 bytes from $604D, daimyo = 46 bytes from $6403.

| Nobunaga's Ambition II | Sengoku Gunyuuden | Name | What it does |
|---|---|---|---|
| C115 | C115 | `list_6502` | see above |
| C5C4 | C5C4 | `hide_first_8()` | hides the sprites 0 to 7 |
| C8B5 | C8B5 | `both_buttons` | see above |
| C8C0 | C8C0 | `draw_text_cursor` | see above |
| CD80 | CD80 | `locate_y` | see above |
| CD9E | CD9E | `sound_a_or_b` | see above |
| CE72 | CE72 | `wait_while` | see above |
| CEDA | CEDA | `list_fiefs_if(test, list)` | the numbers of the fiefs for which a given test is true; the answer is how many |
| CF20 | CF20 | `fief_neighbours(fief, where)` | the fiefs next to it, up to 7 |
| CF75 | CF75 | `relation(daimyo)` | byte 5 + n of his record, n = his own number: the number that the map uses for his colour |
| CF92 | CF92 | `draw_face(x, y, special)` | the portrait with number [$78DB], 5 x 6 tiles |
| CFDE | CFDE | `draw_face_parts(x, y)` | a portrait put together from parts; the bits of [$78DB] say which |
| D2B4 | D221 ~ | `person_fact(person, where, n)` | one of six bytes from the ROM |
| D311 | D27C | `message_window()` | clears the message window; text begins in its second line |
| D32C | D297 | `message_window_top()` | the same; text begins in the first line |
| D347 | D2B2 | `message_window_16()` | the same, with row 16. Nobody calls it |
| D362 | D2CD | `side_window()` | clears the window on the right |
| D374 | D2DF | `side_window_2()` | the same once more |
| D386 | D2F1 | `rank_text(n)` | one of three texts, 0 for more |
| D3A7 | D312 | `for_all_fiefs()` | calls the empty routine nothing_3 for each fief |
| D3E1 | D34C | `print_centred(text, x, y, width)` | writes a text in the middle of a width |
| D400 | D36B | `corner_picture(n)` | 7 x 4 tiles in the lower right corner, if [$603A] is on |
| D42C | D397 | `corner_picture_off()` | clears that corner, or the message window |
| D453 | D3BE | `person_side_window(person)` | the side window with a portrait |
| D46C | D3D7 | `forget_two(?, where, where)` | -1 into two words; not used |
| D478 | D3E3 | `nothing_4` | see above |
| D47E | D3E9 | `push_screen` | see above |
| D521 | D48C | `pop_screen` | see above |
| D604 6502 | D56F 6502 | `is_ready(person)` | 1 if bit 5 and not both of the bits 3 and 6 are set in byte 13; the sentence is read from the code, the use is not worked out |
| D622 6502 | D58D 6502 | `fief_people(fief, what)` | 0: how many people are there, 1: the sum of their byte 10 |
| D694 6502 | D5FF 6502 | `list_fief_people(fief, list)` | the people there, the one in charge first; the answer is how many |
| D702 6502 | D66D 6502 | `is_own_fief(fief)` | 1 if it belongs to the daimyo at $6033, whose turn it is |
| D733 6502 | D69E 6502 | `is_enemy_fief(fief)` | 1 if it belongs to another daimyo |
| D74C 6502 | D6B7 6502 | `fief_number(fief)` | its number |
| D75F 6502 | D6CA 6502 | `daimyo_number(daimyo)` | its number |
| D772 6502 | D6DD 6502 | `fief_record(n)` | address of fief n |
| D781 6502 | D6EC 6502 | `daimyo_record(n)` | address of daimyo n |
| D790 6502 | D6FB 6502 | `person_record(n)` | address of person n |
| D79F 6502 | D70A 6502 | `daimyo_person(n)` | the person who is daimyo n |
| D7B4 6502 | D71F 6502 | `fief_data(fief)` | address of its 30 bytes in the ROM |
| D7D1 6502 | D73C 6502 | `is_daimyo(person)` | bit 2 of byte 13 |
| D7DC 6502 | D747 6502 | `daimyo_is_player(daimyo)` | bit 2 of byte 45 |
| DADF 6502 | DA4A 6502 | `copy_saved(check, from bank, to bank, from, to, n)` | copies a saved game and checks or writes its sum and "KOEI" |
| E003 | E003 | `check_victory()` | 1 owner for all 38 fiefs: starts the end of the game |
| E070 | E070 | `after_turn()` | looks at the switches in $6037 and starts the end or a new game |
| E20E | E20E | `list_6502_2()` | a second list of that kind |
| E220 6502 | E220 6502 | `unlock_ram` | see above |
| E22A 6502 | E22A 6502 | `hide_sprites` | see above |
| E291 6502 | E291 6502 | `write_extra(x, y, width, height, from)` | writes tiles into the extra memory of the MMC5 |

## Bushou Fuuun Roku

Records: region = 32 bytes from $6007, daimyo = 32 bytes from $6698, person = 13 bytes from $6C98, treasure = 3 bytes from $6608.

| Bushou Fuuun Roku | Name | What it does |
|---|---|---|
| C003 | `crash_screen` | see above |
| C039 | `start_values()` | copies the first values of the memory from bank $E3 |
| C0B6 | `list_6502` | see above |
| C57C | `say(text, n)` | writes a text and plays one of three sounds |
| C5A6 | `say_and_wait(text)` | writes a text with its ending, then waits or until a button |
| C5C2 | `say_0(text)` | writes a text with its ending and plays the first sound |
| C5D5 | `say_1(text)` | the second sound |
| C5E8 | `say_2(text)` | the third sound |
| C5FB | `say_name(how, text, person)` | the name of a person and a text, with the waiting time in the upper half of how |
| C686 | `wait_mark()` | the blinking mark at the end of a text, until all buttons are up and one is down |
| CA50 | `input_number_shown(lowest, highest)` | writes the two limits, then input_number |
| CA9C | `draw_text_cursor` | see above |
| CB68 | `ask_masuka(text)` | writes a text, adds the ending of a question, and asks yes or no |
| CBD1 | `locate_y` | see above |
| D6A3 6502 | `random_step` | see above |
| D7B6 6502 | `random_seed` | see above |
| D80F | `message_at_bottom(text)` | clears the lower window and writes a text there |
| D85B | `affinity_distance(a, b)` | how far apart two people are in value 7, at most 15 |
| D87D | `region_byte_5(region)` | byte 5 of its data in the ROM |
| D8BA | `treasure_name(treasure)` | its name |
| D902 | `count_if(test, list)` | how many people in a list pass a given test |
| D920 | `count_named(list)` | how many pass the test at $E15D |
| D960 | `list_men(list)` | the men of all people in a list / 100 |
| D99B | `same_group(a, b)` | 1 if value 10 of two people is the same and not 0 |
| D9BE | `kinship(a, b)` | 1 for the same family name, + 2 for same_group |
| DA00 | `new_loyalty(person, region, prisoner)` | the loyalty of someone who changes sides: from affinity and kinship |
| DAC0 | `sound_28()` | sound effect 28 |
| DACC | `sound_26()` | sound effect 26 |
| DAD8 | `sound_27()` | sound effect 27 |
| DAE4 | `run_CF()` | starts bank $CF |
| DB02 | `run_CE()` | starts bank $CE, and $CF if it asks for it |
| DB40 | `person_dies(person)` | a daimyo's death is kept for later; for others the record becomes free |
| DB6C | `leave_region(person, how)` | takes a person out of the lists of his region |
| DB9C | `enter_region(region, person)` | puts the person in front of the list at bytes 2-3 |
| DBC1 | `clear_flags(person)` | bit 6 of byte 8 and bit 5 of byte 7 |
| DBDB | `clear_flags_2(person)` | the same and bits 4-5 of byte 8 |
| DBF0 | `move_person(region, person)` | leave_region and enter_region |
| DC07 | `person_value(person, n)` | value n of a person: 0-2 and 3-4 abilities, 5 loyalty, 6, 7, 8 men, 9 age, 10 group, 11 |
| DC72 | `give_treasures(from, to)` | everything that the first one has goes to the second |
| DCAC | `set_first(region, person)` | puts a person in charge of a region; the old one goes back into the list |
| DD0A | `alliance(a, b, what)` | the bit for two daimyos: 0 sets it, 1 clears it, 3 reads it |
| DDA4 | `region_of(person)` | the region where he is; 0 if nowhere |
| DDE7 | `change_relation(a, b, how)` | 1: one better, 2: one worse |
| DE68 | `relation(a, b)` | 0 to 15 for two daimyos; 255 if that makes no sense |
| DED1 | `relation_up(a, b)` | one better, if below 15 |
| DEE9 | `relation_down(a, b)` | one worse, if above 0 |
| DF01 | `region_memory(write)` | copies the 44 bytes of the region at $7D1C from or to the second RAM bank |
| DF6A 6502 | `person_start(person, n)` | a byte of the person's data in the ROM, from byte 11 on |
| DF81 6502 | `person_face(person, n)` | byte 16 (0), byte 17 (1) or the word at 18 (2) of that data: the portrait |
| DFA7 6502 | `region_data(region)` | address of its data in the ROM |
| DFE4 6502 | `daimyo_of(person)` | the daimyo he serves, from byte 11 |
| E004 6502 | `region_record(n)` | address of region n |
| E020 6502 | `list_before(list, record)` | the record before this one in a list |
| E08C 6502 | `person_men(person)` | his men, from the second RAM bank |
| E0A8 6502 | `set_person_men(person, n)` | writes them |
| E106 6502 | `set_data_bank(bank)` | switches to a bank; 0 = the one with the data of the scenario |
| E120 6502 | `last_of(list)` | the last record of a list |
| E151 6502 | `troop_kind(person)` | bits 0-1 of a byte of the person |
| E15D 6502 | `is_named(person)` | the test of count_named: he has a record of his own in the ROM |
| E17C 6502 | `any_region_31()` | 1 if a region has bit 7 in byte 31 |
| E1A2 6502 | `daimyo_is_player(daimyo)` | 1 if a player has him |
| E1C1 6502 | `person_bit_4(person)` | bit 4 of the same byte |
| E1FA 6502 | `is_daimyo(person)` | 1 if the person is a daimyo |
| E210 6502 | `person_bit_3(person)` | bit 3: the lists show a mark, and his treasures go to the winner |
| E21A 6502 | `person_bit_2(person)` | bit 2: the lists show another mark |
| E224 6502 | `begins_with(text, start)` | 1 if the text begins with the other one; kinship compares family names with it |
| E23E 6502 | `is_in_region(region, person)` | 1 if the person is there |
| E26C 6502 | `region_of_entry(entry)` | the lower 7 bits of byte 2 |
| E27E 6502 | `region_of_entry_2(entry)` | the same as the address of that region |
| E288 6502 | `clear_troop_kind(person)` | bits 0-1 of that byte to 0 |
| E290 6502 | `free_person(person)` | makes the record free for somebody new |
| F27F 6502 | `fill_rising` | see above |

## Genchou Hishi (Genghis Khan II)

Records: country = 42 bytes from $6B18, ruler = 7 bytes from $7082, people of a country = 2 x 26 bytes from $601F.

| Genchou Hishi | Name | What it does |
|---|---|---|
| C003 | `crash_screen` | see above |
| C039 | `run_C4()` | starts bank $C4 |
| C048 | `one_owner()` | the ruler of all countries, 255 if there are more |
| C079 | `check_end()` | 1 if the game is over; $7498 says how |
| C0D6 | `forget_windows()` | sets three pointers back to their start |
| C1BF | `sound_25()` | sound effect 25 |
| C1CB | `sound_26()` | sound effect 26 |
| C1F8 | `swap_memory(a, b, n)` | changes n bytes with each other |
| C21E | `text_add_number(text, n)` | puts a number at the end of a text |
| C2D4 | `read_decimal(text)` | the number at the start of a text, after spaces |
| C3B8 | `read_byte_DF(address)` | a byte; from $A000 on it comes from bank $DF |
| C3DF | `read_byte_F9(address)` | the same with bank $F9 |
| C406 | `read_word_DF_2(address)` | like read_word_DF |
| C429 | `text_from_DF(text)` | copies a text from bank $DF into memory |
| C451 | `read_word_DF(address)` | a word, like read_byte_DF |
| C474 | `country_data(country)` | address of its 7 bytes in the ROM, for the scenario that is played |
| C492 | `word_15(record)` | word 15 of the data that the first word points to, bank $F8 |
| C4AA | `list_6502` | see above |
| C5DF | `locate_y` | see above |
| CDDC | `test_box(format, ...)` | writes a line in a box, waits for a button, and puts the screen back. For the programmers |
| CEE1 | `draw_text_cursor` | see above |
| CF63 | `text_edges_all()` | texts can use the whole width |
| CF72 | `ask_yes_no_2()` | only calls ask_yes_no |
| CF7B | `wait_blink_2()` | only calls wait_blink |
| CF84 | `print_in_window(text)` | print_kanji between the columns 21 and 28 |
| CF99 | `printf_in_window(format, ...)` | the same with numbers |
| CFAE | `locate_in_window(x, y)` | the place of the text, counted from 21, 28 |
| D0FA 6502 | `give_from(&to, &from, n)` | not worked out: changes the first word with a limit and takes the same from the second |
| D15A 6502 | `add_percent(&byte, n, highest)` | adds to a byte, with a limit |
| D1BC 6502 | `add_random(&word, n)` | the word, changed by a random part |
| D22F | `text_or_nothing(text)` | the text, or an empty one for 0 |
| D23E | `person_23_low(person)` | bits 0-1 of byte 23 |
| D24E | `person_22_high(person)` | bits 5-7 of byte 22 |
| D2AC | `country_6_middle(country)` | bits 2-4 of byte 6 of its data |
| D2C6 | `country_6_high(country)` | bits 5-7 |
| D2E1 | `country_neighbours(country)` | the up to 5 countries next to it, at $7861 |
| D2FD | `country_17(country)` | address of byte 17 |
| D306 | `people_of(country)` | address of its 2 x 26 bytes |
| D346 | `player_record(ruler)` | address of the 338 bytes that only a player's ruler has; 0 for others |
| D377 | `player_people(ruler)` | the 8 x 26 bytes in it |
| D389 | `player_208(ruler)` | its part from byte 208 on |
| D39E | `player_318(ruler)` | its part from byte 318 on |
| D3B3 | `name_from_F8(record)` | the name that the first word points to, bank $F8 |
| D3DD | `bits_3(record)` | bits 2-4 of byte 3 |
| D3ED | `relation_place(a, b)` | address of the byte for two rulers |
| D430 | `relation(a, b)` | the lower half of that byte; 0 for the same ruler |
| D450 | `add_country(country, ruler)` | puts a country in front of the ruler's list |
| D46B | `remove_country(country)` | takes it out again |
| D4A6 | `swap_people(a, b)` | changes two records of 26 bytes with each other |
| D4B4 | `take_person(to, from)` | moves such a record; the old place is free |
| D4CA | `list_player_people(where, ruler, which)` | the addresses of those of a kind; the answer is how many |
| D567 | `country_35_bit_1(country)` | bit 1 of byte 35 |
| D573 | `country_35_bit_2(country)` | bit 2 of byte 35 |
| D6E5 6502 | `bits` | see above |
| D706 6502 | `set_bits(where, n, mask)` | writes n into the bits of the mask |
| D7A1 6502 | `same_text(a, b)` | 1 if two texts are the same |
| D7D3 6502 | `random_step` | see above |
| D8E6 6502 | `random_seed` | see above |
| ED40 6502 | `fill_rising` | see above |
| ED9A 6502 | `start_read(...)` | system function 3 with its arguments |

## Ishin no Arashi

Records: person = 15 bytes from $6005 (0-200), domain = 6 bytes from $7999 (0-22); the numbers 201-246 mean places, two for each.

| Ishin no Arashi | Name | What it does |
|---|---|---|
| C7A2 | `locate_y` | see above |
| C839 | `both_buttons` | see above |
| C844 | `draw_text_cursor` | see above |
| CA4C | `menu_2(text, x, y, n, step, width, B allowed)` | another menu, without the separate number of places that menu has. Not worked out further |
| CEBC | `distance(a, b)` | the difference of two numbers, without sign |
| CEF2 | `list_6502` | see above |
| CF46 | `wait_while` | see above |
| CFB4 | `person_fact(person, where, n)` | one of four bytes of a person from the ROM |
| D006 | `person_face(person, where, n)` | bytes 7-8 (1) or byte 9 (2) of the face that belongs to the person |
| D056 | `domain_fact(n, where, what)` | one of three bytes of a domain from the ROM |
| D09F | `table_AF5C(row, column)` | a byte from a table with 10 columns |
| D0BF | `table_B042(n)` | a byte from a list |
| D0DB | `table_B081(row, column)` | a byte from a table with 2 columns |
| D0FA | `table_B091(row, column)` | a byte from a table with 3 columns |
| D11A | `person_post(person)` | 0 to 20, from word 8: which post or title he has |
| D1A6 | `domain_people(domain)` | fills the list at $7C8D with people of a kind from byte 2 of the domain's data; the answer is the first one |
| D1CA | `place_or_table(n)` | n up to 30, else a byte from table_B081 |
| D1EA | `is_in_7A2F(n)` | 1 if n is one of the five numbers there |
| D20D | `opinion_of(person, who)` | what he thinks of one of three others he knows; 0 if he does not know him |
| D301 | `flash_text(text)` | writes a text, waits, and covers it again |
| D35B | `message_window()` | clears the message window; text begins there |
| D376 | `message_window_new()` | the same, and hides all sprites |
| D391 | `right_window()` | clears the window at the lower right |
| D3AB | `print_name_part(person, first)` | writes the family name (0) or the first name (1) |
| D44D | `print_person_at(x, y, person)` | the whole name at a place |
| D471 | `print_person(person)` | the whole name at the place of the text |
| D487 | `print_place(n, ending)` | the name of a place, with or without its ending |
| D4BC | `post_name(where, n)` | copies the name of a post |
| D4D7 | `person_title(person)` | place and post of a person |
| D585 | `text_B776(n)` | copies one of a list of names with 9 letters |
| D5A5 | `clear_main_window()` | the upper part of the screen |
| D5DD | `push_screen` | see above |
| D67B | `pop_screen` | see above |
| D6E2 | `open_window(x, y, width, height)` | keeps what is there and remembers the place |
| D724 | `close_window()` | puts the last one back; 0 if there is none |
| D769 | `is_on_our_side(person)` | 1 for the person at $7A2A and those who think more than 79 of him, if they may be used |
| D88C | `sound_a_or_b` | see above |
| D928 | `sound_3_times()` | one sound three times |
| D946 | `sound_DFE3()` | one sound |
| D959 6502 | `count_bytes(list)` | how many numbers stand before the 255 |
| D974 6502 | `list_without(list, n)` | takes the number n out of such a list |
| D999 6502 | `only_people(list)` | keeps the numbers below 201 |
| D9BE 6502 | `only_places(list)` | keeps the numbers from 201 to 246 |
| D9E7 6502 | `people_at(place, list)` | the numbers of everybody there; the answer is how many |
| DA08 6502 | `high_digit(n)` | the upper half of a byte |
| DA17 6502 | `person_record(n)` | address of person n |
| DA30 6502 | `record_6C56(n)` | address of 8 bytes for each person or place |
| DA49 6502 | `domain_record(n)` | address of domain n |
| DA62 6502 | `record_6BCC(n)` | address of one of 46 records of 3 bytes |
| DA7B 6502 | `opinions_of(person)` | address of his 7 bytes: three pairs of person and opinion |
| DA94 6502 | `place_number(n)` | (n - 201) / 2 |
| DAA8 6502 | `is_person(n)` | 1 for 0 to 200 |
| DAB3 6502 | `is_place(n)` | 1 for 201 to 246 |
| DAC2 6502 | `bit_7_of_6C56(n)` | bit 7 of byte 7 there |
| DAD0 6502 | `bit_2_of_6C56(n)` | bit 2 of byte 7 there |
| DBC5 6502 | `list_by_bits(bits, where)` | writes the numbers that fit the bits into a list, 255 at the end |
| DDEB 6502 | `fill_rising` | see above |
| E179 6502 | `unlock_ram` | see above |
| E183 6502 | `hide_sprites` | see above |

## Famicom Top Management

Records: company = 98 bytes from $65FB.

| Top Management | Name | What it does |
|---|---|---|
| C983 | `text_area` | see above |
| C9A7 | `text_cursor` | see above |
| CFE5 | `letter_tile` | see above |
| D393 | `wait_press_at(x, y)` | shows the cursor there and waits for a button |
| D3B2 | `tile_address` | see above |
| D3C4 | `sys_bank` | see above |
| D48C | `smaller_long(a, b)` | the smaller of two 32 bit numbers |
| D4BB | `larger_long(a, b)` | the larger of two 32 bit numbers |
| D4D9 | `window_colours` | see above |
| D506 | `new_screen` | see above |
| D542 | `ask_yes_no_cancel` | see above |
| D5A5 | `frame(left, top, right, bottom)` | draws a frame |
| D63B | `hide_sprites_6()` | hides the sprites 6 to 29 |
| D661 | `sprite_picture(n, x, y)` | draws a picture of sprites, with its tiles and colours |
| D6FD | `title_picture()` | the picture of the company, with song 6 |
| D852 | `clear_question()` | clears the window of save_game |
| D86C | `save_game(n)` | asks where to save, shows what is there, and saves |
| DB8D | `print_lines(x, y, n, list)` | writes n texts below each other |
| DBB4 | `pick_line(x, y, n, ?, step)` | cursor over n lines; the answer is 0 to n - 1, or -1 for B |
| DC34 | `pick_line_1(x, y, n, ?)` | pick_line with 1 as step |
| DC43 | `pick_line_0(x, y, n, ?)` | pick_line with 0 |
| DC52 | `press_any_button` | see above |
| DC62 | `mix_5(where)` | the numbers 0 to 4 in a random order |
| DCA2 | `demand_graph(product, x, ?, ?)` | the demand of twelve months as columns |
| DEF5 | `window_base(x)` | the background of company_window |
| DF24 | `company_window(company, x)` | the sheet of a company: capital, costs, sales |
| E1DB | `company_window_2(company, x)` | a second sheet |
| E3EB | `price_list(product)` | price and quality of all companies |
| E4C1 | `read_number_2(&text)` | the same as read_number, for format_2 |
| E4F0 | `number_to_text_2(&where, n)` | writes a 32 bit number with sign |
| E586 | `make_marks()` | makes the tiles for voice marks |
| E5F2 | `letter_tile_2(c)` | letter_tile for the second set of letters |
| E6A2 | `print_2(text)` | print with that set, a line at a time |
| E736 | `format_2(format, ...)` | format for print_2 |
| E890 | `box(left, top, right, bottom)` | frame, and the text area in it |
| E8C0 | `open_box(left, top, right, bottom)` | keeps the screen there, then box |
| E902 | `close_box(left, top, right, bottom)` | puts the screen back |
| E92C | `clear_area(left, top, right, bottom)` | empties a part of the screen |

## Nobunaga's Ambition, Zenkoku Ban

Records: fief = 26 bytes from $7001, daimyo = 7 bytes from $752F; $6F5F = the fief whose turn it is, $6F63 = the other one, $6D9D = 17 or 50 fiefs.

| Nobunaga's Ambition | Zenkoku Ban | Name | What it does |
|---|---|---|---|
| CA03 | CA03 | `run_10(n)` | keeps n and calls bank 10 |
| CA65 | CA65 | `is_digit` | see above |
| CAF0 | CAF0 | `find_byte(where, c, n)` | the address of c in n bytes; 0 if it is not there |
| CB11 | CB11 | `is_small_letter(c)` | 1 for a to z |
| CBA4 | CBA4 | `sys_rambank` | see above |
| CBB1 | CBB1 | `sys_bankcall` | see above |
| CBBD | CBBD | `sys_copy` | see above |
| CC35 | CC35 | `sys_swap` | see above |
| CC42 | CC42 | `sys_window` | see above |
| CC54 | CC54 | `sys_draw` | see above |
| CC69 | CC69 | `clear_info_window()` | the window on the right |
| CC89 | CC89 | `clear_message()` | the message window; text begins there again |
| CCBA | CCBA | `clear_corner()` | the lower right corner |
| CCD1 | CCD1 | `clear_top_line()` | row 3 |
| CCE1 | CCE1 | `clear_bottom_line()` | row 26 |
| CCF9 | CCF9 | `clear_wide_window()` | the window from row 4 to 19; not used |
| CD20 | CD20 | `new_screen` | see above |
| CDCA | CDCA | `letter_tile` | see above |
| CF5D | CF4A | `clear_attributes` | see above |
| CF6A | CF57 | `sys_windowcolour` | see above |
| CF7C | CF69 | `sys_tiles` | see above |
| CF8B | CF78 | `sys_colour` | see above |
| CF98 | CF85 | `number_in_base(&where, n, base)` | writes a number with any base up to 16; the answer is how many digits |
| D29D | D261 | `text_cursor` | see above |
| D2F9 | D2BD | `clear_left_window()` | the window on the left |
| D309 | D2CD | `clear_left_bottom()` | the lower left corner |
| D31A | D2DE | `wait_clear_left()` | time to read, then clear_left_bottom |
| D351 | D315 ~ | `ask_yes_no_b(text)` | Left answers 1, Right 0, B 2; writes the arrow |
| D3A7 | D36D ~ | `ask_y_n()` | writes "(Y/N)?" and asks; 1 or 0 |
| D5E9 | D5AF | `input_number_shown(lowest, highest)` | writes the two limits, then input_number |
| D609 | D5CF | `press_any_button` | see above |
| D628 | D5EE | `one_player_left()` | 1 if only one fief that counts is left and $6E09 is below 8 |
| D677 | D63D | `print_year()` | the year |
| D687 | D64D | `print_season()` | the season |
| D766 | D72C | `wait_clear()` | time to read, then clear_message |
| D772 | D738 | `owner(fief)` | the daimyo who owns it |
| D77E | D744 | `own_daimyo()` | the owner of the fief whose turn it is |
| D78B | D751 ~ | `print_lord_comma(fief)` | "Lord", the name, and a comma |
| D7AF | D76F ~ | `print_lord(fief)` | "Lord" and the name in the next line |
| D7CD | D78D | `daimyo_record(n)` | address of daimyo n |
| D7DA | D79A | `daimyo_of_fief(fief)` | the record of its owner |
| D7EA | D7AA | `own_daimyo_record()` | the record of the daimyo whose turn it is |
| D7F7 | D7B7 | `check_people(fief)` | no output any more: loyalty and wealth become 0 |
| D815 | D7D5 | `check_men(fief)` | no men any more: morale, skill and arms become 0 |
| D836 | D7F6 | `check_fief(fief)` | puts all numbers of a fief and its daimyo back into their limits |
| D8BA | D87A | `gain(gold, now, other)` | how much a value grows for an amount of gold; less the more there is |
| D8F2 | D8B2 | `gain_loyalty(fief, gold)` | the same for loyalty |
| D919 | D8D9 | `gain_wealth(fief, gold)` | the same for wealth |
| D940 | D900 | `give_gold(fief, gold)` | adds both |
| D962 | D912 | `set_flag_7()` | sets bit 7 of $6DA1 |
| D972 | D922 | `is_sick(fief)` | its daimyo's byte at $6DD4: he is ill |
| D982 | D932 | `is_8_in_6E09()` | 1 if the word there is 8 or more |
| D98D | D93D | `leader_state(fief)` | its byte at $6CF7: 255 = nobody leads the fief, 0 = a player |
| D999 | D949 | `has_no_leader(fief)` | 1 if it is 255 |
| D9A9 | D959 | `is_marked()` | the byte at $6DA2 for the fief whose turn it is |
| D9B7 | D967 | `is_own(fief)` | 1 if it has the same owner as the fief whose turn it is |
| D9C8 | D978 | `leader_place(fief)` | address of that byte |
| D9D3 | D983 | `print_fief_name(fief)` | its name |
| D9E5 | D995 | `is_bit_7_of_6F65(fief)` | bit 7 of the byte at $6F65 |
| D9F7 | D9A7 | `army_text(fief)` | one of three texts, by the byte at $7B79 |
| DA24 | D9D4 | `mix(a, b, men b, men a, highest)` | average of two values by the number of men |
| DA4F | D9FF | `set_relation_70()` | writes 70 for the two fiefs at $6193 |
| DA7D | DA2D | `set_relation_90()` | writes 90 for their daimyos |
| DAAB | DA5B | `fief_neighbours_2(fief)` | copies the up to 8 fiefs next to it to $6F4F |
| DAD7 | DA87 | `neighbours_with_leader()` | the same for the fief whose turn it is, without those that nobody leads |
| DB12 | DAC2 | `is_daimyo_20()` | 1 if the other fief belongs to daimyo 20 (3 in the game with 17 fiefs) |
| DB35 | DAE5 | `count_6E09()` | $6E09 + 1, and set_flag_7 when it reaches 8 |
| DB4B | DAFB | `print_leader(fief)` | the name of the owner, if somebody leads the fief |
| DB6E | DB1E | `print_leader_or_none(fief)` | the same, or "no lord" |
| DB97 | DB47 | `new_face_2(fief)` | a random face for a new daimyo, different from all others |
| DC0E | DBBE | `daimyo_number_pool(n)` | gives a number back for later, or takes one (255) |
| DC3C | DBEC | `forget_daimyo(n)` | takes his number out of the list at $6E7F |
| DC66 | DC16 | `number_of_50(fief)` | the number of a fief in the game with 50, also in the game with 17 |
| DC88 | DC38 | `fief_cell(x, y)` | a byte from a table of 11 x 5 for the other fief |
| DCB2 | DC62 | `new_name(n)` | makes a random name for a new daimyo, different from all others |
| DD3A | DCEA | `keep_own(own, from, to)` | of a list of fiefs, only the own ones (1) or only those of others (0) |
| DD81 | DD31 | `new_values(fief)` | random values for a new daimyo; his fief loses some of everything |
| DE78 | DE28 | `side_text(fief)` | the text for who fights there: rebels or others |
| DEC1 | DE71 | `take_all_fiefs()` | the fiefs of a daimyo who lost go to the winner |
| DF3D | DEED | `winner_and_loser(winner, loser)` | drive, charm and IQ: one more for the winner, one less for the loser |
| DF73 | DF23 | `join_troops()` | morale, skill and arms of two armies become one |
| DFBC | DF6C | `limit_6D2D()` | byte $6D2D of some fiefs is at most 30 |
| DFFE | DFAE | `limit_rate(fief, army)` | moves what is above a limit from byte 2 to byte 0 of the 5 bytes at $76A9 |
| E03C | DFEC | `take_fief()` | everything that changes when a fief was won in battle |
| E1E7 | E197 | `clear_relations(fief)` | all relations of a fief to 0 |
| E21B | E1CB ~ | `new_daimyo(fief)` | "... is now fief ...'s daimyo" |
| E275 | E233 | `daimyo_killed(fief)` | "... was killed" |
| E2AF | E282 | `set_rates(fief, from)` | copies the 5 bytes of a fief at $76A9 |
| E2D6 | E2A9 ~ | `wants_a(text)` | "Lord ..., Lord ... wants a ..." |
| E315 | E2E1 | `ask_marriage()` | asks the other daimyo for a marriage pact: the gold he wants, 0 for no |
| E3A4 | E370 | `ask_pact()` | the same for a pact |
| E425 | E3F1 | `lose_all_leaders(fief)` | lose_leader for all fiefs of its owner |
| E454 | E420 | `lose_leader(fief)` | "Fief ... lost its leader" |
| E4A2 | E46E | `list_marked()` | the fiefs with a mark at $6DA2, at $6F89 |
| E4DC | E4A8 | `list_marked_of(n)` | of these only the ones of one daimyo |
| E510 | E4DC | `list_fiefs(own)` | the own fiefs (1) or those of others (0), at $6F89; the answer is how many |
| E554 | E520 | `draw_fief(fief)` | the number and owner of a fief on the map, if it is on the part that is shown |
| E5F2 | E5BE | `draw_map_part(n)` | one part of the map |
| E694 | E660 | `draw_map_here()` | the part with the fief whose turn it is |
| E6B9 | E685 | `draw_face_parts_2()` | a portrait put together from four parts |
| E80C | E7D8 | `run_14(n)` | keeps n and calls bank 14, if bit 2 of $6DA1 is set |

## Three Kingdoms, Sangokushi

Records: person = 17 bytes from $6001, province = 22 bytes from $73A7 (number 1), ruler = 48 bytes from $7107 (number 1).

| Three Kingdoms | Sangokushi | Name | What it does |
|---|---|---|---|
| C9C3 | C9C3 | `sys_tiles` | see above |
| C9D2 | C9D2 | `sys_colour` | see above |
| C9ED | C9ED | `sys_sprite` | see above |
| C9FE | C9FE | `text_cursor` | see above |
| CB70 | CB70 | `sys_draw` | see above |
| D202 | D1FA | `letter_tile` | see above |
| D313 | D2E1 | `press_any_button` | see above |
| D47C | D4BC | `sys_copy` | see above |
| D48C | D4CC | `sys_bankcall` | see above |
| D498 | D4D8 | `tile_address` | see above |
| D4AA | D4EA | `sys_window` | see above |
| D4DB | D51B | `window_colours` | see above |
| D50C | D54C | `sys_setbank` | see above |
| D519 | D559 | `sys_bank` | see above |
| D54A | D58A | `sys_swap` | see above |
| D56B | D5AB | `clear_attributes` | see above |
| D57F | D5BF | `new_screen` | see above |
| D5D2 | D612 | `person_number(person)` | his number |
| D5E0 | D620 ~ | `person_letters(person, where)` | copies the first 8 letters of his name |
| D609 | D649 | `ruler_number(ruler)` | its number, from 1 |
| D618 | D658 | `province_neighbours(province, where)` | the numbers of the provinces next to it, up to 8 |
| D634 | D674 | `list_neighbours(province, list)` | the same as addresses |
| D679 |  | `locate_right(y)` | the place of the text at column 16 |
| D686 |  | `locate_left(y)` | the same at column 3 |
| D692 | D8E9 ~ | `print_person(person)` | writes his name; the answer is how long it is |
| D6C0 |  | `print_person_2(person)` | the name in two lines |
| D720 |  | `print_region(province)` | the name of the part of China where the province is |
| D75F |  | `print_state(province)` | "State" and its number |
| D778 | D90F | `mark_state(province, n)` | puts a mark on the province on the map |
| D801 | D998 | `ruler_person(province)` | the person who rules it |
| D81A | D9B1 ~ | `print_master()` | "Master" and the name of the one whose turn it is |
| D89F | DA26 | `limit_change(now, n)` | n, or less if the sum would leave 0 to 30000 |
| D91D | DAA4 ~ | `show_owner(province, ruler)` | the flag of its ruler on the map |
| D9A6 | DB2D ~ | `draw_map_page(n)` | the whole map, with flags (1) or without |
| DA62 | DBE2 | `province_place_2(province, &x, &y)` | its place on the map |
| DA94 | DC14 | `ruler_byte_19(province)` | byte 19 of its ruler; not used |
| DAA8 | DC28 | `text_cursor_of(province)` | text_cursor with its number + 6; not used |
| DABD | DC3D | `clear_left()` | the window on the left |
| DAD2 | DC52 ~ | `clear_right()` | the window on the right; text begins there |
| DAEB | DC65 | `serves_here(province, person)` | 1 if the person is there and serves its ruler |
| DB1A | DCA1 | `keep_if(list, test)` | keeps only those in a list for whom a test is true; the answer is how many |
| DB48 | DCCF | `list_people_if(province, list, test)` | the same out of all 255 people |
| DB88 | DD0F | `count_people_of(province, ruler)` | how many people of a ruler are there |
| DBC9 | DD50 | `count_people_if(province, test)` | how many of all people pass a test |
| DBF8 | DD7F | `is_hidden_here(province, person)` | 1 if the person is there and has bit 2 in byte 7 |
| DC1D | DDA4 ~ | `print_people(list)` | writes up to 28 names in two columns |
| DC5B | DDEA | `show_people(province, test, list)` | list_people_if and print_people |
| DC76 | DE05 | `ask_line(text, n)` | lets the player choose one of these lines; -1 for B |
| DCE9 | DE78 ~ | `pick_people(...)` | "Who?": several people, one after the other |
| DD74 | DF1C | `locate_person(n)` | the place of line n of print_people |
| DD9A | DF42 | `show_and_pick(...)` | show_people and pick_people |
| DDBB | DF63 | `from_byte_16(person)` | 2500 / (byte 16 - 80) |
| DDCD | DF75 | `is_ruler_s_here(province, person, ruler)` | 1 if the person is there and serves that ruler |
| DDF2 | DF9A | `count_soldiers_of(province, ruler)` | the men of all his people there |
| DE56 | DFFE | `better_2_or_15(province)` | the higher one of byte 2 and byte 15 |
| DE70 | E018 | `ruler_n_is_player(n)` | 1 if a player has ruler n |
| DE8E | E036 | `clear_big_window()` | the window over the lower part of the screen |
| DEDD | E085 ~ | `unmark_state(province)` | takes the flag off the map |
| DF36 | E0DC | `add_gold_rice(gold, rice, province)` | adds both |
| DF4A | E0F0 | `add_gold_rice_here(gold, rice)` | the same for the province whose turn it is |
| DF59 | E0FF | `end_army(province)` | gold and rice of the army there go back to the province |
| DFB6 | E15C ~ | `new_governor(province)` | looks for the one in charge: a ruler first, then the highest sum of charm and loyalty |
| E0C4 | E269 | `is_7B89_here(province, person)` | is_ruler_s_here for the ruler at $7B89 |
| E0EB | E290 | `leaves(province, person)` | new_governor as if the person were not there |
| E10A | E2AF | `person_gone(person)` | takes a person out of the game |
| E143 | E2E8 | `enter_province(person, province, ruler)` | puts a person there, with a new loyalty |
| E1AE | E353 | `change_sides(person, province, ruler)` | leaves, then enter_province |
| E1CC | E371 | `go_free(person, province)` | the person serves nobody and is in that province |
| E1FD | E3A2 | `show_question_picture()` | a picture of 8 x 6 tiles in the lower right corner |
| E244 | E3E9 | `what_about(province, person, ruler)` | what happens to a person who was caught: gone, free, or serves the winner; a player chooses from a menu |
| E35F | E50C | `army_value(province, n)` | a number from troops, horses and the abilities of the ruler |
| E3E8 | E595 | `harvest(province, n)` | a number from value of the land, people and loyalty, at most 30000 |
| E449 | E5F6 | `keep_if_2(test, list)` | keep_if with the arguments the other way round |
| E477 | E624 ~ | `print_states(list)` | the numbers of the provinces in a list |
| E515 | E6C2 | `is_in_states(list, n)` | 1 if province n is in such a list |
| E53A | E6E7 ~ | `ask_state(list)` | lets the player type one of them |
| E5BA | E769 | `song_36_wait()` | song 36, then time to read |
| E5CB | E77A | `song_35_wait()` | song 35, then time to read |
| E61F | E7CE | `is_free_or_7905(province)` | 1 if the province is empty or belongs to the ruler at $7905 |
| E641 | E7F0 | `can_join(province)` | 1 if the province is empty or has the same ruler and there is room for a person |
| E67C | E82B | `is_enemy_next(province)` | 1 if it is next to the one whose turn it is and belongs to somebody else |
| E6A6 | E855 | `states_with_room(from, ruler, list)` | keeps the provinces of a list that a person can go to: fewer than 28 people |
| E755 | E904 | `random_of_list(list)` | one of them by chance |
| E779 | E928 | `random_way(province, ruler)` | such a province next to this one; 0 if there is none |
| E7A1 | E950 | `sort(list, n, compare)` | sorts a list with a given routine |
| E7DD | E98C | `play_7FB7(n)` | keeps n and calls bank 10, if $7F96 is on |
| E7F5 | E9A4 ~ | `face_from_parts(n, where)` | puts a portrait together |
| E9A2 | EB51 ~ | `portrait_2(person, x, y)` | draws the portrait of a person: its own, or one from parts |
| EA03 | EBB2 ~ | `draw_face_b(x, y, n)` | portrait n with the second set of tiles |
| EAA9 | EC58 ~ | `draw_face_a(x, y, n, how)` | portrait n with the first set |
| EB33 | ECE2 | `sprites_under(n)` | how many marks of the map stand under open_top(n) |
| EB51 | ED00 ~ | `open_top(n)` | a window of n lines over the top of the map |
| EBF0 | ED9F ~ | `close_top(n)` | puts the map back |
| ECCA | EE79 | `load_battle_map()` | copies the 168 bytes of the map of the province at $78A5 |
| ECEE | EE9D ~ | `draw_battle_screen(n)` | the screen of a battle |
| EDD1 | EF80 | `draw_battle_ground()` | its background |
| EE1D | EFCC | `open_list_window(n)` | the window for lists of people |
| EE51 | F000 ~ | `ask_yes_no_cancel` | see above |

## Genghis Khan (U), Genghis Khan (J)

Records: country = 83 bytes from $6DCD in the American game: 81-82 address of its governor; person = 29 or 31 bytes; $65B9 = 14 or 27 countries.

| Genghis Khan (U) | Genghis Khan (J) | Name | What it does |
|---|---|---|---|
| CB03 | CA03 | `text_edges(left, right)` | the edges for texts |
| CB11 | CA11 | `text_edges_all()` | the whole width |
| CB39 | CA39 | `whose_controller()` | 0 or 1, the controller of the player whose turn it is |
| CC7D | CB7D | `next_controller()` | clears the screen and sets the controller |
| CC94 | CB94 | `new_screen` | see above |
| CE4A | CE42 ~ | `print_wrapped(text, width)` | writes a text of up to two lines, filled with spaces |
| CF24 | CF6B | `digits_text(&where, n)` | writes the digits of n; the answer is how many |
| D0CB | D112 | `screen_place(&x, &y)` | from tiles to sprite places; outside the screen becomes 248 |
| D11F | D166 | `text_cursor` | see above |
| D3D9 | D420 | `country_flag(n, on)` | the sprite of country n on the map, or nothing |
| D41C | D463 | `country_flags()` | all of them |
| D437 | D47E | `pick_flag(list, n)` | moves the cursor from country to country; -1 for B |
| D4E6 | D52D | `ask_country(text, n, test)` | lets the player choose a country on the map for which a test is true |
| D720 | D767 | `menu_1(...)` | menu with step 1 |
| D732 | D779 | `ask_menu(text, ...)` | writes a question, then menu_1 |
| D74A | D791 | `ask_menu_window(text, ...)` | the same in a window on the left |
| D784 | D7CB | `yes_no_at(x, y)` | the small window with yes and no |
| D7D9 | D820 | `wrap(&x, &y)` | puts a place back into 32 x 30; the answer is the page |
| D822 | D869 | `wrap_both(&x1, &y1, &x2, &y2, pages)` | the same for two corners |
| D840 | D887 | `window_colours` | see above |
| D86A | D8B1 | `clear_rect(left, top, right, bottom, n)` | fills a part of the two screen pages |
| D894 | D8DB | `draw_rect(left, top, right, bottom, tiles, bank)` | draws in them |
| D8C1 | D908 | `draw_line(left, y, right, tiles, bank)` | draws one line; it can go over the edge of a page |
| D919 | D960 | `scroll_to(x, y)` | moves the screen |
| D943 | D98A | `set_16_colours(bank, list)` | sets the 16 colours of the background |
| D974 | D9BB | `is_digit` | see above |
| DBA7 | DBEE | `country_record(n)` | address of country n |
| DBB5 | DBFC | `governor(country)` | the person in bytes 81-82 |
| DBBF | DC06 ~ | `ruler_of(country)` | byte 29 of that person: the number of the ruler |
| DBCD | DC14 | `country_number(country)` | its number |
| DBDB | DC22 ~ | `player_number(n)` | which player has the ruler of country n; 255 if none |
| DC1A | DC57 | `player_of_country(country)` | the same for a record |
| DC7D | DCBA | `player_text(country)` | a text for that player, 0 if none |
| DC98 | DCD5 | `is_player_country(country)` | 1 if a player owns it |
| DCA5 | DCE2 | `ruler_name(country)` | address of the name of its ruler |
| DCB7 | DCF4 | `record_77D2(country)` | address of its 19 bytes there |
| DCC9 | DD06 | `start_word(country)` | a word from a list, only in the game with 27 countries |
| DCE5 | DD22 | `price(country, n)` | price n, changed by the rate at $7A8A |
| DD01 | DD3E | `price_90(country, n)` | 90 % of it, at least 1 |
| DD1A | DD57 | `relation_place(a, b)` | address of the byte for the relation of two countries, if one of them has a player |
| DD61 | DD9E | `relation(a, b)` | that byte; 0 without a player |
| DD75 | DDB2 ~ | `count_children(country)` | how many of the five children of the player exist (20 bytes each) |
| DDA5 | DDE2 ~ | `count_people_29(country)` | the same for the five records of 29 bytes |
| DDD6 | DE13 ~ | `governor_values(country)` | address of byte 14 of the one who decides there |
| DDF0 | DE2D ~ | `governor_kind(country)` | byte 30 of the governor: 100, 101 or 102 |
| DDFE | DE3B | `ruler_lives_here(country)` | 1 if it is 100 |
| DE0C | DE49 | `has_governor(country)` | 1 if it is 101 |
| DE1A | DE57 | `is_ruled_from_far(country)` | 1 if it is 102: the country has no governor of its own |
| DE28 | DE65 ~ | `is_enemy(a, b)` | 1 if two countries have different rulers without a pact |
| DE89 | DEBE | `neighbours_place(country)` | address of the list of countries next to it |
| DEF3 | DF28 | `map_byte_4(country)` | byte 4 of its 12 bytes at $768E |
| DF05 | DF3A | `address_34(country, n)` | address of word n from byte 34 on |
| DF11 | DF46 | `home_of(country)` | the country where its ruler lives; 0 if there is none |
| DF5A | DF8F | `home_governor(country)` | the ruler himself: the governor of that country |
| DF6A | DF9F | `check_soldiers(country)` | no soldiers any more: arms and skill become 0 |
| DF96 | DFCB ~ | `average_values(person)` | average of his six values |
| DFC1 | DFF6 ~ | `remove_person_29(country, person)` | takes one of the five records of 29 bytes out |
| DFE5 | E01A ~ | `remove_child(country, child)` | the same for a child |
| E00B | E040 | `swap_governors(a, b)` | changes the governors of two countries with each other |
| E033 | E068 | `any_player()` | 1 if a player is still in the game |
| E055 | E08A ~ | `move_person_29(to, from)` | moves a record of 29 bytes |
| E066 | E09B | `new_values_6(where, n)` | six random values around n |
| E092 | E0C7 | `picture_call(x, y, n, how)` | draws portrait n, in bank 10 |
| E0AE | E0E3 | `show_picture(x, y, n)` | the same, and clears the place first if it is another one |
| E0D1 | E106 | `show_picture_1(x, y, n)` | the same with how = 1 |
| E0F4 | E129 | `scene_call(n)` | shows scene n, in bank 13 |
| E104 | E139 | `scene(n)` | the same, if scenes are on |
| E123 | E158 | `scene_b(n)` | the same for the second kind, with its own switch |
| E142 | E177 | `call_6(x, y, n)` | draws something with bank 6 |
| E15A | E18F | `print_command(n)` | writes the name of an order |
| E18A | E1BF | `message_command(n)` | clears the message window and writes it |
| E198 | E1CD | `message_begin_2()` | clears the message window; text begins there |
| E1B1 | E1E6 | `draw_left_window()` | the frame on the left |
| E1C4 | E1F9 | `message_wait_2(text)` | writes a message and gives time to read it |
| E1D7 | E20C ~ | `show_children(list)` | the window with the children |
| E252 | E289 ~ | `draw_orders_screen()` | the screen with "-Orders-" |
| E28B | E2C2 | `draw_order_lines()` | two lines of it |
| E2A9 | E2E0 ~ | `draw_date` | see above |
| E2D3 | E300 ~ | `draw_left()` | orders left and the rate |
| E307 | E334 ~ | `draw_title(n)` | the heading of the window on the right |
| E31F | E34C ~ | `print_country(country)` | number and name of the ruler |
| E348 | E376 ~ | `frame_2(left, top, right, bottom, how)` | draws a frame |
| E3EE | E423 | `hide_sprites_29()` | hides the sprites from 29 on |
| E410 | E445 | `hide_sprites_2()` | hides the sprites 2 to 28 |
| E431 | E466 ~ | `clear_right_window()` | empties the window on the right and its sprites |
| E472 | E4A7 ~ | `draw_country_mark(country)` | the mark of its ruler on the map |
| E4C1 | E4EE | `draw_country_marks()` | all of them |
| E518 | E545 | `open_map()` | the map in the window on the right |
| E543 | E570 | `show_map_2()` | the map with marks and flags |
| E552 | E57F | `draw_main_screen_2(date)` | orders and map |
| E565 | E592 | `redraw()` | the same while the screen is off |
| E57E | E5AB | `country_number_1(country)` | its number, from 1 |
| E58A |  | `print_lord_name(name)` | "Lord ...," |
| E598 |  | `ruler_says(text)` | a text with the portrait of the ruler |
| E5F9 | E5B7 | `song_call(n, repeat, channel)` | plays song n from bank 14 |
| E620 | E5DE | `effect_a(n)` | a sound effect, if effects are on |
| E646 | E604 | `effect_b(n)` | a sound effect instead of the song, then the song again |
| E672 | E630 | `next_song(n)` | keeps the number of the song |
| E67C | E63A | `silence()` | stops the song |
| E6F0 | E6AE ~ | `pick_child(country, text, son)` | lets the player choose one of the children |
| E774 | E732 | `run_1(n)` | keeps n and calls bank 1 |
| E784 | E742 ~ | `print_dead(x, y)` | writes a mark at a place |
| E797 |  | `print_family_member(x, y)` | "Family member" |
| E7BA | E755 | `print_name_area(name)` | writes a name over an empty line |
| E7D9 | E761 ~ | `show_person(person)` | the window with portrait and values of a person |
| E877 | E7F9 ~ | `draw_value(n, value, x, y)` | a word from the list and a number |
| E89F | E821 | `draw_icon(x, y, n, many)` | a picture of 4 sprites |
| E8FB | E87D | `show_icon(n)` | loads the tiles of one of them and draws it |
| E91E | E8A0 ~ | `show_country(country)` | the window with everything about a country |
| EACD | EA38 ~ | `show_people_29(list)` | the window with the five people |
| EB58 | EAC5 ~ | `message_add(text)` | clears the message window and writes two texts |
| EB6D | EADA ~ | `show_governor(country)` | show_person for its governor |
| EBAF | EB1D | `show_person_of(country, person)` | show_person with the number of the country |
| EBCF | EB3D | `has_pact(country)` | 1 if its ruler has a relation with any other |
| EC24 | EB92 ~ | `show_relations(country)` | the window with all relations |
| ECBC | EC2A | `print_wait(text)` | writes a text and gives time to read it |
| ECCC | EC3A | `battle_ground(x, y)` | the kind of ground on the battle map; 7 outside of it |
| ECFB | EC69 | `battle_place(&x, &y)` | from the part of the map that is shown to places on the whole screen |
| ED1B | EC89 | `window_side()` | 2 or 20: the side of the screen where the units are not |
| ED64 | ECD2 | `battle_window(y)` | the small window of a battle, away from the units |
| EDAB | ED19 | `battle_window_18()` | battle_window at the usual place |
| EE0F 6502 | CBEE | `letter_tile` | see above |
| EE70 6502 | ED7D 6502 | `step(&x, &y, direction)` | one step in one of six directions on the battle map; it is made of hexagons |

## Sangokushi: only there

Records: the same as above.

| Sangokushi | Name | What it does |
|---|---|---|
| D6B9 | `draw_kanji(tiles, codes)` | makes the tiles of up to 4 kanji |
| D7F0 | `print_person_kanji(person, x, y, x2, y2)` | the name in kanji, and in kana at the second place |
| D857 | `print_place_kanji(where, x, y, x2, y2)` | the same for the name of a place |
| D8A3 | `print_state_kanji(province, x, y, x2, y2, x3, y3)` | the same for a province, and its number |
| DC94 | `is_above_200(person)` | 1 if word 8 is above 200; not used |
