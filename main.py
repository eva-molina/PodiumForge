# main.py

from resolver import resolve_stage
from exporter import export_materials

result = resolve_stage(5.0, 3.0, 0.40)
export_materials(result, "materials.csv")
print("Materials list exported.")
