def build_rules(fields, reverse=False):
    if isinstance(fields, str):
        return [(fields, reverse)]

    rules = []
    for field in fields:
        if isinstance(field, tuple):
            rules.append(field)
        else:
            rules.append((field, reverse))
    return rules

def make_comparator(rules):
    def compare(a, b):
        for field, reverse in rules:
            av = a[field]
            bv = b[field]
            if av < bv:
                return 1 if reverse else -1
            if av > bv:
                return -1 if reverse else 1
        return 0
    return compare
