# Data Detective Lab

Analyzes a messy Twitter-style CSV dataset: cleans bad rows, finds the most
viral tweet, ranks tweets by likes with a hand-written sort, and searches by
keyword — plus a shell one-liner for the top 5 most active users.

## Files

| File | What it does |
|---|---|
| `data-detective.py` | Main script — cleaning, viral tweet finder, custom sort, keyword search |
| `twitter_dataset.csv` | The dataset (columns: `Tweet_ID, Username, Tweet Text, Likes, Retweets`) |
| `top_users.sh` | Shell script — prints the Top 5 most active users |

## How to run

```bash
python3 data-detective.py
./top_users.sh
```

Make sure `twitter_dataset.csv` is in the same folder, or pass a path:

```bash
./top_users.sh path/to/your.csv
```

## What each quest does

- **Quest 1 – `clean_data`**: drops rows with a missing/blank Tweet Text,
  fills empty `Likes`/`Retweets` with `0`, and converts them to `int`.
  Anything non-numeric (e.g. `"N/A"`) is also caught and reset to `0`.
  A summary of what was dropped/fixed is printed.
- **Quest 2 – `find_viral_tweet`**: manual loop (no `max()`) that tracks the
  tweet with the highest `Likes` seen so far.
- **Quest 3 – `custom_sort_by_likes`**: a Bubble Sort (no `.sort()` /
  `sorted()`) that orders tweets by `Likes`, descending.
- **Quest 4 – `search_tweets`**: case-insensitive keyword search that builds
  a new list of matching tweets.

## Edge cases handled

- CSV file missing or empty → clear error message, exits instead of crashing.
- CSV missing required columns → clear error message, exits.
- Blank rows in the CSV → skipped.
- Missing Tweet Text → row dropped (reported in the cleaning summary).
- Missing or non-numeric Likes/Retweets → replaced with `0` (reported).
- Missing Username → replaced with `unknown_user` so the shell script still works.
- Empty search keyword → returns no results with a warning instead of erroring.

## Notes

If you're using the official dataset from the course, replace
`twitter_dataset.csv` with the real file, keeping the same column names
(or update `REQUIRED_FIELDS` / the `cut -f2` column index in `top_users.sh`
to match your actual header order).
