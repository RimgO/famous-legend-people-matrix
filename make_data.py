"""data/*.json を data.js にまとめる。JSON を編集したら `python3 make_data.py` を実行。"""
import json
names = ["genres", "people", "scores", "steps", "roadmap", "era_trends", "era_events"]
data = {n: json.load(open(f"data/{n}.json", encoding="utf-8")) for n in names}
with open("data.js", "w", encoding="utf-8") as f:
    f.write("// data/*.json をまとめたもの。make_data.py で再生成できます。\n")
    f.write("window.KYOYO_DATA = " + json.dumps(data, ensure_ascii=False, indent=1) + ";\n")
