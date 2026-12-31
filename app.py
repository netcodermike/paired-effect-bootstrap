import math
import random
from statistics import mean

def analyze(data):
    before, after = data["before"], data["after"]
    draws, seed = data["draws"], data["seed"]
    if (not isinstance(before, list) or not isinstance(after, list) or len(before) != len(after) or
            not 2 <= len(before) <= 500 or type(draws) is not int or not 100 <= draws <= 10000):
        raise ValueError("Provide 2–500 paired values and 100–10,000 draws")
    if type(seed) is not int:
        raise ValueError("Provide an integer seed for reproducible draws")
    if not all(type(value) in (int, float) and math.isfinite(value) for column in (before, after) for value in column):
        raise ValueError("Paired measurements must be finite numbers")
    confidence = data.get("confidence", .95)
    if type(confidence) not in (int, float) or not 0 < confidence < 1:
        raise ValueError("Confidence must be between 0 and 1, exclusive")
    differences = [b-a for a,b in zip(before,after)]
    if not all(map(math.isfinite,differences)):
        raise ValueError("Differences must be finite")
    rng = random.Random(seed)
    means = sorted(mean(rng.choices(differences, k=len(differences))) for _ in range(draws))
    tail = (1 - confidence) / 2
    result = {"mean": mean(differences), "lower": means[int(tail * (draws - 1))],
              "upper": means[int((1-tail) * (draws - 1))]}
    if "confidence" in data:
        result["confidence"] = confidence
    return result

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8-sig")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
