"""Level 4: too many combinations, too many values.

Here you cannot test everything by hand. For each exercise, first ask yourself:
is the problem the number of COMBINATIONS of options (pairwise testing),
or the number of possible VALUES (property-based testing with Hypothesis)?
"""


def rental_price(car, insurance, season, driver, pickup):
    """Computes the price of a car rental for one day, in euros.

    The price is the sum of five amounts, one per option. They are independent:
    the amount of an option never depends on the other options.

    - car: "city" 30, "family" 50, "van" 80
    - insurance: "none" 0, "basic" 10, "full" 20
    - season: "low" 0, "mid" 5, "high" 15
    - driver: "adult" 0, "senior" 4, "young" 12
    - pickup: "agency" 0, "station" 6, "airport" 9
    - any other value: raises ValueError

    Tip: 5 options with 3 values each make 243 combinations. Choose a small set of
    cases (about 15) in which every PAIR of values appears at least once.
    """
    options = [
        (car, ("city", "family", "van")),
        (insurance, ("none", "basic", "full")),
        (season, ("low", "mid", "high")),
        (driver, ("adult", "senior", "young")),
        (pickup, ("agency", "station", "airport")),
    ]
    for value, allowed in options:
        if value not in allowed:
            raise ValueError(f"unknown option: {value}")

    price = {"city": 30, "family": 50, "van": 80}[car]
    if insurance == "full":
        price += 20
    elif insurance == "basic":
        price += 10
    if season == "high":
        price += 15
    elif season == "mid":
        price += 5
    if driver == "young":
        price += 12
    elif driver == "senior":
        price += 4
    if pickup == "airport" and insurance != "full":
        price += 9
    elif pickup == "station":
        price += 6
    return price


class RowCodec:
    """Turns a list of texts into one line of text, and back.

    - encode(fields): joins the fields with ";"
    - inside a field, ";" is written "\\;" and "\\" is written "\\\\"
    - decode(line): gives back exactly the list that was encoded
    - fields may contain any characters, and may be empty
    - examples: ["a", "b"] gives "a;b", and ["a;b", "c"] gives "a\\;b;c"
    - encode with an empty list: raises ValueError
    - decode only ever receives lines produced by encode

    Tip: you cannot list every possible text. Which rule links encode and decode,
    whatever the fields are?
    """

    def encode(self, fields):
        if not fields:
            raise ValueError("no fields")
        return ";".join(f.replace("\\", "\\\\").replace(";", "\\;") for f in fields)

    def decode(self, line):
        fields = []
        current = ""
        escaped = False
        for c in line:
            if escaped:
                current += c
                escaped = False
            elif c == "\\":
                escaped = True
            elif c == ";":
                fields.append(current)
                current = ""
            else:
                current += c
        if current:
            fields.append(current)
        return fields


def split_bill(total_cents, people):
    """Splits a bill between several people, as fairly as possible, in cents.

    - returns a list with one share per person
    - the shares add up to exactly total_cents
    - two shares never differ by more than 1 cent
    - the largest shares come first
    - example: 100 cents for 3 people gives [34, 33, 33]
    - total_cents negative, or people below 1: raises ValueError

    Tip: three of these rules are true for every bill. You can check them without
    ever computing the expected list.
    """
    if total_cents < 0:
        raise ValueError("negative total")
    if people < 1:
        raise ValueError("nobody to pay")
    share, rest = divmod(total_cents, people)
    return [share + 1] * rest + [share] * (people - rest)
