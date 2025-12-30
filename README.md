# DebateDraw
#### Description:

DebateDraw is a program which can be used to generate draws for a parlimentary debate competiton of the WSDC format. In this format, 2 teams have to debate on a motion(topic) and are marked by one or more adjudicators (judges). A team can either be on side 'proposition', and speak in favour of the topic, or side 'opposition', speaking against the topic.

This program would take a list of team names, followed by a list of names of adjudicators. It would then randomly alot each team a matchup, motion to debate on, the side they would be on and the adjudicators who would mark them. Each team would have to debate in 4 such rounds. Since the pairings and adjudicator allocations are randomised, so each run produces a fresh draw .

## Files

### `project.py`
This is the main program file for DebateDraw. It contains:

- `Team` class: represents a debating team with a `name`. This keeps the program extensible so more attributes can be added later (wins, points, institution, speaker names, and so on).
- `Adju` class: represents an adjudicator with a `name`. Like `Team`, it is structured as an object for future expansion (school, rank, conflicts, and feedback scores).
- `main()`: the entry point that welcomes the user, collects team and adjudicator data, then loops through four rounds. In each round it prints the motion and the draw table.
- `get_num_teams()`: repeatedly prompts the user until they enter a positive even number of teams. Evenness is required because every match needs two teams.
- `gen_team_data(n)`: collects `n` team names and stores `Team` objects in the global `teams` list.
- `gen_adj_data()`: collects adjudicator names and stores `Adju` objects in the global `adjs` list. It enforces that the number of adjudicators must be at least half the number of teams (so there is at least one adjudicator per debate room).
- `make_draws()`: creates a fresh draw for the round. It copies the `teams` and `adjs` lists into local lists so it can safely remove selected teams and adjudicators without permanently modifying the original data. It then repeatedly:
  1) decides how many debates (“matches”) remain,
  2) calculates adjudicators per match based on remaining adjudicators and remaining matches,
  3) randomly pops that many adjudicators for the room,
  4) randomly pops two teams and assigns them to opposition and proposition,
  5) stores the result as a dictionary for tabulate to render.
  Finally it formats the draw as a table using `tabulate` with the `pipe` format.
- `get_random_motion()`: fetches a random motion from the Hugging Face dataset server using two HTTP requests: one to learn the total number of rows, and a second to retrieve a single random row by offset. It returns the `motion` string.

### `project_test.py`

This file contains automated tests written using **pytest** to verify the correctness of the program in `project.py`.

The tests included are:

- **`test_make_draws`**  
  Ensures that `make_draws()` returns a string and that the generated draw contains valid team and adjudicator names.

- **`test_team_stores_name`**  
  Confirms that the `Team` class correctly stores the team name when an object is created.

- **`test_adju_stores_name`**  
  Confirms that the `Adju` class correctly stores the adjudicator name when an object is created.

These tests help ensure that the core functionality of the program works as intended and that the classes behave correctly.

---

## How to Run Tests

To run the tests locally, execute:

```bash
pytest project_test.py
```
## Design choices and trade-offs

DebateDraw uses objects (`Team` and `Adju`) rather than raw strings to keep the design clean and extensible. Even though the current version only needs names, representing teams and adjudicators as objects makes it easy to add tournament features later, such as tracking wins and points, enforcing institution clashes, adding adjudicator rankings, or generating power-paired rounds.

The draw generation uses random selection with “without replacement” removal (`pop` on random indices). This guarantees that a team appears in exactly one debate per round and that each adjudicator assigned to a room is not reused in the same round. A deliberate trade-off is that the program does not attempt fairness across rounds (for example, ensuring the same teams do not repeatedly face each other, or rotating who gets more adjudicators when distribution is uneven). The current focus is a straightforward random draw generator that is easy to understand and modify.

The motion system is powered by an online dataset rather than a hardcoded list so the program stays fresh and can produce motions from a large pool. This does mean DebateDraw requires an internet connection when fetching motions.

## How to run

Install dependencies:

- `pip install tabulate requests`

Run:

- `python project.py`

Then follow the prompts to enter teams and adjudicators. DebateDraw will print four rounds of motions and draw tables.
