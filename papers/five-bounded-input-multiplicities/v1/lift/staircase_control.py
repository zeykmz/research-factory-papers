"""Test whether relaxing the cap profile restores a common nine-slot order."""
from itertools import product


def wires_for(k, word):
    # This is a physical DAG on the ordered contacts, with a fresh terminal after each block.
    # A skipped increment stays on its count at the next layer.
    paid = {}
    blocks = [[i for i, digit in enumerate(word, 1) if digit == x] for x in range(5)]
    for j, slots in enumerate(blocks):
        counts = range(min(j, k - 1), max(0, k - (5 - j)) - 1, -1)
        for rank, slot in zip(counts, slots):
            paid[j, rank] = slot
    wires = set()
    for pos, rank in paid:
        slot = paid[pos, rank]
        if rank == 0:
            wires.add((0, slot))
        if rank + 1 == k:
            wires.add((slot, 10))
        for (later, new_rank), dest in paid.items():
            if later > pos and new_rank == rank + 1:
                wires.add((slot, dest))
    return wires


def accepted(word, wires, bits):
    reached = {0}
    for idx, digit in enumerate(word, 1):
        if bits[digit] and any((i, idx) in wires for i in reached):
            reached.add(idx)
    return any((i, 10) in wires for i in reached)


def main():
    word = (0, 1, 1, 2, 2, 2, 3, 3, 4)
    for k in (3, 4):
        wires = wires_for(k, word)
        for bits in product((0, 1), repeat=5):
            if accepted(word, wires, bits) != (sum(bits) >= k):
                raise ValueError((k, bits, wires))
        print(f"threshold {k}: all 32 assignments passed, {len(wires)} selected free wires")


if __name__ == "__main__":
    main()
