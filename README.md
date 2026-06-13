COMP1117 · Computer Programming
===============================

A collection of coursework from HKU's introductory programming class — three
assignments that move from classical ciphers through data processing to
table-based command parsing.  Nothing fancy, just the kind of problems that
force you to think about state, iteration, and edge cases before the deadlines
do it for you.

Everything here runs on vanilla Python 3.  No third-party packages, no
virtual environment, no surprises.

--------------------------------------------------------------------------------

Assignment 2 · Vigenère Cipher
--------------------------------------------------------------------------------

A two-mode Vigenère implementation.  Mode 1 encrypts, mode 2 decrypts —
both using the autokey variant where the key stream grows as you go.

|        | Value                                  |
|--------|----------------------------------------|
| File   | [`assignment2/cipher.py`](assignment2/cipher.py) |
| Input  | 3 lines — mode, text, keyword           |
| Output | A single line of transformed text       |

**How it reads input**

| Line | Content            | Notes                      |
|------|--------------------|----------------------------|
| 1    | `1` or `2`         | Encryption or decryption   |
| 2    | Plaintext / cipher | Uppercase letters only     |
| 3    | Keyword            | Uppercase letters only     |

**What each mode does**

| Mode | Behaviour                                                                 |
|------|---------------------------------------------------------------------------|
| 1    | Encrypts by shifting each plaintext letter by the corresponding key letter's offset.  The key stream is `keyword + plaintext`. |
| 2    | Decrypts by reversing the shift.  Starts from the given keyword; each decrypted letter is appended to the key stream on the fly (autokey). |

**A quick run-through**

| Step | What you type | What it means      |
|------|---------------|--------------------|
| 1    | `1`           | Encrypt mode       |
| 2    | `HELLO`       | The message        |
| 3    | `KEY`         | The keyword        |
| —    | `RIJVS`       | The ciphertext out |

--------------------------------------------------------------------------------

Assignment 3 · Student Grade Report
--------------------------------------------------------------------------------

Reads a student roster and a set of grade records, then prints a formatted
report.  Comes with per-subject statistics, a pass-rate check, and a top-3
leaderboard sorted by total score.

|        | Value                                       |
|--------|---------------------------------------------|
| File   | [`assignment3/report.py`](assignment3/report.py) |
| Input  | Multi-line structured text (see below)      |
| Output | Printed report to stdout                    |

**Input structure**

| Line(s)           | Format                    | Example             |
|-------------------|---------------------------|---------------------|
| 1                 | `n` (student count)       | `3`                 |
| 2 … n+1           | `id,name`                 | `S001,Alice`        |
| n+2               | `m` (grade count)         | `6`                 |
| n+3 … n+m+2       | `id,subject,score`        | `S001,Math,85.5`    |

**What the report contains**

| Section            | Details                                                        |
|--------------------|----------------------------------------------------------------|
| Overview           | Total students, total subjects, overall average score         |
| Subject analysis   | For each subject: average, max, min, and pass rate (≥60)      |
| Top-3 ranking      | Student ID, name, and total score, sorted descending          |

The pass-rate threshold is hard-coded at 60 — because some things in life are
absolute, and a pass is a pass.

--------------------------------------------------------------------------------

Assignment 4 · Two Small Tools
--------------------------------------------------------------------------------

Two standalone scripts.  One mangles strings; the other behaves like a
lightweight in-memory CSV database with three commands.

**4.1 — String Transformer**

|        | Value                                                  |
|--------|--------------------------------------------------------|
| File   | [`assignment4/transform_string.py`](assignment4/transform_string.py) |
| Input  | One line of text                                       |
| Output | One line of transformed text                           |

The transformation does two things, in order.  First, it walks through the
string and toggles the case of each alphabetic character — the toggle flips
only when a letter is encountered, so spaces and punctuation do not affect the
pattern.  Second, it reverses the order of words (space-delimited tokens) in
the resulting string.

**4.2 — Table Operator**

|        | Value                                                 |
|--------|-------------------------------------------------------|
| File   | [`assignment4/table_operator.py`](assignment4/table_operator.py) |
| Input  | A CSV table followed by a sequence of commands        |
| Output | The final state of the table, printed row by row      |

The program reads a header row and several data rows, then accepts a list of
operations to mutate the table in place.

**Available commands**

| Command                       | What it does                                           |
|-------------------------------|--------------------------------------------------------|
| `filter column=value`         | Keeps only rows where the named column matches `value` |
| `append val1,val2,…`          | Appends a new row (must match the column count)        |
| `delete index`                | Removes the row at the given 1-based index             |

**Input layout**

| Lines           | Purpose                                    |
|-----------------|--------------------------------------------|
| 1               | Number of data rows (header excluded)      |
| 2 … n+1         | Header row, then data rows (CSV)           |
| n+2             | Number of commands                         |
| n+3 … end       | One command per line                       |

Orders matter, mutations stack, and there is no undo — so choose your `delete`
calls wisely.

--------------------------------------------------------------------------------

Running things

All scripts read from stdin and write to stdout.  You can type input by hand
or pipe it from a file.

| What you want to run          | How                                    |
|-------------------------------|----------------------------------------|
| Cipher (interactive)          | `python assignment2/cipher.py`         |
| Cipher (with a prepared file) | `python assignment2/cipher.py < in.txt` |
| Grade report                  | `python assignment3/report.py < data.txt` |
| String transformer            | `python assignment4/transform_string.py` |
| Table operator                | `python assignment4/table_operator.py` |

No input validation to speak of — feed them well-formed data and they'll
behave.  Feed them garbage and they'll let you know, one way or another.
