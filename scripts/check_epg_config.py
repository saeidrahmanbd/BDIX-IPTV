#!/usr/bin/env python3
"""Fail early when the canonical EPG source registry or channel aliases drift."""
import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COVERAGE = ROOT / "scripts" / "epg_coverage.py"
GENERATOR = ROOT / "scripts" / "generate_epg.py"
REGISTRY = ROOT / "scripts" / "epg_source_registry.py"


def assignments(path):
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    found = {}
    for node in ast.walk(tree):
        if not isinstance(node, ast.Assign):
            continue
        for target in node.targets:
            if isinstance(target, ast.Name) and target.id in {"SOURCES", "EPG_ALIASES", "EPG_LOCKS"}:
                found[target.id] = node.value
    return found, tree


def literal(node, label):
    try:
        return ast.literal_eval(node)
    except (ValueError, TypeError) as exc:
        raise SystemExit(f"ERROR: {label} must be a literal configuration: {exc}")


def imports_canonical_registry(tree):
    return any(
        isinstance(node, ast.ImportFrom)
        and node.module == "epg_source_registry"
        and any(alias.name == "SOURCES" and alias.asname == "CANONICAL_SOURCES" for alias in node.names)
        for node in ast.walk(tree)
    )


def uses_canonical_sources(node):
    return (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Name)
        and node.func.id == "list"
        and len(node.args) == 1
        and isinstance(node.args[0], ast.Name)
        and node.args[0].id == "CANONICAL_SOURCES"
        and not node.keywords
    )


def duplicate_dict_keys(node, label):
    if not isinstance(node, ast.Dict):
        raise SystemExit(f"ERROR: {label} must be a dictionary literal")
    keys = [literal(k, label) for k in node.keys]
    duplicates = sorted({k for k in keys if keys.count(k) > 1})
    if duplicates:
        raise SystemExit(f"ERROR: duplicate {label} keys: {', '.join(map(str, duplicates))}")


def main():
    coverage, coverage_tree = assignments(COVERAGE)
    generator, generator_tree = assignments(GENERATOR)
    registry, _ = assignments(REGISTRY)
    if "SOURCES" not in registry:
        raise SystemExit("ERROR: canonical SOURCES is missing from epg_source_registry.py")

    canonical_sources = literal(registry["SOURCES"], "canonical SOURCES")
    if not isinstance(canonical_sources, (tuple, list)) or not canonical_sources:
        raise SystemExit("ERROR: canonical SOURCES must be a non-empty tuple/list")
    if not all(isinstance(source, str) and source.strip() for source in canonical_sources):
        raise SystemExit("ERROR: canonical SOURCES must contain non-empty strings")
    if len(canonical_sources) != len(set(canonical_sources)):
        raise SystemExit("ERROR: duplicate URLs in epg_source_registry.py SOURCES")

    for label, values, tree in (
        ("coverage", coverage, coverage_tree),
        ("generator", generator, generator_tree),
    ):
        if "SOURCES" not in values:
            raise SystemExit(f"ERROR: SOURCES is missing from {label} script")
        if not imports_canonical_registry(tree) or not uses_canonical_sources(values["SOURCES"]):
            raise SystemExit(
                f"ERROR: {label} SOURCES must reference list(CANONICAL_SOURCES) "
                "from epg_source_registry"
            )

    for name in ("EPG_ALIASES", "EPG_LOCKS"):
        if name not in coverage:
            raise SystemExit(f"ERROR: {name} is missing from epg_coverage.py")
        duplicate_dict_keys(coverage[name], name)
        mapping = literal(coverage[name], name)
        for key, ids in mapping.items():
            if not isinstance(key, str) or not key.strip():
                raise SystemExit(f"ERROR: {name} contains an empty/non-string playlist ID")
            if not isinstance(ids, list) or not ids or any(not isinstance(x, str) or not x.strip() for x in ids):
                raise SystemExit(f"ERROR: {name}[{key!r}] must contain non-empty string IDs")

    print(
        "EPG configuration check passed: "
        f"{len(canonical_sources)} canonical source feeds, "
        f"{len(literal(coverage['EPG_ALIASES'], 'EPG_ALIASES'))} unique aliases, "
        f"{len(literal(coverage['EPG_LOCKS'], 'EPG_LOCKS'))} unique locks."
    )


if __name__ == "__main__":
    main()
