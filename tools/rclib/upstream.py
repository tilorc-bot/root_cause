"""Suggest upstream SymPy labels for an entry and flag disagreements.

Uses schema/upstream-labels.yml. See that file for the matching rules.
"""

from __future__ import annotations


def _component_match(prefix: str, comps) -> bool:
    return any(c == prefix or c.startswith(prefix + ".") for c in comps)


def compare(entry: dict, upstream_labels: list[str], mapping: dict, ep_modules=()) -> dict:
    """Return suggested upstream labels, the upstream labels that disagree, and missing ones.

    suggested:  every mapped label whose facet value the entry has
    disagree:   upstream labels present on the issue whose mapped value the
                entry contradicts (kind/symptom differ, or a component label
                matches neither the entry's components nor its entry points)
    missing:    suggested labels not yet on the issue
    """
    m = mapping.get("map", {})
    ignore = set(mapping.get("ignore", []))
    comps = set(entry.get("component", [])) | set(ep_modules)
    feats = set(entry.get("features", []))
    regression = (entry.get("regression") or {}).get("status") == "regression"

    def matches(v):
        if "kind" in v:
            return entry.get("kind") == v["kind"]
        if "symptom" in v:
            return entry.get("symptom") == v["symptom"]
        if "features" in v:
            return v["features"] in feats
        if "component" in v:
            return _component_match(v["component"], comps)
        if "regression" in v:
            return regression
        return False

    suggested = sorted(label for label, v in m.items() if matches(v))
    disagree = []
    unmapped = []
    for label in upstream_labels:
        if label in ignore:
            continue
        v = m.get(label)
        if v is None:
            unmapped.append(label)
            continue
        if "regression" in v:
            continue  # only a bisect can contradict this; never flagged
        if not matches(v):
            disagree.append(label)
    missing = [l for l in suggested if l not in upstream_labels]
    return {"suggested": suggested, "missing_upstream": missing,
            "disagree": sorted(disagree), "unmapped": sorted(unmapped),
            "flag": bool(disagree)}
