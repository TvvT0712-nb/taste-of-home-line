"""Taste of home, one line, one trick.

Twelve candidates scored on: a concrete home detail, a trick a
reader can actually steal, and a turn that makes it a line rather
than a recipe. The winner prints; the pool stays for the judges.
"""

CANDIDATES = [
    "Taste of home is my mother's soup, and the trick is she salts it twice: once for the pot, once for whoever is crying at the table.",
    "Home tastes like burnt garlic rice; the trick is my dad scraped the pan bottom into every bowl so nobody fought over the best part.",
    "My grandmother's dumplings taste like home because she always hid one coin-shaped carrot inside, and whoever found it washed up.",
    "Taste of home: tea so sweet it hurt, because my grandfather stirred in honey while telling the same story, and nobody ever stopped him.",
    "Home is the smell of oranges on a radiator; the trick was my mother drying the peels there all winter so the flat never smelled like winter.",
    "My father's trick for home: he buttered toast on both sides, said a house should never have a dry side.",
    "Taste of home is soup from a chipped blue bowl; the trick is we never replaced it, so every meal started with the same small argument.",
    "Grandma put a spoonful of jam in the gravy and called it the house secret; the trick was never telling Grandpa for forty years.",
    "Home tastes like the corner piece of cake, because my mother cut it that way on purpose and pretended it was an accident every Sunday.",
    "The trick to my childhood kitchen: my mother cooked with the radio loud, so the rice always had a song to absorb.",
    "Taste of home is pickles from a jar with no label; the trick is my uncle wrote the year on the lid and we ate history in order.",
    "My sister's trick: she froze leftover soup in ice trays, so home could be dropped into any bad day, one cube at a time.",
]

HOME_WORDS = ("mother", "father", "grandmother", "grandma", "grandfather",
              "dad", "uncle", "sister", "home", "kitchen", "house")
TRICK_WORDS = ("trick", "secret", "because", "so ", "always", "never")


SENSORY_WORDS = ("smell", "tastes", "taste", "burnt", "sweet", "oranges",
                 "garlic", "honey", "jam", "pickles", "soup")


def score(line):
    low = line.lower()
    points = 0
    points += 3 * sum(w in low for w in HOME_WORDS)
    points += 2 * sum(w in low for w in TRICK_WORDS)
    points += 2 * sum(w in low for w in SENSORY_WORDS)
    points += 4 if "trick" in low else 0
    points += 2 if any(ch.isdigit() for ch in line) else 0
    words = len(line.split())
    points -= abs(words - 26) // 6
    return points


def best():
    return max(CANDIDATES, key=score)


if __name__ == "__main__":
    print(best())
