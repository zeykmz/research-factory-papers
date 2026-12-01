"""Check the neutral-reply argument against direct five-variable truth tables."""

from itertools import permutations


def trees(start, stop):
    if stop - start == 1:
        yield start
        return
    for split in range(start + 1, stop):
        for left in trees(start, split):
            for right in trees(split, stop):
                for connective in ("and", "or"):
                    yield connective, left, right


def evaluate(tree, mask):
    if isinstance(tree, int):
        return bool(mask & (1 << tree))
    connective, left, right = tree
    a, b = evaluate(left, mask), evaluate(right, mask)
    return (a and b) if connective == "and" else (a or b)


def neutral_restriction(tree, leaf):
    """Return the residual tree and neutral reply, or None for an absent leaf."""
    if isinstance(tree, int):
        return None
    connective, left, right = tree
    if left == leaf or right == leaf:
        return (right if left == leaf else left), int(connective == "and")
    reduced = neutral_restriction(left, leaf)
    if reduced is not None:
        subtree, reply = reduced
        return (connective, subtree, right), reply
    reduced = neutral_restriction(right, leaf)
    if reduced is not None:
        subtree, reply = reduced
        return (connective, left, subtree), reply
    return None


def conjunctions(tree):
    if isinstance(tree, int):
        return 0
    op, left, right = tree
    return int(op == "and") + conjunctions(left) + conjunctions(right)


def main():
    size = 5
    count = orders = queries = 0
    for tree in trees(0, size):
        count += 1
        table = [evaluate(tree, mask) for mask in range(1 << size)]
        expected = conjunctions(tree)
        for order in permutations(range(size)):
            orders += 1
            residual = tree
            prefix = known = 0
            for leaf in order:
                bit = 1 << leaf
                # Pivotality in the original truth table under the fixed prefix.
                assert any((mask & known) == prefix and table[mask] != table[mask ^ bit]
                           for mask in range(1 << size))
                queries += 1
                if residual == leaf:
                    reply = 0
                else:
                    residual, reply = neutral_restriction(residual, leaf)
                known |= bit
                if reply:
                    prefix |= bit
            assert not table[prefix] and prefix.bit_count() == expected
    print(f"{count} trees, {orders} orders, {queries} pivotal queries")


if __name__ == "__main__":
    main()
