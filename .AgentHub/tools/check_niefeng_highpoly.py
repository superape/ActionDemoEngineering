"""Check Nie Feng R02 to R04 exports from the repository root with Python, or inspect
the open model in Blender using --python-exit-code 1 -P <this file>.
"""
from pathlib import Path
import sys
import hashlib
import json
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
ART = ROOT / "Art/Characters/NieFeng"
VERSION = next((v for v in ("R02", "R04") if v in sys.argv), "R03")
D = ART / f"Highpoly_{VERSION}"
OLD = ART / f"Highpoly_R{int(VERSION[1:]) - 1:02d}"


def verify_scene(bpy):
    if Path(bpy.data.filepath).resolve() != (D / f"NF_{VERSION}.blend").resolve():
        raise ValueError(f"Open NF_{VERSION}.blend in this working tree first")
    bpy.context.view_layer.update()
    graph = bpy.context.evaluated_depsgraph_get()
    collections = bpy.context.scene.collection.children
    groups = [next(c for c in collections if c.name.startswith(f"{i:02d} ")) for i in range(1, 9)]
    meshes = [o for c in groups for o in c.objects if o.type == "MESH"]
    hair = groups[2].objects
    images = [im for im in bpy.data.images if im.source == "FILE"]
    assert all(im.packed_file and min(im.size) > 1000 for im in images)
    stats = json.loads((D / "model.json").read_text(encoding="utf8"))
    assert sorted(im.name for im in images) == sorted(stats["images"])
    assert len(images) == 3 and not bpy.data.actions and not bpy.data.armatures
    assert len(meshes) == stats["meshes"]
    assert sum(len(o.evaluated_get(graph).data.loop_triangles) for o in meshes) == stats["evaluated_mesh_triangles"]
    assert sum(len(o.data.curves) for o in hair) == stats["hair"]
    assert sum(len(o.data.points) for o in hair) == stats["groom_points"]
    for obj in hair:
        values = np.empty(len(obj.data.points) * 3, dtype="f")
        obj.data.attributes["position"].data.foreach_get("vector", values)
        assert np.isfinite(values).all(), obj.name
    if VERSION == "R04":
        nails = [o for o in meshes if o.name.startswith("Nail | ")]
        assert len(nails) == 10 and all(o.data.attributes.get("Keratin") for o in nails)
    hands = heads = 0
    for obj in meshes:
        me = obj.data
        xyz = np.empty(len(me.vertices) * 3, dtype="f")
        me.vertices.foreach_get("co", xyz)
        assert np.isfinite(xyz).all(), obj.name
        edges = np.empty(2 * len(me.edges), dtype="i")
        me.edges.foreach_get("vertices", edges)
        assert np.all(np.bincount(edges, minlength=len(me.vertices)) > 0), obj.name
        if obj.name.startswith("Forearm"):
            hands += 1
            if VERSION == "R04":
                assert me.attributes.get("Perfusion")
                loops = np.empty(len(me.loops), dtype="i")
                me.loops.foreach_get("edge_index", loops)
                use = np.bincount(loops, minlength=len(me.edges))
                assert np.all(use == 2), f"Open or non-manifold hand in {obj.name}"
        elif VERSION != "R02" and "Head and neck" in obj.name:
            heads += 1
            loops = np.empty(len(me.loops), dtype="i")
            me.loops.foreach_get("edge_index", loops)
            use = np.bincount(loops, minlength=len(me.edges))
            assert np.all((use == 2) | (use == 1)), "Unexpected wire or shared edge"
            perimeter = edges.reshape(-1, 2)[use == 1].ravel()
            z = xyz.reshape(-1, 3)[perimeter, 2] + obj.location.z
            # Neck terminates 328 plate units below the reference origin (1182 - 328).
            lower = np.isclose(z, (1182 - 328) / 600, atol=0.0001)
            if VERSION == "R04":
                # R04's anterior neck opening follows the lower-face displacement.
                depth = -xyz.reshape(-1, 3)[perimeter, 1] / 0.000326
                t = np.clip((depth - 25) / (154 - 25), 0, 1)
                expected = (1182 - 328) / 600 - 10.2 * 0.000326 * t**2 * (3 - 2*t)
                lower = np.isclose(z, expected, atol=0.0001, rtol=0)
            eyes = (z > 1.67) & (z < 1.70)
            print("Open rim heights, metres", float(z.min()), float(z.max()))
            assert np.all(lower | eyes), "Unexpected opening outside the eyes and neck"
            assert lower.sum() == 2 * 576 and eyes.sum() == 4 * 158
            assert np.all(np.unique(perimeter, return_counts=True)[1] == 2)
            adjacency = {}
            for x, y in perimeter.reshape(-1, 2):
                adjacency.setdefault(x, []).append(y)
                adjacency.setdefault(y, []).append(x)
            sizes = []
            while adjacency:
                component = set()
                queue = [next(iter(adjacency))]
                while queue:
                    x = queue.pop()
                    if x not in component:
                        component.add(x)
                        queue.extend(adjacency.pop(x))
                sizes.append(len(component))
            print("Open loops", sorted(sizes))
            assert sorted(sizes) == [158, 158, 576]
            print("Head and neck boundary edges", len(perimeter) // 2)
        else:
            continue
        # Join each pair of component roots, then shorten all paths.
        a, b = edges.reshape(-1, 2).T
        idx = np.arange(len(me.vertices), dtype="i")
        while True:
            high, low = np.maximum(idx[a], idx[b]), np.minimum(idx[a], idx[b])
            if np.array_equal(high, low):
                break
            np.minimum.at(idx, high, low)
            idx = idx[idx]
        assert len(np.unique(idx)) == 1, obj.name
    assert hands == 2 and heads == int(VERSION != 'R02')
    print("Verified packed images, counts, coordinates, loose vertices and connectivity", VERSION)


def silhouette(path, height, zero, rows):
    from PIL import Image
    with Image.open(path) as im:
        luminance = np.asarray(im.convert("RGB")).mean(axis=2)
    spans = []
    for y in rows:
        q = round((y - zero) * height / 1092)
        samples = []
        for line in luminance[q - 2:q + 3]:
            mask = np.flatnonzero(line < min(168, line[0] - 26))
            runs = np.split(mask, np.where(np.diff(mask) > 3)[0] + 1)
            v = np.concatenate([run for run in runs if len(run) >= 5])
            samples.append((v[-1] - v[0]) * 1092 / height)
        spans.append(round(float(np.median(samples)), 1))
    return spans


def verify_exports():
    from PIL import Image
    reference = ROOT / "Initialization/ConceptArt/NieFeng/Approved/APose_01"
    for directory in (OLD, D):
        for line in (directory / "SHA256SUMS.txt").read_text(encoding="utf-8-sig").splitlines():
            digest, name = line.split("  ", 1)
            assert hashlib.sha256((directory / name).read_bytes()).hexdigest() == digest, name
    if VERSION == "R04":
        for view in ("Hand", "Wrist"):
            with Image.open(D / "Comparison" / f"R03_{view}.png") as old_hand, Image.open(D / "Review" / f"NF_{view}.png") as new_hand:
                assert old_hand.size == new_hand.size
                assert not np.array_equal(np.asarray(old_hand), np.asarray(new_hand))
    files = list((D / "Review").glob("*.png"))
    if VERSION != "R02":
        for name in ("Front", "Back", "Side", "Turn", "Rear", "Head", "Portrait", "Clay", "HeadClay", "Relight"):
            assert D / "Review" / f"NF_{name}.png" in files
        with Image.open(D / "Review/NF_Portrait.png") as primary, Image.open(D / "Review/NF_Relight.png") as alternate:
            assert primary.size == alternate.size
            assert not np.array_equal(np.asarray(primary), np.asarray(alternate))
    if VERSION == "R04":
        for name in ("Wrist", "Hand", "Palm", "HandClay"):
            assert D / "Review" / f"NF_{name}.png" in files
    assert len(files) == {"R02": 9, "R03": 10, "R04": 14}[VERSION]
    for path in files:
        with Image.open(path) as im:
            im.load()
    print("Verified checksums and", len(files), "PNG files")
    for src, view, rows in [
        ("Front", "Front", [165, 291, 335, 370, 400, 477, 530, 570, 616, 700, 815, 980]),
        ("Left", "Side", [165, 234, 276, 304, 335, 370, 400, 440, 490, 530, 616, 700, 815]),
    ]:
        ref = silhouette(reference / f"NieFeng_APose_{src}.png", 1841, 0, rows)
        old, new = [silhouette(d / "Review" / f"NF_{view}.png", 1927.06, 20.4, rows)
                    for d in (OLD, D)]
        print(view, "row / ref /", OLD.name, "/", VERSION)
        for row in zip(rows, ref, old, new):
            print(*row)


if __name__ == "__main__":
    try:
        import bpy
    except ModuleNotFoundError:
        verify_exports()
    else:
        verify_scene(bpy)
