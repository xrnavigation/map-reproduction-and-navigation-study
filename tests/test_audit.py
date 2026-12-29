import json

from map_similarity.audit import audit, fingerprint
from map_similarity.pipeline import load_geojson_features


def write_map(path, names):
    features = [
        {"type": "Feature", "properties": {"name": name},
         "geometry": {"type": "Point", "coordinates": [i, 1]}}
        for i, name in enumerate(names)
    ]
    path.write_text(json.dumps({"type": "FeatureCollection", "features": features}))
    return load_geojson_features(path)


def test_fingerprint_ignores_grid_and_order_but_preserves_multiplicity(tmp_path):
    frame = write_map(tmp_path / "map.geojson", ["Room", "Door", "Grid Point 1"])
    assert fingerprint(frame) == fingerprint(frame.iloc[[1, 0]])
    assert fingerprint(frame) != fingerprint(frame.iloc[[1, 0, 0]])


def test_audit_reports_missing_mislabeled_and_duplicate_maps_without_writing(tmp_path):
    base = {n: write_map(tmp_path / str(n), [name]) for n, name in [(2, "Ice"), (3, "Desk")]}
    for pid in ("p1", "p2"):
        folder = tmp_path / pid
        folder.mkdir()
        write_map(folder / "Blind_p1_Spatial_Knowledge_map_2.geojson", ["Desk"])
    write_map(folder / "Blind_p2_Spatial_Knowledge_map_3.geojson", ["Desk", ""])
    before = {p: p.read_bytes() for p in tmp_path.rglob("*.geojson")}
    issues = audit({"blind": {"p1": {2, 3}}}, {"blind": tmp_path}, base)
    for prefix in ("Identical maps", "Matches baseline 3", "Missing file: blind/p1/Map 3",
                   "Content suggests 3", "Outside workbook", "Expected Blind_p2", "Unnamed"):
        assert any(item.startswith(prefix) for item in issues)
    assert before == {p: p.read_bytes() for p in tmp_path.rglob("*.geojson")}
