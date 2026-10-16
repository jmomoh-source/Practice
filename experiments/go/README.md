# Text Processing & String Surgery in Go (Golang)

This folder contains experimental string surgery and text manipulation utilities written in Go, demonstrating high-performance text normalization and parsing techniques corresponding to **Week 2: String Surgery & Text Processing**.

## Implemented Functions in `main.go`
1. `aOrAn(nextWord)`: Determines whether to use the article "a" or "an" based on leading vowel/consonant rules.
2. `uppercaseLastN(words, n)`: Modifies the trailing $N$ words of a token array to uppercase.
3. `fixSingleQuotes(text)`: Cleans erratic whitespace inside single quotes using regular expressions (`' awesome '` $\rightarrow$ `'awesome'`).
4. `isPunctuation(s)`: Validates whether a token represents standard punctuation marks.
5. `joinWithPunctuation(tokens)`: Merges an array of token strings while intelligently eliminating erroneous whitespace before punctuation marks.
6. `binToDecimal(binStr)` & `hexToDecimal(hexStr)`: Fast base conversion algorithms.

## Running the Code
```bash
go run main.go
```
