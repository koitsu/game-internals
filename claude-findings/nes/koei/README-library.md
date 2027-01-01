# Koei's engine: the shared script routines

This is not a list of secrets. [README-script.md](README-script.md) explains the script language these routines are written in.

**The addresses in the first tables are those of Suikoden - Tenmei no Chikai (J).** Those of the other games are in the [last section](#the-other-games). The names are ours. Routines from $C000 on are in the last two banks and can always be called; those in the banks $F0, $E2 and $E9 are called with $C118.

**How sure is this?** All routines in the last two banks and in the banks $F0 and $E2 were read, and of the battle program ($E9) those that bank $E2 calls. 113 checks in MesenCE (`koeilibtest.py`, 1 January 2027) tried most of the calculating, text, question and fade routines, the menu, windows, portraits and some of the lists of people; of the orders and battles 16 routines whose result can be worked out (`koeilibtest.py battle`). They all came out as read here. The rest is from code only.

The names, their descriptions and all addresses are in `koeinames.json`; `koeinames.py` makes the tables from it, and `koei.py` shows the names in its output.

Good to know:

- **Numbers:** in a question for a number, **Left** on the first digit jumps to the highest number that is allowed, and **Right** on the last digit to the lowest.
- **Yes and no:** only Left (yes) and Right (no) count; A and B do nothing.
- **Menus** go round from top to bottom, but not from left to right.
- **A held button:** the first repeat waits up to 10 pictures, then the cursor moves about every 3 pictures.

### Controllers and waiting

| Address | Name | What it does |
|---|---|---|
| $C190 | `any_button()` | 1 if any button of controller 1 is down |
| $C19E | `buttons()` | the buttons of controller 1 |
| $CBB4 | `wait_button(times)` | looks that many times for a button; 1 if there was one, 0 if not |
| $CC0D | `buttons_repeat(frames, before)` | the buttons, with key repeat: as long as the button before is still down it waits that many pictures, but only the first time |
| $D552 | `wait_frames(n)` | waits n pictures |
| $D567 | `wait_9(n)` | waits 9 x n pictures |
| $D575 | `wait_reading(n)` | waits n x text speed (`$71FC`) x 18 pictures, or until a button is down; it looks only every 18 pictures |
| $D855 | `message_wait(text, person, region)` | writes a message and waits for a button |

### Text

| Address | Name | What it does |
|---|---|---|
| $C43A | `locate(x, y)` | sets the place for the next text |
| $C6FB | `locate_safe(x, y)` | the same; a negative number leaves that half as it is, and it stays on the screen |
| $C718 | `locate_x(x)` | only x |
| $C725 | `locate_line(n)` | y = 2 x n |
| $C6B5 | `locate_clamp()` | puts x back into 0-63 and y into 0-29 |
| $C743 | `text_x()` | the x of the text place |
| $C74C | `text_y()` | the y of the text place |
| $C733 | `text_colour(n)` | colour 0-3 of the text |
| $C755 | `new_line()` | to the left edge, two rows down, if there is room |
| $C774 | `control_char(c)` | does what the characters 7 (beep), 8 (back), 10 (new line) and 13 (left edge) mean; not used |
| $C223 | `print(text)` | writes a text in rows of 1 tile: letters and kana, no kanji |
| $C7B5 | `print_kanji(text)` | writes a text in rows of 2 tiles: also kanji |
| $C687 | `printf(format, ...)` | print with numbers and texts put in |
| $CB82 | `printf_kanji(format, ...)` | print_kanji with numbers and texts put in |
| $C448 | `put_char(c)` | writes one character |
| $C69A | `print_backspace()` | prints 08 20 08, but the printers skip the 08, so it only writes a space; not used |
| $CB95 | `print_backspace_kanji()` | the same for the big text; not used |
| $C6A7 | `print_digit(n)` | %1d |
| $C1AA | `text_code(text)` | does the codes that follow ESC in a text |
| $C463 | `read_number(&text)` | reads the digits in a format |
| $C485 | `number_to_text(&where, number)` | writes a 32 bit number as digits |
| $C4DB | `format(format, &arguments, printer)` | the work of all printf routines |
| $E32B | `text_to_number(text)` | reads a number with sign; 32760 for everything above 32759 |
| $CC4D | `number_to_digits(where, number, digits)` | writes a number with zeros in front |

### Messages at the bottom

| Address | Name | What it does |
|---|---|---|
| $CE9A | `message_begin()` | goes to the text place of the message window and keeps the other one |
| $CEB8 | `message_end()` | goes back |
| $CFA8 | `message_locate(x, y)` | the text place inside the message window |
| $CED6 | `message_clear_2()` | clears rows 21-22 and goes to the top of them |
| $CEF6 | `message_clear_4()` | clears rows 23-26 |
| $CF16 | `message_clear_6()` | clears rows 21-26 |
| $CF8C | `message(text)` | writes a big text in the message window |
| $CF9A | `message_small(text)` | the same with small letters |
| $CF36 | `messagef(format, ...)` | big text with numbers and texts put in |
| $CF56 | `messagef_small(format, ...)` | the same with small letters |
| $CF76 | `message_by(text, printer)` | the work of message and message_small |
| $CFBA | `clear_main()` | clears the main part of the screen (28 x 17 from 2,3) |

### Questions

| Address | Name | What it does |
|---|---|---|
| $CC89 | `input_number(lowest, highest)` | lets the player set a number, digit by digit; -1 for B |
| $CDF4 | `ask_number(text, lowest, highest)` | writes "text(lowest-highest)?" and calls input_number |
| $CE0A | `ask_number_from_1(text, highest)` | the same from 1 |
| $CE17 | `yes_no()` | waits for Left (Y, answer 1) or Right (N, answer 0) |
| $CE72 | `ask_yes_no()` | writes (Y/N)? and waits |
| $CE8A | `ask_sure()` | writes ヨロシイテスカ (is this all right) and (Y/N)? |

### Screen

| Address | Name | What it does |
|---|---|---|
| $D544 | `clear_screen()` | fills the screen with tile 0 |
| $D51D | `set_colours(list)` | sets all 32 colours and notes them at `$79E0` |
| $D597 | `fade_in()` | from black to the colours at `$79E0`, in 4 steps |
| $D60D | `fade_out()` | to black in 4 steps |

### Sound

| Address | Name | What it does |
|---|---|---|
| $E273 | `beep()` | the beep |
| $E288 | `play_song(n)` | starts a song, if music is on (`$71FB` bit 2) |
| $E2A2 | `song_repeat(on)` | repeat on or off |
| $E2AF | `stop_song()` | stops the music |
| $E2BB | `song_playing()` | is the music still playing |
| $DBC0 | `play_season()` | the song of the season, 3-6 |
| $DBEA | `play_season_2()` | another song for each season, 8-11 |
| $DBD8 | `play_season_new()` | play_season in the first month of a season |

### Calculating

| Address | Name | What it does |
|---|---|---|
| $E139 | `mul_div(a, b, c)` | a x b / c with 32 bits; -1 if c is 0 |
| $E15D | `add_max(&number, n, highest)` | adds, but not above the highest |
| $E16F | `sub_0(&number, n)` | takes away, but not below 0 |
| $E184 | `lose_percent(&number, n)` | takes n percent away; the answer is how much that was |
| $E19D | `share(a, b)` | what percentage a is of a + b, from 1 to 99; 50 if both are 0 |
| $E1C6 | `average(a, n, b, m)` | average of a (n times) and b (m times), at most 100 |
| $E210 | `random(n)` | a random number from 0 to n-1 |
| $DBB2 | `chance(n)` | true in n of 100 cases |
| $E223 | `add_max_byte(&byte, n, highest)` | add_max for a byte |
| $E23C | `sub_0_byte(&byte, n)` | sub_0 for a byte |
| $E254 | `lose_percent_byte(&byte, n)` | lose_percent for a byte |
| $E2C7 | `copy(from, to, n)` | copies memory; the two places may overlap |
| $E308 | `same(a, b, n)` | 1 if n bytes are the same |
| $E391 | `swap_bytes(&a, &b)` | swaps two bytes |

### The course of the game

| Address | Name | What it does |
|---|---|---|
| $E0E0 | `main()` | the first routine: picks the next part of the game for ever |
| $E003 | `start_memory()` | screen, black colours, and the first values of the memory from bank $F7 |
| $E03B | `run_part(n)` | starts a part of the game: 0 title and menu, 1 the month, 2 battle, 3, 4 and 6 bank $E0 (logo, end), 5 bank $EC |
| $E07C | `player_left()` | 1 if one of the 7 places at `$7231` is taken |
| $E09E | `no_player_left()` | the opposite |
| $E0AF | `start_song_season()` | starts the song of the season without looking whether music is on |
| $D12A | `season()` | from the month byte at `$71F6`: 3-5 = 0, 6-8 = 1, 9-11 = 2, others = 3 |
| $DC02 | `after_battle()` | runs part 5 |
| $DC11 | `run_part_5()` | the same |
| $DC1E | `battle()` | the song, then part 2, then part 5 |
| $DC37 | `start_library()` | sets the library's own variables to their first values |
| $DC6A | `hero(n)` | address of hero n (7 bytes each, from `$77DF`) |

### Empty or without effect

| Address | Name | What it does |
|---|---|---|
| $CBA2 | `nothing_1()` | empty |
| $CBA8 | `nothing_2()` | looks at `$79C2` and does nothing |
| $CC07 | `nothing_3()` | empty |
| $CBCA | `wait_blink()` | waits for a button and calls the routine at `$79C4` now and then |
| $CFCD | `copy_text()` | calls $DC9A without arguments |

### People and regions (only for this game)

| Address | Name | What it does |
|---|---|---|
| $D1A7 | `person_name(person)` | the name in kanji |
| $D1CC | `person_kana(person)` | the name in kana |
| $D1F1 | `person_abilities(person)` | place of the 3 abilities in bank $FB |
| $D14D | `person_ability(person, n)` | ability 0, 1 or 2 |
| $D17B | `person_last_byte(person)` | the last byte of the record in bank $FB |
| $D247 | `highest_ability(person)` | the highest of the three |
| $D4B2 | `which_is_highest(person)` | which one that is |
| $D33E | `sum_abilities(person)` | all three added |
| $D4F7 | `person_speech(person)` | which kind of sentences they say |
| $D20A | `hero_army(n)` | where the list for side n starts (`$77ED`, 7 bytes each) |
| $D22B | `set_status(person, n)` | sets the status (low 6 bits of byte 17) |
| $D292 | `is_player(person)` | 1 if their leader is one of the 7 players |
| $D2B6 | `count_regions(leader)` | how many of the 49 regions belong to this leader |
| $D317 | `status_0_or_3(person)` | 1 for status 0 or 3 |
| $CFD6 | `region_name(region)` | the name of a region, with the ending for it |
| $D017 | `region_owner(region)` | number of the one who owns it, or 255 |
| $D06D | `same_owner(a, b)` | do two regions have the same owner |
| $D080 | `owner_is_leader(region)` | has the owner status 3 |
| $D09B | `owner_is_player(region)` | is the owner one of the 7 players |
| $D0E2 | `are_neighbours(a, b)` | do two regions touch |
| $D02E | `count_people(region)` | how many people are in its first list |
| $D04F | `count_soldiers(region)` | all their soldiers together |
| $D0CA | `count_list_2(region)` | how many are in its second list |
| $D30F | `list_1(region)` | start of its first list |
| $D306 | `list_2(region)` | start of its second list |
| $D2FD | `list_3(region)` | start of its third list |
| $D381 | `sort_people(list, n)` | status 0 and 3 first, then by the sum of the abilities |
| $D46E | `list_people(region, where, list)` | writes the addresses of all people of a list to memory, sorted; the answer is how many |
| $D67D | `any_7A02()` | is `$7A02` not 0 |
| $D688 | `cannot_follow(person)` | used when people are collected; not worked out |
| $D6DF | `empty_regions()` | empties the three lists of all 49 regions |
| $D706 | `rebuild_lists()` | puts all 255 people into the lists again |
| $D7C9 | `take_from_1(region, person)` | takes a person out of the first list; -1 if not there |
| $D7F7 | `take_from_2(region, person)` | second list |
| $D826 | `take_from_3(region, person)` | third list |
| $D87F | `remove_1(region, person)` | the same as take_from_1 |
| $D895 | `remove_2(region, person)` | take_from_2 |
| $D8AB | `remove_3(region, person)` | take_from_3 |
| $D8C1 | `move_1_1(from, to, person)` | moves a person from the first list of a region to the first list of another |
| $D8F5 | `move_2_2(from, to, person)` | second to second |
| $D92C | `move_3_3(from, to, person)` | third to third |
| $D963 | `move_1_2(from, to, person)` | first to second |
| $D99A | `move_2_1(from, to, person)` | second to first |
| $D9CE | `move_2_3(from, to, person)` | second to third |
| $DA05 | `move_1_3(from, to, person)` | first to third |
| $DA3C | `move_3_1(from, to, person)` | third to first; shows リンクエラー (link error) if the person is not there |
| $DA79 | `move_3_2(from, to, person)` | third to second |
| $DAB0 | `add_1(region, person)` | puts a person into the first list |
| $DAD4 | `add_2(region, person)` | second list |
| $DAFB | `add_3(region, person)` | third list |
| $DB22 | `write_centred(x, y, text)` | writes a text of up to 12 letters with its own right edge |
| $DB5D | `success(person, n)` | chance of success for action n, from a list at $FB:9CF0 |

### Bank $F0

| Address | Name | What it does |
|---|---|---|
| $F0:A48F | `menu(count, x, y, step x, step y, rows, 0, 0)` | cursor over a grid; the answer is 1 to count, or -1 for B |
| $F0:A5FB | `menu_list(list, count, step, B allowed)` | writes the lines of a list (addresses at $BD37) and lets the player pick one; Left and Right turn the page |
| $F0:A785 | `window_memory(bytes)` | takes a piece of the memory for saved windows (RAM bank 1, $B7DA-$BFFF); 0 if it is full |
| $F0:A7A4 | `window_memory_back(address)` | gives it back |
| $F0:A7AE | `window_open(size, x, y, tiles, attributes)` | keeps the part of the screen under a window (sizes at $BD57) |
| $F0:A84B | `window_close()` | puts that part back, from the bottom row up |
| $F0:B429 | `portrait(x, y, person)` | draws the portrait of a person, 5 x 6 tiles |
| $F0:B3AE | `portrait_number(x, y, n)` | draws portrait n |
| $F0:AEBB | `portrait_parts(x, y, n)` | puts a portrait together from 5 parts |
| $F0:AE80 | `portrait_colours(list)` | sets the 8 colours of a portrait |
| $F0:AE3F | `draw_map()` | draws the map with the marks of all regions |
| $F0:AD07 | `show_map()` | clears the screen, draws the map and fades in |
| $F0:ADA2 | `draw_region(region)` | the mark of one region on the map |
| $F0:A8F7 | `pick_region(text, region, check, stay)` | lets the player pick a region on the map with a cursor |
| $F0:A1AB | `ask_person(person, n)` | a person with portrait says something; not worked out further |
| $F0:A238 | `new_owner(region)` | finds who owns a region after changes |
| $F0:A003 | `region_castles(region)` | how many castles (byte 5 of the region record) |
| $F0:A029 | `region_last_byte(region)` | byte 20 of the region record |
| $F0:A04F | `region_neighbours(region, where)` | copies the list of up to 8 neighbours |
| $F0:AC4C | `side_people(side, which)` | collects the people of a side at `$793E` |
| $F0:AC97 | `side_total(side, what)` | adds their soldiers (1) and/or their strength (2) |
| $F0:ACD8 | `find_army_entry(person)` | the 7 byte entry of a person in the two lists from `$77ED` |
| $F0:AC01 | `add_experience(person, n, points)` | 100 points make ability n one higher |
| $F0:AAF6 | `person_power(person)` | soldiers + strength / 5 |
| $F0:AB08 | `lose_soldiers(person, n)` | takes soldiers away, then strength; true if nothing is left |
| $F0:ABAB | `sort_by_soldiers(n)` | sorts the people at `$793E` |
| $F0:AB46 | `swap_words(a, b)` | changes two words with each other |

### Bank $E2

| Address | Name | What it does |
|---|---|---|
| $E2:A245 | `report(n)` | writes sentence n of a list in the message window |
| $E2:A640 | `pick_person(text, list, count)` | pages of 16 people with a cursor; the answer is the person, or 0 |

### People and orders, bank $F0 (only Suikoden and Bandit Kings)

| Address | Name | What it does |
|---|---|---|
| $F0:A06F | `will_obey(person, command, window)` | 1 if the person carries out the command; writes what they say about it. Below strength 15 they never do |
| $F0:A77F | `nothing_f0()` | empty |
| $F0:A8D4 | `friendly_region(region, other region)` | 1 if the other region has a ruler and both belong to the same owner; 0 for the region itself |
| $F0:AB56 | `move_in_list(count, person, last)` | moves a person to the front of the list at $793E, or to its end when `last` is not 0 |
| $F0:AC31 | `strong_enough(person, limit)` | 1 if strength x (loyalty + 50) / 150 is at least the limit |
| $F0:AD22 | `write_date(large)` | writes year and month, with the name of the season when `large` is not 0 |

### Commands and battles, bank $E2 (only Suikoden and Bandit Kings)

| Address | Name | What it does |
|---|---|---|
| $E2:A003 | `improve_region(person, address of byte 15 of the region, which)` | raises flood control (0), fertility (1) or prosperity (2) with the first ability of the person, and the support of the people a little |
| $E2:A069 | `reward(person, gold)` | raises the loyalty; counts with the square root of the gold |
| $E2:A0D0 | `give_food(region, food)` | raises the support of the people by the answer and takes the food away; prices count |
| $E2:A13E | `gather(person, region, base)` | how much food or furs somebody brings (second ability, and the third one of the ruler) |
| $E2:A165 | `procure(person, base)` | how much gold or metal somebody gets hold of (second and third ability) |
| $E2:A1AC | `training_gain(region, person)` | how much the training goes up; less with many soldiers |
| $E2:A1E4 | `feast_gain(region)` | how much loyalty a feast gives |
| $E2:A20A | `region_price(region, base)` | base x (byte 14 of the region + 50) / 100 |
| $E2:A21D | `food_for_30_days(list, count)` | the food that these people and their soldiers need for 30 days |
| $E2:A25D | `recruit(person, target)` | 1 if the target joins; the abilities and the popularity of the person count |
| $E2:A36D | `alliance_answer(leader, leader, person, gold)` | 1 if the second leader agrees: a player is asked, the computer compares the soldiers |
| $E2:A41C | `leader_has_no_region(person)` | 1 if the leader of this person wanders about without a region |
| $E2:A43E | `leave_behind(region, person)` | the person stays behind with status 55, here or in a neighbouring region with fewer than 35 people |
| $E2:A509 | `called_off()` | "ﾄﾘﾔﾒﾏｼﾀ" |
| $E2:A519 | `page_of_status(list, number, count)` | 16 names with their status, in two columns |
| $E2:A575 | `page_of_boats(list, number, count)` | the same, with a picture of a boat behind everybody who has one |
| $E2:A5FC | `mark_boat(number, on)` | draws or removes that picture |
| $E2:A749 | `region_screen(region)` | the large screen with everything about a region |
| $E2:B003 | `cell_sign(x, y, which)` | draws one of three pictures on a cell of the battlefield |
| $E2:B02F | `rest_in_battle(unit)` | strength + 2, up to 40 |
| $E2:B04F | `put_out_fire(unit)` | tries it on its own cell and the six around it |
| $E2:B0ED | `set_fire(third ability, x, y)` | 1 if the cell burns now; season, ground and the enemy on it count |
| $E2:B18F | `leave_battle(unit, region)` | goes to the region, or is caught on the way |
| $E2:B2A7 | `fire_cost(person)` | strength - 1, and experience for the second and third ability |
| $E2:B2CF | `mark_caught(unit)` | sets bit 6 of the switches of the unit |
| $E2:B2E8 | `learn_from(person, other, ability)` | 100 points of experience (ability + 1) if the other one is better |
| $E2:B30F | `duel_end(winning unit, winner, losing unit, loser, challenger)` | message; the loser is caught, the winner may learn |
| $E2:B3B6 | `duel_damage(person, factor, divisor, extra, bonus)` | strength lost in one round |
| $E2:B3DF | `duel(unit, person, unit, person)` | rounds until one of them has no strength left |
| $E2:B49E | `duel_cost(person, other)` | what the challenger loses before the duel, and the experience of both |
| $E2:B4F7 | `duel_refused(unit, person, unit, person)` | costs the challenger 4 strength and the other one 1 |
| $E2:B541 | `duel_wanted(unit, person, unit, person)` | 1 if the computer finds its chances good enough |
| $E2:B582 | `duel_avoid(unit, person)` | 1 if the unit can step back instead |
| $E2:B5BA | `challenge(unit, unit)` | the whole duel, with the question to a player |
| $E2:B6F9 | `power_in_reach()` | adds up the strength of all enemies on marked cells |
| $E2:B73D | `mark_cell()` | marks the cell at $7F16/$7F18 (bit 7) |
| $E2:B758 | `mark_reach(unit, third ability)` | marks the cells for sorcery: 1 away, 2 from 80 on, 3 from 90 on |
| $E2:B7FB | `sorcery(unit)` | tries every enemy on a marked cell; costs 20 strength |
| $E2:B9D6 | `shoot(unit)` | one arrow at the cell $7F16/$7F18; from 85 on in the second ability it can wound too |
| $E2:BAF7 | `caught(name of, unit, person)` | message that the unit was caught |
| $E2:BB2F | `sink_boat(unit, person, unit, person)` | sometimes wrecks the boat of the unit that was attacked |
| $E2:BB76 | `attack(unit, unit)` | fight between two units that stand side by side |
| $E2:BC51 | `can_step(unit, direction, address of the points)` | 1 if the step is possible; takes its points away |
| $E2:BCC0 | `tire(person)` | strength - 10, but not below 10 |
| $E2:BCE1 | `follow_map(unit)` | walks to the lowest numbers of the map at $7D2C; no call was found |

### Battles, bank $E9 (only Suikoden and Bandit Kings)

| Address | Name | What it does |
|---|---|---|
| $E9:8029 | `side_is_player(side)` | 1 if a person with a controller commands this side |
| $E9:8563 | `fire_out(x, y)` | the cell stops burning |
| $E9:8591 | `write_was_caught()` | "ﾂｶﾏﾘﾏｼﾀ" |
| $E9:859E | `write_caught()` | "ﾄﾗｴﾏｼﾀ" |
| $E9:85AB | `boat_lost(unit, person)` | no boat any more; on water also soldiers and strength, or the unit itself |
| $E9:8668 | `step_to(unit)` | puts the unit on the cell $7F16/$7F18 |
| $E9:869D | `fight_speed(unit, ability)` | 0 to 5: how many flashes fewer the fight shows |
| $E9:8701 | `attack_losses(person, factor, divisor, extra)` | soldiers lost in an attack |
| $E9:8730 | `with_hero(power, side)` | changes the power by two numbers of the commander |
| $E9:8753 | `arrow_power(person, side)` | strength of an arrow |
| $E9:8782 | `duel_power(person, other, side, bonus, tired)` | strength in a duel |
| $E9:87C9 | `attack_power(person, unit)` | strength in an attack |
| $E9:883A | `commander(side)` | the person who commands this side |
| $E9:8847 | `side_of(unit)` | 0 for the units in the list at $77ED, otherwise 1 |
| $E9:8864 | `stands_at(unit, x, y)` | 1 if this unit is there |
| $E9:8887 | `unit_at(x, y)` | the unit on a cell, or 0 |
| $E9:88B0 | `enemies_around(x, y)` | all enemy soldiers on the six cells around |
| $E9:88F9 | `enemy_at(x, y)` | the enemy unit on a cell, or 0 |
| $E9:8948 | `ground(x, y)` | what kind of ground (map at $7A8C, 14 cells in a row) |
| $E9:8958 | `ground_value(x, y)` | a number for the ground, from a table |
| $E9:89B7 | `mix_directions()` | mixes the six directions at $7EEE |
| $E9:89E6 | `ability(person, which)` | bytes 7 to 9 of the person |
| $E9:8F19 | `wait_white()` | {C0}<1>{W} |
| $E9:8F26 | `battle_note(text)` | writes a kanji text and waits for a moment |
| $E9:8F39 | `put_unit(unit)` | the same as `step_to`, without the last place for the computer |
| $E9:8F58 | `flash_two(x, y, x, y, fewer)` | flashes two cells |
| $E9:8FA3 | `cell_place(x, y)` | where the cell is on the screen, to $7F12/$7F14 |
| $E9:8FD7 | `battle_text()` | empties the small window and puts the cursor at its start |
| $E9:9013 | `battle_text_2()` | the same, one line lower |
| $E9:9151 | `draw_cell(x, y)` | draws a cell with the unit on it |
| $E9:91FA | `draw_unit(unit, show strength)` | draws a unit with its soldiers, or its strength |
| $E9:92CF | `draw_ground(x, y)` | draws the ground, and the fire |
| $E9:9334 | `draw_ground_under(unit)` | draws the ground where the unit stands |
| $E9:9346 | `side_totals()` | writes the people and soldiers of both sides |
| $E9:9596 | `bewildered(unit)` | how many turns it still cannot act |
| $E9:95A1 | `sails_well(unit)` | bit 3 of its switches |
| $E9:95AC | `has_boat(unit)` | bit 6 in byte 17 of the person |
| $E9:95BA | `step_on_water(unit, direction)` | whether a step on water succeeds |
| $E9:9622 | `held_back(unit)` | 1 if four times as many enemies stand around it |
| $E9:9707 | `marked(x, y)` | bit 7 of the cell |
| $E9:971B | `burns(x, y)` | bit 6 of the cell |
| $E9:972E | `side_at(x, y, side)` | 1 if a unit of this side is there |
| $E9:9822 | `free_cell(x, y)` | 1 if nobody is there and nothing burns |
| $E9:9840 | `way_out(unit, unit, water)` | looks for the best free cell around; 1 if there is one |
| $E9:9BBD | `neighbour(x, y, direction)` | the cell in this direction to $7F16/$7F18; the answer is its ground, or 255 |

### In 6502 code

| Address | Name | What it does |
|---|---|---|
| $C003 | `kanji_tiles(code, where)` | the four tile numbers of a kanji; if it is not in the picture memory yet, it is loaded |
| $C118 | `far_call(2, bank, address, ...)` | calls a routine in another bank |
| $C169 | `place_in_7238(n)` | the place of n in the 11 bytes at `$7238`; 255 if it is not there |
| $DC77 | `fill(where, n, value)` | writes n times the same byte |
| $DC9A | `text_copy(to, from)` | copies a text |
| $DCC1 | `text_add(to, from)` | puts a text at the end of another one |
| $DCF5 | `text_length(text)` | how many bytes it has |
| $DD18 | `capital(c)` | a small letter becomes a capital |
| $E3B9 | `square_root(n)` | the whole part of the square root; 0 for negative numbers |
| $EE39 | `system(n, ...)` | calls system function n (README-system.md) |
| $F29F | `smaller(a, b)` | the smaller one |
| $F2A3 | `larger(a, b)` | the larger one |
| $F2D6 | `copy_from_bank(2, bank, from, to, n)` | copies memory out of another bank |

## The other games

`koeimatch.py` looked for these routines in the other 21 games (and the five "Rev 1" images) by their code, and wrote the addresses to `koeinames.json`. `koei.py` shows the names in all games. The routines that only one pair of games has are in [README-games.md](README-games.md).

**What was found**

- **Bandit Kings of Ancient China** is nearly the same program as Suikoden: 267 names, most at the same address or a few bytes away.
- The other games have 30 to 66 of the names: text, questions, menus, waiting, music and calculating. The routines about people and regions are almost all Suikoden's and Bandit Kings' own.
- `read_number` is the same program in all 22 games. `format` is nearly so: every game has it, but the kinds of numbers and texts that it knows differ a little.
- The same job is often done by other code. The older games do their calculating in the script; many newer ones have 6502 code for it.
- The newer games print small text (one row of tiles) and big text (two rows) with one routine, `print_mode`. Suikoden and Bandit Kings have two separate routines. Royal Blood, Gemfire, Bushou Fuuun Roku and Genchou Hishi use `print_kanji`; no small text routine was found there.

**What differs between games, though the name is the same**

- `text_to_number` does not know a minus sign in Daikoukai Jidai, Uncharted Waters, L'Empereur, Bushou Fuuun Roku and Genchou Hishi: it answers 0.
- `share` answers 50 in Suikoden if both numbers are 0, but 0 in Zenkoku Ban and Nobunaga's Ambition. In those two it can also answer 0 and 100; in Suikoden it stays between 1 and 99.
- `buttons` takes a number in several games: 0 = both controllers, 1 or 2 = that one. In the older games (not Genghis Khan: there it was not worked out) it reads the controller of the player whose turn it is, and blinks the cursor.
- `input_number` in Sangokushi II and Three Kingdoms II writes "(lowest-highest)?" itself; in most games `ask_number` does.

**How sure is this?** 936 checks in MesenCE (`koeilibtest.py games`, 1 January 2027, all 26 other images) came out as expected. They called 727 of the 3397 routines that have a name, here and in README-games.md: most calculating and text routines, printing and the buttons. The rest (questions, menus, music, fades, people) is from the code only. The tests showed real mistakes, now corrected: `smaller` and `larger` were exchanged in five games, because their code differs only in where it jumps; a routine in Three Kingdoms II takes a number away and not a percentage (`sub_0`); one in Genchou Hishi answers 1 for equal texts, not 0 (`same_text`).

What is left: in the last two banks every script routine of every game has a name now, and so has every 6502 routine that scripts call there. Routines in other banks were only named where they belong to the library. "Not found" below does not prove that a game lacks the routine.

### Names that Suikoden does not have

| Name | What it does |
|---|---|
| `wait_new_press()` | waits until all buttons are up and then one is down; no answer |
| `wait_press()` | the same, and the answer is the buttons (Royal Blood and Gemfire: does not wait until they are up) |
| `wait_or_button(n)` | waits n pictures, or until a button is down |
| `wait_6(n)` | waits 6 x n pictures (Genghis Khan: 6 x n times round the loop of delay) |
| `delay(n)` | an empty loop that takes time, n times |
| `input_digits(...)` | the digits of input_number, with the cursor |
| `digits_of(n)` | how many digits a number has |
| `ask_sure_text(text)` | writes a text, then ask_yes_no |
| `print_mode(text, big)` | writes a text: 0 = in rows of 1 tile, 1 = in rows of 2 tiles. print and print_kanji call it with 0 and 1, where they exist |
| `sound_effect(n)` | plays a sound effect, unless the player has turned sound effects off (Royal Blood: always; Nobunaga II and Ishin no Arashi: three rows of sounds, like system function 30) |
| `play_repeat(n)` | starts a song and sets it to repeat |
| `small_letter(c)` | a capital becomes a small letter |
| `text_width(text)` | how many places a text takes on the screen: control characters and voice marks do not count |
| `text_compare(a, b)` | compares two texts; 0 if they are the same |
| `absolute(n)` | the number without its sign |
| `sign(n)` | -1, 0 or 1 |
| `percent(n, p)` | p percent of n |
| `add_to_30000(where, n)` | adds n, which can be negative; the result stays between 0 and 30000 |
| `mul_div_word(where, a, b)` | the word there x a / b; the result goes back to the same place |
| `different_owner(a, b)` | 1 if two regions have different owners |
| `random_any()` | any random number: only calls the system function |
| `random_sign(n)` | a random number below n, half of the time negative |
| `swap_words(a, b)` | changes two words with each other |
| `add_to_999(where, n)` | adds, but not above 999 |
| `add_to_100_byte(where, n)` | the same for one byte, not above 100 |
| `black_colours(first, n)` | makes n colours black |
| `text_fade_in()` | the white text comes up from black, in 4 steps, without waiting |
| `text_fade_out()` | the white text goes to black, in 4 steps, without waiting |

### Addresses

An address from $C000 on is in the last two banks; `0C:8023` = 8K bank $0C, address $8023. No mark = the same instructions as in a game that was read. **r** = found by reading. **~** = similar code. **6502** = not a script routine.
Bandit Kings is not in the tables, because it follows Suikoden.

| Name | Royal Blood | Gemfire | Bushou Fuuun Roku | Genchou Hishi | Daikoukai Jidai | Uncharted Waters |
|---|---|---|---|---|---|---|
| `any_button` | C5A5 r | C5A5 | CA7D r | C57A | C7AA | C7AA |
| `buttons` | C580 r | C580 | C700 r | CE5D | C4A9 | C4A9 |
| `wait_button` |  |  | CAC5 r | CE90 | C7D4 | C7D4 |
| `buttons_repeat` | C5B0 | C5B0 | 00:ADC0 ~ | 30:ACB8 ~ |  |  |
| `wait_frames` |  |  |  | C179 r |  |  |
| `wait_reading` | C962 r | C965 |  | C194 r | CE9B r | CE9B |
| `locate` | C99D r | C9A0 | CBEB | C5F9 r | C70B | C70B |
| `locate_safe` |  |  |  |  | C770 r | C770 |
| `locate_x` |  |  | CBDE | C5EC | C77F | C77F |
| `locate_clamp` |  |  | CB8B ~ | C599 | C72A | C72A |
| `text_colour` | C9AB r | C9AE |  |  |  |  |
| `print_kanji` | CA09 ~ | CA0C ~ | CC4D ~ | C60A ~ |  |  |
| `printf` |  |  |  |  | C719 r | C719 |
| `printf_kanji` | D0A5 r | D0A1 r | D3A9 r | CDC9 r | C799 r | C799 r |
| `read_number` | CE84 | CE80 | D142 | CB62 | C4DC | C4DC |
| `number_to_text` | CEA6 | CEA2 | D164 | CB84 | C4FE | C4FE |
| `format` | CEFC | CEF8 | D1BA ~ | CBDA ~ | C554 | C554 |
| `text_to_number` | C2AA | C2AA | D4B0 r | C28B r | DBB2 | DBB2 |
| `number_to_digits` | C600 | C600 |  |  |  |  |
| `message_clear_4` | D8E2 | D956 |  |  |  |  |
| `message` | D8FC r | D970 | C552 r |  |  |  |
| `messagef` | D90A | D97E |  |  |  |  |
| `input_number` | 0C:8023 r | 0C:8023 r | C733 ~ | 30:B11A ~ | C9CD r | C9CD |
| `ask_number` |  |  | CA65 r |  | CCF3 r | CCF3 |
| `ask_number_from_1` |  |  |  |  | CD20 r | CD20 |
| `ask_yes_no` | C792 r | C795 ~ | CB13 r | CF0A | CD9F | CD9F |
| `ask_sure` |  |  | 00:A10E |  |  |  |
| `clear_screen` |  |  | D7F9 |  | CE37 | CE37 |
| `play_song` | DE89 r | DF3B ~ | C118 ~ | D5EA ~ | E08C r | E08C |
| `song_repeat` | DE9D r | DF55 r | C0ED ~ | D619 r | E0C1 r | E0C1 |
| `stop_song` | DEAA r | DF68 | C106 r | D5C2 | E0D6 r | E0D6 |
| `song_playing` | DEB6 r | DF74 ~ | C16F r | D5D4 | E0EA | E0EA |
| `mul_div` | C3F3 | C3F3 | D3BC | C4CB |  |  |
| `add_max` | C425 | C425 | D3EE | C4EF r |  |  |
| `sub_0` | C437 | C437 | D400 |  |  |  |
| `lose_percent` | C44C | C44C |  |  |  |  |
| `share` | C4B1 | C4B1 | D48F ~ | D729 6502 |  |  |
| `average` | C4DA | C4DA | D444 | D663 6502 |  |  |
| `random` | C561 | C561 | D7D7 6502 | D907 6502 | CFE1 6502 | CFE1 6502 |
| `chance` | C572 | C572 |  |  |  |  |
| `add_max_byte` | C463 | C463 |  |  |  |  |
| `sub_0_byte` | C47C | C47C | D42C |  |  |  |
| `lose_percent_byte` | C494 | C494 |  |  |  |  |
| `copy` | C22D | C22D | F2AA 6502 | ED6B 6502 | DDE0 6502 | DDE0 6502 |
| `same` | C26E | C26E |  |  |  |  |
| `swap_bytes` | C3CB | C3CB |  | C1D7 ~ |  |  |
| `main` | C15E r | C15E | C05A r | C0EE r | E003 r | E003 |
| `season` | D9CA | DA3E |  |  |  |  |
| `wait_blink` |  |  | CAE7 ~ | CEB2 | C7F6 | C7F6 |
| `person_name` | D1A9 r | D191 ~ | D92E r | D31C r |  |  |
| `set_status` | D349 | D2F5 |  |  |  |  |
| `region_name` | D11F r | D11B ~ | D89E r | D260 r |  |  |
| `are_neighbours` |  |  |  | D57F r |  |  |
| `count_list_2` | D181 | D169 |  |  |  |  |
| `menu` | C63C r | C63C ~ |  |  | C824 r | C824 |
| `portrait` | DB3B r | DBAC |  |  |  |  |
| `draw_map` | DAE6 r | DB57 |  |  |  |  |
| `draw_region` | DA0C r | DA7D |  |  |  |  |
| `region_neighbours` | D14E r | D136 | E0C9 6502 |  |  |  |
| `kanji_tiles` | DDA2 6502 | DE54 6502 | D554 6502 | DD3E 6502 |  |  |
| `far_call` |  |  | F304 6502 | EDC5 6502 | DE3A 6502 | DE3A 6502 |
| `fill` | C291 r | C291 | F25C 6502 | ED1D 6502 | F33A 6502 | F33A 6502 |
| `text_copy` | C310 r | C310 | F370 6502 | EE31 6502 | DEA6 6502 | DEA6 6502 |
| `text_add` | C327 r | C327 | F389 6502 | EE4A 6502 | DEBF 6502 | DEBF 6502 |
| `text_length` | C349 r | C349 | F3BD 6502 | EE7E 6502 | DEF3 6502 | DEF3 6502 |
| `capital` | C35F r | C35F | D50A | C241 | DC0C | DC0C |
| `square_root` |  |  | D638 6502 | CFCA 6502 |  |  |
| `smaller` | C3A9 r | C3A9 | F219 6502 | D929 6502 | DD6C 6502 | DD6C 6502 |
| `larger` | C3BA r | C3BA | F237 6502 | D949 6502 | DD8C 6502 | DD8C 6502 |
| `copy_from_bank` | EFC7 6502 | F098 6502 | F199 6502 | EC9D 6502 | DCEC 6502 | DCEC 6502 |
| `wait_new_press` |  |  | C658 r | C54C | C47B | C47B |
| `wait_press` | C597 r | C597 r |  | C51C r |  |  |
| `wait_or_button` |  |  | D839 ~ |  | CE6E | CE6E |
| `wait_6` |  |  |  | C186 r | CE8D r | CE8D |
| `ask_sure_text` | C7B6 r | C7B9 | CB7D |  |  |  |
| `print_mode` |  |  |  |  | C003 6502 | C003 6502 |
| `sound_effect` | DEC2 r | DF8D ~ | C0D7 r | D646 r | E06F r | E06F |
| `play_repeat` |  |  | C153 r | D62E r |  |  |
| `small_letter` | C384 r | C384 | D52F | C266 | DC31 | DC31 |
| `text_width` | C9B5 r | C9B8 | CBF9 | C32E r |  |  |
| `absolute` |  |  | F355 6502 | EE16 6502 | DE8B 6502 | DE8B 6502 |
| `sign` |  |  |  |  | DC56 r | DC56 |
| `percent` | C417 r | C417 | D3E0 | D0D8 6502 |  |  |
| `different_owner` | 09:8046 r | 09:8046 |  |  |  |  |
| `add_to_100_byte` |  |  | D415 r |  |  |  |

| Name | L'Empereur (J) | L'Empereur (U) | Sangokushi II | Three Kingdoms II | Sengoku Gunyuuden | Nobunaga's Ambition II | Ishin no Arashi |
|---|---|---|---|---|---|---|---|
| `any_button` |  |  |  |  | C898 | C898 | C81C |
| `buttons` | C65E | C65F r | C805 | C82F r | C5FA | C5FA | C502 |
| `wait_button` | C730 | C731 r | C957 ~ | C981 r | C8D7 | C8D7 | C85B |
| `wait_frames` | C045 | C045 r | C82F | C859 r | CE5D | CE5D | CF31 |
| `wait_reading` | C062 | C062 r | D129 ~ | D153 ~ | CEBE | CEBE | CF90 |
| `locate` |  |  |  |  | C82E | C82E | C732 |
| `locate_safe` | C3BB | C3BC | C3AC | C3D6 | CD64 | CD64 r | C786 r |
| `locate_x` |  |  | C3C9 | C3F3 | CD73 | CD73 | C795 |
| `locate_clamp` | C375 | C376 | C366 | C390 | CD1E | CD1E | C740 |
| `text_colour` | C3D8 | C3D9 | C3E3 | C40D |  |  |  |
| `print` | C3F4 r | C3F5 r | C420 r | C44A r |  |  |  |
| `print_kanji` | C3E8 r | C3E9 r | C42C r | C456 r |  |  |  |
| `printf` | C637 r | C638 r | C662 r | C68C r | C81D r | C81D | C721 r |
| `printf_kanji` | C626 r | C627 r | C673 r | C69D r | CD8D r | CD8D r | C7AF r |
| `read_number` | C400 | C401 | C438 | C462 | C624 | C624 | C52C |
| `number_to_text` | C422 | C423 | C45A | C484 | C646 | C646 | C54E |
| `format` | C478 | C479 | C4B4 | C4DE | C6A0 | C6A0 | C5A4 |
| `text_to_number` | C0BE | C0BE r | CC5A | CC84 | C003 | C003 | CE0B |
| `message_clear_6` |  |  | D2ED r | D350 |  |  |  |
| `input_number` | C787 | C788 r | C9AE r | C9D8 |  |  |  |
| `ask_number` | C9FE | C9FF r | CBB6 r | CBE0 | CAC3 r | CAC3 | CBA7 ~ |
| `ask_yes_no` | CA2A | CA2B | CBC7 | CBF1 | CCD5 r | CCD5 | CDBA r |
| `ask_sure` | CD84 r | CD75 r | CC4A r | CC74 |  |  |  |
| `clear_screen` | D01A r | D00B r |  |  | CE48 | CE48 | CF1C |
| `set_colours` |  |  | D710 6502 | D681 6502 | E265 6502 | E265 6502 | E1BE 6502 |
| `fade_in` |  |  | D019 | D043 r |  |  |  |
| `fade_out` |  |  | D083 | D0AD r |  |  |  |
| `play_song` | CDC3 | CDB4 | D248 r | D2AB | CDC1 r | CDC1 | D8AF ~ |
| `song_repeat` | CE06 | CDF7 | D291 | D2F4 r | CDF6 r | CDF6 | D8E6 ~ |
| `stop_song` | CE1E | CE0F r | D2A9 r | D30C | CE0C r | CE0C | D8FE r |
| `song_playing` | CE36 | CE27 | D2C2 | D325 | CE1E r | CE1E | D912 |
| `mul_div` | DE18 6502 | DDCA 6502 | D7F2 6502 | D763 6502 | F2FE 6502 | F2FE 6502 |  |
| `add_max` | DE7A 6502 | DE2C 6502 | D887 6502 | D7F8 6502 | 0C:8A28 | 0C:8A8F | CEDE |
| `sub_0` | DEBC 6502 | DE6E 6502 | D8C1 6502 | D832 6502 | F3C7 6502 | F3C7 6502 |  |
| `lose_percent` | CD94 | CD85 |  |  |  |  |  |
| `share` | D5F1 6502 | D5A3 6502 | 02:B9D9 | 02:B94D | 09:9864 | 09:983A |  |
| `average` | D669 6502 | D61B 6502 | E1BB | E20E |  |  |  |
| `random` | D81F 6502 | D7D1 6502 | D854 6502 | D7C5 6502 | F360 6502 | F360 6502 | DEC1 6502 |
| `chance` |  |  | D13E | D169 r |  |  |  |
| `add_max_byte` | DE89 6502 | DE3B 6502 | D891 6502 | D802 6502 |  |  | CECA r |
| `sub_0_byte` | DEC5 6502 | DE77 6502 | D8CA 6502 | D83B 6502 | F3D0 6502 | F3D0 6502 |  |
| `lose_percent_byte` | D404 6502 | D3B6 6502 |  |  |  |  |  |
| `copy` | DD6D 6502 | DD1F 6502 | F365 6502 | F3B8 6502 | F2D2 6502 | F2D2 6502 | DE16 6502 |
| `main` | E166 | E17D r | E0EA ~ | E0EA r | E10C | E10C r | E003 r |
| `no_player_left` |  |  | D405 | D453 r |  |  |  |
| `nothing_1` |  |  | D369 r | D3B7 r | C5BE | C5BE r | CFA2 r |
| `nothing_2` |  |  | D36F r | D3BD r | CED4 | CED4 r | CFA8 r |
| `nothing_3` |  |  | D375 r | D3C3 r | D30C r | D3A1 r | CFAE r |
| `wait_blink` | C755 | C756 r | C97A ~ | C9A4 | C8F7 | C8F7 | C87B ~ |
| `person_name` | D0BD r | D085 r | C149 r | C12D r | D19A r | D19A r |  |
| `highest_ability` |  |  |  |  |  |  | D259 r |
| `which_is_highest` |  |  |  |  |  |  | D2B1 r |
| `set_status` | C2F0 | C2F1 |  |  |  |  |  |
| `region_name` |  |  | C268 ~ | C2CC r | D1FF | D292 r |  |
| `same_owner` |  |  | D537 | D585 |  |  |  |
| `count_people` | 0D:AE3C | 0D:AE5C |  |  |  |  |  |
| `count_soldiers` | 0A:8049 | 0A:8049 | D97F 6502 | D8F0 6502 |  |  |  |
| `menu` | CAF9 | CAEA r | CCE5 r | CD0F | C937 r | C937 | C8BE ~ |
| `portrait` |  |  |  |  | D147 ~ | D147 r |  |
| `report` |  |  |  |  | 08:A774 | 08:A775 |  |
| `kanji_tiles` |  |  |  |  | D965 6502 | D9FA 6502 | E46E 6502 |
| `far_call` | DDC7 6502 | DD79 6502 | F3BF 6502 | F412 6502 | DC3C 6502 | DCD1 6502 | DE70 6502 |
| `fill` | F40C 6502 | F423 6502 | F342 6502 | F395 6502 | DBEB 6502 | DC80 6502 | DDC8 6502 |
| `text_copy` | C10A | C10A | E135 | E140 | C06A | C06A | DF0F 6502 |
| `text_add` | C121 | C121 r | E14C | E157 | C081 | C081 | DF28 6502 |
| `text_length` |  |  | E16E | E179 | C0A3 | C0A3 | DF5C 6502 |
| `capital` | C18C | C18C | E184 | E18F | C0B9 | C0B9 | CE72 |
| `square_root` | DCB9 6502 | DC6B 6502 | D660 6502 | D5D1 6502 |  |  |  |
| `smaller` | DD24 6502 | DCD6 6502 | F2F9 6502 | F34C 6502 | F28F 6502 | F28F 6502 | DD85 6502 |
| `larger` | DD44 6502 | DCF6 6502 | F319 6502 | F36C 6502 | F2AD 6502 | F2AD 6502 | DDA3 6502 |
| `copy_from_bank` | F38C 6502 | F3A3 6502 | DE65 6502 | DCFE 6502 | DB6B 6502 | DC00 6502 | DD05 6502 |
| `wait_new_press` | C648 | C649 r | C7DB | C805 | C5D0 | C5D0 | C4D8 |
| `wait_or_button` |  |  | D0FC | D126 r | CE91 | CE91 | CF65 |
| `wait_6` | C052 | C052 r | D119 r | D143 | CEAE | CEAE | CF82 |
| `print_mode` | D841 6502 | D7F3 6502 | D9F2 6502 | D963 6502 | C142 r | C142 | C003 r |
| `sound_effect` | CDAE | CD9F r | D22C r | D283 r | CE32 r | CE32 | D874 ~ |
| `play_repeat` | CDF3 | CDE4 r |  |  |  |  |  |
| `small_letter` | C1B1 | C1B1 |  |  | C0DE | C0DE | CE97 |
| `text_width` | C143 | C143 r |  |  |  |  |  |
| `text_compare` |  |  |  |  |  |  | 01:A987 |
| `absolute` |  |  |  |  | C103 r | C103 | DEF4 6502 |
| `sign` |  |  |  |  |  |  | D23D r |
| `percent` | DE5D 6502 | DE0F 6502 | D837 6502 | D7A8 6502 | F343 6502 | F343 6502 |  |
| `add_to_999` |  |  |  |  | F38B 6502 | F38B 6502 |  |
| `add_to_100_byte` |  |  |  |  | F396 6502 | F396 6502 |  |
| `black_colours` |  |  | D6F3 6502 | D664 6502 | E248 6502 | E248 6502 |  |
| `text_fade_in` |  |  |  |  | C83C r | C83C r | C7C0 r |
| `text_fade_out` |  |  |  |  | C86A r | C86A r | C7EE r |

| Name | Genghis Khan (J) | Genghis Khan (U) | Sangokushi | Three Kingdoms | Top Management | Zenkoku Ban | Nobunaga's Ambition |
|---|---|---|---|---|---|---|---|
| `any_button` | CA28 r | CB28 |  |  |  |  |  |
| `buttons` | CA80 r | CB80 | CA70 r | CA70 | C9EA r | D13B r | D14E r |
| `wait_reading` | E69D r | E6DF | E077 r | DECF | DB79 | D71F | D759 r |
| `locate` | CB6F r | CC6F | C9DF | C9DF | C999 | CC7B | CC7B |
| `locate_x` | CA1E r | CB1E r |  |  |  |  |  |
| `new_line` | CCD9 | CCEE r | CB87 ~ | CB87 r | CA57 r | CDAF | CDAF r |
| `print` | CD66 r | CD7B ~ | CBBC r | CBC4 | CA77 r | CEB1 r | CEC4 |
| `printf` | D0F8 r | D0B1 |  |  |  | D121 | D134 |
| `put_char` | CCF6 | CD0B r | D29E | D2D0 r | D275 r | CE6E | CE81 r |
| `read_number` | CF99 | CF52 | CFFA | D002 | CDD0 | CFC1 | CFD4 |
| `number_to_text` |  |  | D022 | D02A | CDF8 |  |  |
| `format` | CFC1 | CF7A | D078 | D080 | CE4E ~ | CFE9 | CFFC |
| `text_to_number` |  |  | D3EA r |  |  |  |  |
| `message` |  |  |  |  |  | D2EA | D326 r |
| `input_number` | D3B0 r | D369 | CF20 r | CF28 | CCFF ~ | D563 | D59D |
| `ask_number` | D3FD | D3B6 | CF93 r | CF9B ~ | CD73 r |  |  |
| `ask_number_from_1` | D413 | D3CC |  |  |  |  |  |
| `ask_yes_no` |  |  | D9DF r | D85B | DB1A |  |  |
| `ask_sure` | D7F6 | D7AF r |  |  |  |  |  |
| `clear_screen` |  |  | D597 r | D557 |  | CF3D r | CF50 |
| `play_song` | E652 r | E694 | EF3F r | ED90 | D3F9 r |  |  |
| `song_playing` | E667 r | E6A9 |  |  |  |  |  |
| `mul_div` | DAAE | DA67 |  |  |  | D67E r | D6B8 |
| `sub_0` | DAF4 | DAAD |  |  |  | CA31 r | CA31 |
| `lose_percent` | DB09 | DAC2 |  |  |  |  |  |
| `share` |  |  |  |  |  | D6A4 r | D6DE |
| `average` | DB8F | DB48 |  |  |  |  |  |
| `random` | DBDA | DB93 | D5FF | D5BF | DADC r | CA52 r | CA52 |
| `sub_0_byte` |  |  |  |  |  | CA12 r | CA12 |
| `copy` | ED51 6502 | EDE3 6502 |  |  |  |  |  |
| `same` | D9D4 | D98D |  |  |  |  |  |
| `swap_bytes` |  |  |  |  |  | CB80 r | CB80 |
| `nothing_1` |  |  | D4B6 |  | DB87 r |  |  |
| `same_owner` | DFB8 | DF83 |  |  |  |  |  |
| `are_neighbours` | DECF | DE9A r | E78B | E5DC r |  |  |  |
| `count_soldiers` | DF02 | DECD r |  |  |  |  |  |
| `menu` | D5E1 r | D59A | D309 r | D33B | D2B9 ~ | 03:B175 | 03:B1A6 |
| `portrait` |  |  |  |  |  | E73B | E76F r |
| `swap_words` |  |  |  |  |  | CB94 r | CB94 |
| `report` | 00:8ED7 | 00:8EC7 |  |  |  |  |  |
| `far_call` | EE00 6502 | EEF3 6502 | D565 r | D525 | D3D0 ~ |  |  |
| `fill` | ED31 6502 | EDC3 6502 | D3D1 | D403 | D411 ~ | CA97 | CA97 |
| `text_copy` | D9F7 | D9B0 | 00:8543 | 00:8534 | D37C | CAD9 r | CAD9 |
| `text_add` | DA0E | D9C7 |  |  |  |  |  |
| `text_length` | DA30 | D9E9 | D444 r | D41C | D42B | CA7E | CA7E |
| `capital` | DA46 | D9FF | D45D | D435 | D444 | CB30 | CB30 |
| `square_root` | DB20 | DAD9 r |  |  |  | CBCD 6502 | CBCD 6502 |
| `smaller` | DA90 | DA49 | D494 | D45A r | D47B r | CB5E | CB5E r |
| `larger` | DA9F | DA58 r | D4A5 | D46B r | D4AA r | CB6F | CB6F r |
| `wait_press` | CB59 r | CC59 | CB5A | CB5A | CA41 | D24B | D287 |
| `wait_6` | E68F r | E6D1 |  |  |  |  |  |
| `delay` | E675 r | E6B7 | E05C | DEB4 | DB5E | D704 | D73E |
| `input_digits` | D20A r | D1C3 | CD25 | CD2D | CB0B ~ | D3B3 | D3ED |
| `digits_of` | D399 r | D352 | CF09 | CF11 | CCE8 | D54C | D586 |
| `small_letter` | DA6B | DA24 |  |  |  |  |  |
| `text_compare` | 00:9688 | 00:968B | 00:851A | 00:850B | D829 r | CAB0 | CAB0 |
| `absolute` |  |  | D482 |  | D469 | CB4C | CB4C |
| `percent` | DAD2 | DA8B |  |  |  | D6D3 r | D70D |
| `add_to_30000` |  |  | DA56 r | D8CF |  |  |  |
| `mul_div_word` |  |  | DA84 r | D8FD |  |  |  |
| `different_owner` | 0A:97E2 | 0A:97F6 |  |  |  |  |  |
| `random_any` |  |  | EF33 r | ED84 |  | CA46 r | CA46 |
| `random_sign` |  |  |  |  | DAF2 r |  |  |
| `add_to_999` | DAE0 r | DA99 |  |  |  |  |  |
| `add_to_100_byte` |  |  | DA6B | D8E4 r |  |  |  |

Only in Bandit Kings: `wait_9`, `message_wait`, `locate_line`, `text_x`, `text_y`, `control_char`, `print_backspace`, `print_backspace_kanji`, `print_digit`, `text_code`, `message_begin`, `message_end`, `message_locate`, `message_clear_2`, `message_by`, `clear_main`, `yes_no`, `beep`, `play_season`, `play_season_2`, `play_season_new`, `start_memory`, `run_part`, `player_left`, `start_song_season`, `after_battle`, `run_part_5`, `battle`, `start_library`, `hero`, `person_abilities`, `person_ability`, `person_last_byte`, `sum_abilities`, `person_speech`, `hero_army`, `is_player`, `count_regions`, `status_0_or_3`, `region_owner`, `owner_is_leader`, `owner_is_player`, `list_1`, `list_2`, `list_3`, `sort_people`, `list_people`, `any_7A02`, `cannot_follow`, `empty_regions`, `rebuild_lists`, `take_from_1`, `take_from_2`, `take_from_3`, `remove_1`, `remove_2`, `remove_3`, `move_1_1`, `move_2_2`, `move_3_3`, `move_1_2`, `move_2_1`, `move_2_3`, `move_1_3`, `move_3_1`, `move_3_2`, `add_1`, `add_2`, `add_3`, `write_centred`, `success`, `menu_list`, `window_memory`, `window_memory_back`, `window_open`, `window_close`, `portrait_number`, `portrait_parts`, `portrait_colours`, `show_map`, `pick_region`, `ask_person`, `new_owner`, `side_people`, `side_total`, `find_army_entry`, `add_experience`, `person_power`, `lose_soldiers`, `sort_by_soldiers`, `pick_person`, `place_in_7238`
