import json
import sys
from functools import cache
from itertools import product
from pathlib import Path


def opposite_neighbors(colors, classes):
    return tuple(
        tuple(
            tuple(
                other for other, other_color in enumerate(colors)
                if color != other_color and labels[world] == labels[other]
            )
            for world, color in enumerate(colors)
        )
        for labels in classes
    )


def evolve(mask, colors, neighbors, horizon):
    live = frozenset(range(len(colors)))
    history = [live]
    for _ in range(horizon):
        retained = set()
        for world in live:
            sees_a = any(other in live for other in neighbors[0][world])
            sees_b = any(other in live for other in neighbors[1][world])
            row = 4 * colors[world] + 2 * sees_a + sees_b
            if mask & (1 << row):
                retained.add(world)
        live = frozenset(retained)
        history.append(live)
    return tuple(history)


def death(history, root):
    return next((time for time, live in enumerate(history) if root not in live), None)


def path_classes(labels):
    classes = [list(range(len(labels) + 1)) for _ in range(2)]
    for left, agent in enumerate(labels):
        classes[agent][left + 1] = left
    return tuple(tuple(labels) for labels in classes)


def valid_projection(case, colors, labels, root, images):
    if not (len(colors) == len(images) == len(labels) + 1 and 0 <= root < len(colors)):
        return False
    if images[root] != case["target"]:
        return False
    source_colors = case["colors"]
    if any(
        not (0 <= image < len(source_colors)) or color != source_colors[image]
        for color, image in zip(colors, images, strict=True)
    ):
        return False
    if any(left == right for left, right in zip(labels, labels[1:])):
        return False
    for left, agent in enumerate(labels):
        if agent not in (0, 1) or colors[left] == colors[left + 1]:
            return False
        source_class = case[("a", "b")[agent]]
        if source_class[images[left]] != source_class[images[left + 1]]:
            return False
    return True


def one_arm_projection(neighbors, source_root, labels):
    layers = [{source_root: None}]
    for agent in labels:
        layer = {}
        for source in layers[-1]:
            for witness in neighbors[agent][source]:
                layer.setdefault(witness, source)
        if not layer:
            return None
        layers.append(layer)
    source = next(iter(layers[-1]))
    arm = []
    for layer in reversed(layers[1:]):
        arm.append(source)
        source = layer[source]
    return tuple(reversed(arm))


def minimal_path(case):
    root = case["target"]
    if root is None:
        if case["colors"]:
            raise ValueError("a missing target is only valid for an empty source")
        return [None, None], None
    mask, horizon = case["mask"], case["horizon"]
    colors = case["colors"]
    neighbors = opposite_neighbors(colors, (case["a"], case["b"]))
    source_death = death(evolve(mask, colors, neighbors, horizon), root)
    for size in range(1, 2 * horizon + 2):
        for path_root in range(size):
            path_colors = tuple(colors[root] ^ ((index - path_root) % 2) for index in range(size))
            for first_agent in range(2) if size > 1 else (0,):
                labels = tuple(first_agent ^ (index % 2) for index in range(size - 1))
                path_neighbors = opposite_neighbors(path_colors, path_classes(labels))
                if death(evolve(mask, path_colors, path_neighbors, horizon), path_root) != source_death:
                    continue
                left = one_arm_projection(neighbors, root, reversed(labels[:path_root]))
                right = one_arm_projection(neighbors, root, labels[path_root:])
                if left is None or right is None:
                    continue
                images = left[::-1] + (root,) + right
                witness = (path_colors, labels, path_root, images)
                if not valid_projection(case, *witness):
                    raise AssertionError("the computed projection violates the path specification")
                return [source_death, size], witness
    raise AssertionError(f"no path found within the claimed bound for {case['id']}")


def latest_survival_arm(neighbors, life, source_root, agent, horizon):
    arm = []
    source = source_root
    for _ in range(horizon):
        choices = neighbors[agent][source]
        if not choices:
            break
        source = max(choices, key=life.__getitem__)
        arm.append(source)
        agent ^= 1
    return tuple(arm)


def verify_construction(mask, colors, neighbors, horizon):
    source_history = evolve(mask, colors, neighbors, horizon)
    life = tuple(sum(source in live for live in source_history) for source in range(len(colors)))
    for source_root in range(len(colors)):
        left = latest_survival_arm(neighbors, life, source_root, 0, horizon)
        right = latest_survival_arm(neighbors, life, source_root, 1, horizon)
        root = len(left)
        images = left[::-1] + (source_root,) + right
        labels = tuple((edge + root - 1) % 2 for edge in range(len(images) - 1))
        path_colors = tuple(colors[source] for source in images)
        path_history = evolve(mask, path_colors, opposite_neighbors(path_colors, path_classes(labels)), horizon)
        for time in range(horizon + 1):
            for vertex, source in enumerate(images):
                depth = abs(vertex - root)
                if depth + time > horizon:
                    continue
                ancestors = images[vertex + 1:root + 1] if vertex < root else images[root:vertex]
                if any(life[ancestor] < time for ancestor in ancestors):
                    continue
                if (vertex in path_history[time]) != (source in source_history[time]):
                    raise AssertionError("maximal-witness construction violates the induction invariant")


@cache
def partitions(size):
    if size == 0:
        return ((),)
    return tuple(
        prefix + (label,)
        for prefix in partitions(size - 1)
        for label in range(max(prefix, default=-1) + 2)
    )


def verify_small_models():
    for size in range(1, 4):
        for colors in product(range(2), repeat=size):
            for classes in product(partitions(size), repeat=2):
                neighbors = opposite_neighbors(colors, classes)
                for mask in range(256):
                    verify_construction(mask, colors, neighbors, horizon=4)


def negative_controls(cases, results, witnesses):
    controls = []

    def record(case, mutation, original, observed):
        if original == observed:
            raise AssertionError(f"negative control was not rejected: {mutation}")
        controls.append(dict(case=case, mutation=mutation, outcome="rejected", observed=observed))

    case_id = "sharp-both-agents"
    case = cases[case_id]
    for agent in ("a", "b"):
        changed = dict(case, **{agent: [0, 1]})
        observed, _ = minimal_path(changed)
        record(case_id, f"split source accessibility class for {agent}", results[case_id], observed)

    changed = dict(case, horizon=case["horizon"] - 1)
    observed, _ = minimal_path(changed)
    record(case_id, "evaluate one snapshot earlier", results[case_id], observed)

    colors, labels, root, images = witnesses[case_id]
    mutated_labels = (labels[1],) + labels[1:]
    record(case_id, "use the same agent on two successive edges", True,
           valid_projection(case, colors, mutated_labels, root, images))

    mutated_colors = colors[:-1] + (1 - colors[-1],)
    record(case_id, "change an endpoint color without changing its source image", True,
           valid_projection(case, mutated_colors, labels, root, images))

    shortened = (colors[:-1], labels[:-1], root, images[:-1])
    if not valid_projection(case, *shortened):
        raise AssertionError("the shortened sharp path must still have a valid projection")
    path_neighbors = opposite_neighbors(shortened[0], path_classes(shortened[1]))
    observed = death(evolve(case["mask"], shortened[0], path_neighbors, case["horizon"]), root)
    record(case_id, "cut one endpoint but claim the same horizon history", results[case_id][0], observed)

    case_id = "tied-last-witness-lifetimes"
    case = cases[case_id]
    colors, labels, root, images = witnesses[case_id]
    bad_label = (1 - labels[0],)
    record(case_id, "replace a source-supported edge by the unsupported agent label", True,
           valid_projection(case, colors, bad_label, root, images))

    case_id = "distinct-parallel-same-color"
    case = cases[case_id]
    colors, labels, root, images = witnesses[case_id]
    old_image, new_image = images[root], 1
    if not all(case[field][old_image] == case[field][new_image] for field in ("colors", "a", "b")):
        raise AssertionError("designated-root control requires source twins")
    wrong_root = images[:root] + (new_image,) + images[root + 1:]
    record(case_id, "project the root to its indistinguishable but undesignated source twin", True,
           valid_projection(case, colors, labels, root, wrong_root))

    case_id = "one-color-class"
    case = cases[case_id]
    record(case_id, "admit a same-color a edge whose source class does match", True,
           valid_projection(case, (1, 1), (0,), 0, (1, 0)))

    case_id = "three-step-extinction"
    case = cases[case_id]
    neighbors = opposite_neighbors(case["colors"], (case["a"], case["b"]))
    live = set(range(len(case["colors"])))
    history = [frozenset(live)]
    for _ in range(case["horizon"]):
        for world in reversed(range(len(case["colors"]))):
            if world not in live:
                continue
            sees_a, sees_b = (bool(live.intersection(agent[world])) for agent in neighbors)
            row = 4 * case["colors"][world] + 2 * sees_a + sees_b
            if not case["mask"] & (1 << row):
                live.remove(world)
        history.append(frozenset(live))
    record(case_id, "use reverse-order in-place deletion inside a round", results[case_id][0],
           death(history, case["target"]))

    return controls


def main(packet_path):
    packet = json.loads(packet_path.read_text(encoding="utf-8"))
    project = packet_path.parent.parent
    input_path, = packet["inputs"]
    fixture = json.loads((project / input_path).read_text(encoding="utf-8"))
    cases = {case["id"]: case for case in fixture["cases"]}
    if len(cases) != len(fixture["cases"]) or set(cases) != set(packet["domain"]):
        raise ValueError("fixture IDs differ from the packet domain")
    results, witnesses = {}, {}
    for case_id in packet["domain"]:
        case = cases[case_id]
        results[case_id], witnesses[case_id] = minimal_path(case)
        neighbors = opposite_neighbors(case["colors"], (case["a"], case["b"]))
        verify_construction(case["mask"], case["colors"], neighbors, case["horizon"])

    for horizon in range(10):
        sharp = dict(cases["sharp-both-agents"], horizon=horizon)
        observed, _ = minimal_path(sharp)
        if observed != [None, 2 * horizon + 1]:
            raise AssertionError(f"claimed sharpness failed at horizon {horizon}")
    verify_small_models()
    return dict(results=results, negative_controls=negative_controls(cases, results, witnesses))


if __name__ == "__main__":
    print(json.dumps(main(Path(sys.argv[1])), sort_keys=True, separators=(",", ":")))
