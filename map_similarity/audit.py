"""Read-only inventory of Map 2 and 3 inputs. Run with python -m map_similarity.audit."""

from collections import defaultdict

from .constants import BASELINE_DIR, BLIND_DIR, SIGHTED_DIR
from .pipeline import (
    infer_content_map_number, infer_map_number,
    load_expected_map_assignments, load_geojson_features, non_grid_feature_names,
)


def fingerprint(frame):
    """Compare exact geometry and labels independent of ordering and editor metadata."""
    return tuple(sorted(
        (row.name_norm, row.geometry.normalize().wkb)
        for row in frame.itertuples() if not row.name_norm.startswith("gridpoint")
    ))


def audit(assignments, folders, baselines):
    signatures = {n: non_grid_feature_names(frame) for n, frame in baselines.items()}
    references = {fingerprint(frame): n for n, frame in baselines.items()}
    copies = defaultdict(list)
    issues = []
    for group, folder in folders.items():
        expected = {(pid, n) for pid, maps in assignments[group].items() for n in maps}
        seen = set()
        for path in sorted(folder.glob("p*/*.geojson")):
            n = infer_map_number(path)
            if n == 1:
                continue
            label = f"{group}/{path.parent.name}/{path.name}"
            if n not in baselines:
                issues.append(f"Unexpected filename: {label}")
                continue
            canonical = f"{group.title()}_{path.parent.name}_Spatial_Knowledge_map_{n}.geojson"
            if path.name != canonical:
                issues.append(f"Expected {canonical}: {label}")
            key = path.parent.name, n
            if key in seen:
                issues.append(f"Multiple files for one assignment: {label}")
            seen.add(key)
            if key not in expected:
                issues.append(f"Outside workbook: {label}")
            try:
                frame = load_geojson_features(path)
                if frame.empty or frame.geometry.isna().any() or frame.geometry.is_empty.any():
                    issues.append(f"Empty map or geometry: {label}")
                    continue
                if not frame.geometry.is_valid.all():
                    issues.append(f"Invalid geometry: {label}")
                unnamed = frame.index[frame.name_norm == ""]
                if len(unnamed):
                    issues.append(f"Unnamed features (1-based) {(unnamed + 1).tolist()}: {label}")
                guess = infer_content_map_number(non_grid_feature_names(frame), signatures)
                if guess != n:
                    issues.append(f"Content suggests {guess or 'unknown'}: {label}")
                signature = fingerprint(frame)
                if signature:
                    copies[signature].append(label)
                    if signature in references:
                        issues.append(f"Matches baseline {references[signature]}: {label}")
            except (ValueError, KeyError, TypeError, AttributeError, OSError) as exc:
                issues.append(f"Unreadable: {label} ({exc})")
        for pid, n in sorted(expected - seen):
            issues.append(f"Missing file: {group}/{pid}/Map {n}")
    for labels in copies.values():
        if len(labels) > 1:
            issues.append("Identical maps: " + ", ".join(labels))
    return issues


if __name__ == "__main__":
    maps = {n: load_geojson_features(BASELINE_DIR / f"baseline_map_{n}.geojson") for n in (2, 3)}
    findings = audit(load_expected_map_assignments(), {"blind": BLIND_DIR, "sighted": SIGHTED_DIR}, maps)
    for finding in findings:
        print(finding)
    print(f"{len(findings)} findings for manual review")
