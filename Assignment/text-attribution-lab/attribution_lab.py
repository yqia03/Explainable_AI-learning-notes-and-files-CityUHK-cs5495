"""Show why a word's single-deletion score can hide a phrase interaction."""
from collections.abc import Sequence

WEIGHTS = {"clear": 2, "calm": 1, "crowded": -2}

def score(words: Sequence[str]) -> int:
    """Hand-written rating for fictional library experiences; not a model fit."""
    main = sum(WEIGHTS.get(word, 0) for word in words)
    phrase = sum(a == "not" and b == "crowded" for a, b in zip(words, words[1:]))
    return main + 4 * phrase

def drop(words: Sequence[str], positions: set[int]) -> int:
    if any(i < 0 or i >= len(words) for i in positions):
        raise IndexError("deletion index outside input")
    return score(words) - score([word for i, word in enumerate(words) if i not in positions])

def demo() -> str:
    words = "clear signs not crowded".split()
    singles = [f"{word}={drop(words,{i}):+d}" for i, word in enumerate(words)]
    return (f"Input: {' '.join(words)}\n"
            f"Score: {score(words):+d}\n"
            f"Individual deletions: {', '.join(singles)}\n"
            f"Paired deletion (not crowded): {drop(words,{2,3}):+d}\n")

if __name__ == "__main__":
    print(demo(), end="")
