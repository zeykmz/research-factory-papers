"""Generate unlabeled unrooted trees by leaf extensions, from raw specification."""
from pathlib import Path
import json
import sys


def identity(tree):
    def visit(v, parent):
        return "(" + "".join(sorted(visit(w, v) for w in tree[v] if w != parent)) + ")"
    return min(visit(v, None) for v in range(len(tree)))


def main():
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
    trees = {"()": ((),)}
    strata = {}
    for n in range(2, max(spec["orders"]) + 1):
        children = {}
        for tree in trees.values():
            for i in range(n-1):
                graph = list(tree) + [(i,)]
                graph[i] += (n-1,)
                children.setdefault(identity(graph), tuple(graph))
        trees = children
        if n in spec["orders"]:
            strata[str(n)] = sorted(f"{n}/{key}" for key in trees)
    print(json.dumps({"strata": strata}, indent=2))


if __name__ == "__main__":
    main()
