from pathlib import Path

current_file = Path(__file__).name
for path in sorted(Path(".").iterdir()):
    if path.is_file() and path.name != current_file:
        print(f"--- {path.name} ---")
        print(path.read_text())
