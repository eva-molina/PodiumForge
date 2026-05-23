# exporter.py

import csv

def export_materials(result, filepath):
    """
    Exports the stage materials list to a CSV file.
    Combines rotated and non-rotated modules of the same size.
    """
    modules = result["modules"]
    legs = result["legs"]

    # Consolidate modules by physical size
    consolidated = {}
    for module_type, count in modules.items():
        # Strip orientation suffix to get physical size
        size = module_type.replace("_rotated", "")
        consolidated[size] = consolidated.get(size, 0) + count

    rows = []
    for size, count in consolidated.items():
        rows.append({"item": "deck plate", "size": size, "quantity": count})

    rows.append({
        "item": "leg SLE",
        "size": f"{legs['height_m']}m",
        "quantity": legs["count"]
    })

    with open(filepath, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["item", "size", "quantity"])
        writer.writeheader()
        writer.writerows(rows)
