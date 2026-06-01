def case_stats(text):
    # Guard against empty input
    if not text:
        return {
            "uppercase": 0,
            "lowercase": 0,
            "digit": 0,
            "other": 0
        }

    stats = {
        "uppercase": 0,
        "lowercase": 0,
        "digit": 0,
        "other": 0
    }

    for ch in text:
        if ch.isupper():
            stats["uppercase"] += 1
        elif ch.islower():
            stats["lowercase"] += 1
        elif ch.isdigit():
            stats["digit"] += 1
        else:
            stats["other"] += 1

    return stats


# Two-line test
text = "Hello123! World"
result = case_stats(text)
print(result)
print(sum(result.values()) == len(text))