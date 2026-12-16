# Bincom Python Basic Developer Test

By Hemenseter Joshua Amos-Penda

## Setup
 I used Python 3 and PostgreSQL, python -m pip install psycopg2-binary, and created a database called `bincom`.

## Files
- colours.py: Q1-5, mean, most worn, median, variance, probability of red
- save_db.py: Q6, saves colours and frequencies to PostgreSQL
- search.py: Q7, recursive search (prints the position, or -1 if not found)
- binary.py: Q8, random 4-digit binary number converted to base 10
- fibonacci.py: Q9, sum of the first 50 Fibonacci numbers, starting from 0
- ones.py: outputs 1 for every three 1s in a row

Run any file with `python filename.py`.

## How I interpreted the questions
- Mean colour: I could not add up colours, so I averaged how many times each colour appears, then picked the colour with the count closest to that(Orange and Red, tied with 9 each)
- Median colour: I sorted the colours alphabetically, then took the one in the middle(The 48th of 95), which was green
- BLEW and ARSH: I chose not to assume that they were typos, and treated them as separate colours.
