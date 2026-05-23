# PodiumForge

A Python tool for the semi-automatic resolution of scenic construction (Bühnenbau) documentation.

Given a stage design — dimensions, height, and finish — PodiumForge resolves the structural substructure (Unterkonstruktion), calculates the required materials, and generates the technical documentation needed for workshop and assembly.

---

## The problem

Scenic construction documentation is currently done manually in AutoCAD. It is a slow, repetitive process prone to errors. For every new stage, a technician must manually calculate which structural modules fit the floor plan, how many legs are needed, and produce a materials list for the workshop.

PodiumForge automates this process.

---

## How it works

```
Input: stage parameters (width, length, height)
        ↓
Resolver: calculates module layout + leg selection
        ↓
Output A: materials list (CSV)
Output B: 3D visualization (Blender) ← in progress
```

### Example

```python
from resolver import resolve_stage
from exporter import export_materials

result = resolve_stage(5.0, 3.0, 0.40)
export_materials(result, "materials.csv")
```

**Input:** a 5×3m stage at 40cm height

**Output:**

| Item | Size | Quantity |
|------|------|----------|
| Deck plate | 2×1m | 7 |
| Deck plate | 1×1m | 1 |
| Leg SLE | 0.40m | 32 |

---

## Stack

- **Python** — resolution logic and materials calculation
- **Blender + bpy** — 3D visualization *(in progress)*
- **ezdxf** — DXF plan generation *(planned)*

---

## Catalog

Structural elements are based on the **Alustage system by Rugiatech** (public catalog: rugiatech.de):

- **Deck plates:** 0.5×0.5 / 1×0.5 / 1×1 / 1×1.5 / 2×0.5 / 2×1m
- **Fixed legs SLE** 60×60mm: 20 to 160cm
- **Telescopic legs TLE** 60×60mm: *(out of scope for current version)*

---

## Project structure

```
podiumforge/
├── catalog.py      # Alustage product data
├── resolver.py     # Unterkonstruktion resolution logic
├── exporter.py     # CSV materials list export
└── main.py         # Entry point
```

---

## Status

This is an early-stage MVP. Current version handles rectangular stages with a single level and fixed-height legs.

**Roadmap:**
- [ ] Module orientation optimization
- [ ] 3D visualization via Blender/bpy
- [ ] DXF plan generation via ezdxf
- [ ] Irregular floor plans (Kekse)
- [ ] Multi-level stages

---

## Background

PodiumForge is developed by [Eva Rodríguez Molina](https://github.com/eva-molina), architect and scenic construction technician based in Munich. It is a practical tool built to automate real daily workflows, and a learning project in Python and Blender.

Previous project: [WallForge](https://github.com/eva-molina/WallForge)
