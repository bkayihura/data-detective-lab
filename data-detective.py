"""
Data Detective Lab
-------------------
Reads a messy Twitter-style CSV dataset and:
  QUEST 1: cleans missing/invalid fields
  QUEST 2: finds the most viral tweet (highest Likes) WITHOUT max()
  QUEST 3: sorts all tweets by Likes, descending, using a custom
           Bubble Sort (NO .sort() / sorted())
  QUEST 4: searches tweets for a keyword and builds a new list

Every function reports how many rows had problems instead of crashing.
"""

import csv
import sys
import os

REQUIRED_FIELDS = ["Tweet Text", "Likes", "Retweets"]


def load_raw_data(filename):
    """
    Loads the CSV file into a list of dictionaries exactly as it is (messy).
    Handles: missing file, empty file, malformed rows.
    """
    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)

    if os.path.getsize(filename) == 0:
        print(f"Error: The file '{filename}' is empty.")
        sys.exit(1)

    raw_tweets = []
    try:
        with open(filename, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)

            # Edge case: file has no header row / no columns at all
            if reader.fieldnames is None:
                print("Error: CSV file has no header row. Cannot proceed.")
                sys.exit(1)

            missing_cols = [c for c in REQUIRED_FIELDS if c not in reader.fieldnames]
            if missing_cols:
                print(f"Error: CSV is missing required column(s): {missing_cols}")
                sys.exit(1)

            for row in reader:
                # Edge case: a completely blank line in the CSV
                if row is None or all((v is None or v.strip() == "") for v in row.values()):
                    continue
                raw_tweets.append(row)
    except csv.Error as e:
        print(f"Error: Could not parse CSV file ({e}).")
        sys.exit(1)

    if len(raw_tweets) == 0:
        print("Error: No usable rows found in the CSV file.")
        sys.exit(1)

    return raw_tweets


def clean_data(tweets):
    """
    QUEST 1: Handle missing fields.
    - Rows with missing/empty Tweet Text are dropped (nothing to analyze).
    - Empty Likes/Retweets are replaced with 0.
    - Non-numeric Likes/Retweets are treated as invalid, reported, replaced with 0.
    Returns a clean list of tweets. Prints a summary of what was fixed/dropped.
    """
    cleaned = []
    dropped_missing_text = 0
    fixed_numeric_fields = 0
    invalid_numeric_fields = 0

    for row in tweets:
        text = (row.get("Tweet Text") or "").strip()
        if text == "":
            dropped_missing_text += 1
            continue

        new_row = dict(row)
        new_row["Tweet Text"] = text

        for field in ["Likes", "Retweets"]:
            raw_value = (row.get(field) or "").strip()
            if raw_value == "":
                new_row[field] = 0
                fixed_numeric_fields += 1
            else:
                try:
                    new_row[field] = int(raw_value)
                except ValueError:
                    # e.g. someone typed "N/A" or "twelve"
                    new_row[field] = 0
                    invalid_numeric_fields += 1

        # normalize username too, since we use it in the shell script later
        new_row["Username"] = (row.get("Username") or "unknown_user").strip() or "unknown_user"

        cleaned.append(new_row)

    print("--- Data Cleaning Report ---")
    print(f"Rows dropped (missing Tweet Text): {dropped_missing_text}")
    print(f"Empty Likes/Retweets filled with 0: {fixed_numeric_fields}")
    print(f"Non-numeric Likes/Retweets replaced with 0: {invalid_numeric_fields}")
    print(f"Clean rows remaining: {len(cleaned)}\n")

    return cleaned


def find_viral_tweet(tweets):
    """
    QUEST 2: Loop through the list to find the tweet with the highest 'Likes'.
    Do NOT use the max() function.
    """
    if not tweets:
        return None

    top_tweet = tweets[0]
    for tweet in tweets[1:]:
        if tweet["Likes"] > top_tweet["Likes"]:
            top_tweet = tweet

    return top_tweet


def custom_sort_by_likes(tweets):
    """
    QUEST 3: Bubble Sort implementation.
    Sorts a COPY of the list by 'Likes' in descending order.
    NO .sort() or sorted() allowed.
    """
    sorted_tweets = list(tweets)  # don't mutate the original list
    n = len(sorted_tweets)

    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if sorted_tweets[j]["Likes"] < sorted_tweets[j + 1]["Likes"]:
                sorted_tweets[j], sorted_tweets[j + 1] = sorted_tweets[j + 1], sorted_tweets[j]
                swapped = True
        if not swapped:
            break  # already sorted, stop early

    return sorted_tweets


def search_tweets(tweets, keyword):
    """
    QUEST 4: Search for a keyword and extract matching tweets into a new list.
    Case-insensitive substring match on Tweet Text.
    """
    if not keyword or not keyword.strip():
        print("Warning: empty search keyword given, returning no results.")
        return []

    keyword = keyword.strip().lower()
    matches = []
    for tweet in tweets:
        if keyword in tweet["Tweet Text"].lower():
            matches.append(tweet)

    return matches


if __name__ == "__main__":
    # Load the messy data
    dataset = load_raw_data("twitter_dataset.csv")
    print(f"Loaded {len(dataset)} raw tweets.\n")

    # QUEST 1: Clean the data
    clean_dataset = clean_data(dataset)

    # QUEST 2: Find the most viral tweet
    viral_tweet = find_viral_tweet(clean_dataset)
    print("--- Most Viral Tweet ---")
    if viral_tweet:
        print(f"@{viral_tweet['Username']}: \"{viral_tweet['Tweet Text']}\" "
              f"({viral_tweet['Likes']} likes, {viral_tweet['Retweets']} retweets)\n")
    else:
        print("No tweets available.\n")

    # QUEST 3: Sort by Likes, descending
    ranked_tweets = custom_sort_by_likes(clean_dataset)
    print("--- Tweets Ranked by Likes (Top 5) ---")
    for tweet in ranked_tweets[:5]:
        print(f"{tweet['Likes']:>4} likes | @{tweet['Username']}: {tweet['Tweet Text']}")
    print()

    # QUEST 4: Search tweets for a keyword
    search_keyword = "python"
    results = search_tweets(clean_dataset, search_keyword)
    print(f"--- Search Results for '{search_keyword}' ({len(results)} found) ---")
    for tweet in results:
        print(f"@{tweet['Username']}: {tweet['Tweet Text']}")
