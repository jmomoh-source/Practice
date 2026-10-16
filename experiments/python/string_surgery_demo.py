"""
Python String Surgery & Text Preprocessing Experiments (Week 2)
Python equivalent of the string manipulation and base-conversion exercises
originally found in main.go.
"""
import re
from typing import List


def a_or_an(next_word: str) -> str:
    if not next_word:
        return "a"
    first_letter = next_word[0].lower()
    return "an" if first_letter in "aeiouh" else "a"


def uppercase_last_n(words: List[str], n: int) -> List[str]:
    if n <= 0:
        return list(words)
    start = max(0, len(words) - n)
    return words[:start] + [w.upper() for w in words[start:]]


def fix_single_quotes(text: str) -> str:
    return re.sub(r"'\s*([^']*?)\s*'", r"'\1'", text)


def is_punctuation(s: str) -> bool:
    return s in {".", ",", "!", "?", ":", ";"}


def join_with_punctuation(tokens: List[str]) -> str:
    result = ""
    for i, token in enumerate(tokens):
        if i > 0 and is_punctuation(token):
            result += token
        elif i > 0:
            result += " " + token
        else:
            result += token
    return result


def bin_to_decimal(bin_str: str) -> int:
    return int(bin_str, 2)


def hex_to_decimal(hex_str: str) -> int:
    return int(hex_str, 16)


if __name__ == "__main__":
    print('a_or_an("apple") ->', repr(a_or_an("apple")))
    print('uppercase_last_n(["this", "is", "so", "exciting"], 2) ->', uppercase_last_n(["this", "is", "so", "exciting"], 2))
    print('fix_single_quotes("\' awesome \'") ->', repr(fix_single_quotes("' awesome '")))
    print('join_with_punctuation(["hello", ",", "world", "!"]) ->', repr(join_with_punctuation(["hello", ",", "world", "!"])))
    print('bin_to_decimal("1010") ->', bin_to_decimal("1010"))
    print('hex_to_decimal("1E") ->', hex_to_decimal("1E"))
