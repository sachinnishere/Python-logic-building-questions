# Q01 – Personal Username Analyzer

## Overview
A beginner-level Python project that takes a user's full name, favourite word, and birth year, performs different string operations, and generates a username using the collected information.

## Concepts Practised
- String input using `input()`
- Type conversion using `int()` and `str()`
- String capitalization using `capitalize()`
- Finding string length using `len()`
- Replacing characters using `replace()`
- String slicing
- Counting character occurrences using `count()`
- Checking string endings using `endswith()`
- String concatenation using `+`
- Boolean values

## Program Features
1. Collects the user's full name, favourite word, and birth year.
2. Capitalizes the first character of the full name.
3. Calculates the total number of characters in the full name.
4. Replaces spaces in the full name with underscores.
5. Extracts the first three characters of the full name.
6. Calculates the favourite word's length.
7. Counts the occurrences of the letter `a`.
8. Checks whether the favourite word ends with `s`.
9. Generates a username in this format:

   `modified_name_favouriteword_birthyear`

## Example Output

```text
enter your full name: vicky kumar
enter your favorite word: gaming
enter your birth year: 2002

full name: vicky kumar
favorite word: gaming
birth year: 2002

capitalizing first character: Vicky kumar
character count: 11
modified name: vicky_kumar
first three characters: vic

favorite word length: 6
how many times 'a' appeared: 1
checking if favorite word ends with 's': False

final username: vicky_kumar_gaming_2002
```

## Learning Objective
The objective of this exercise was to understand and practise Python string operations and learn how to combine multiple string values to generate a single output.

## Limitations
- The program assumes that the user enters a non-empty full name.
- It does not perform advanced username validation.
- It is a basic practice project, not a production-ready username generator.

## Status
Completed – Practice Exercise 01 (Python Strings).