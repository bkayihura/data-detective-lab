#!/bin/bash
# top_users.sh
# Finds the Top 5 most active users (by number of tweets) in twitter_dataset.csv
# Usage: ./top_users.sh [path_to_csv]

FILE="${1:-twitter_dataset.csv}"

if [ ! -f "$FILE" ]; then
    echo "Error: file '$FILE' not found."
    exit 1
fi

echo "Top 5 most active users in $FILE:"
echo "----------------------------------"

# 1. cut       -> pull out just the Username column (column 2), skip the header row
# 2. sort      -> group identical usernames together so uniq can count them
# 3. uniq -c   -> collapse duplicates into a single line prefixed with a count
# 4. sort -rn  -> sort those counts numerically, highest first
# 5. head -5   -> keep only the top 5 users
tail -n +2 "$FILE" | cut -d',' -f2 | sort | uniq -c | sort -rn | head -5
