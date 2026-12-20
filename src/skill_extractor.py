"""Alias-aware skill extraction with project-root-independent data loading."""
import json
import re
from functools import lru_cache
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SKILLS_FILE = PROJECT_ROOT / "data" / "skills.json"

@lru_cache(maxsize=1)
def load_skills():
    with SKILLS_FILE.open(encoding="utf-8") as file:
        return json.load(file)

def extract_skills(text):
    """Return each canonical skill once; match aliases on word boundaries."""
    text = str(text or "").lower()
    found = []
    for category, skills in load_skills().items():
        for canonical, aliases in skills.items():
            for alias in sorted(set(aliases + [canonical]), key=len, reverse=True):
                alias = alias.lower().strip()
                if not alias:
                    continue
                # Avoid tiny/common aliases (e.g. 'r', 'js', 'tf') matching noise.
                if len(alias) <= 2 and alias not in {"c++"}:
                    continue
                pattern = r"(?<![\w])" + re.escape(alias) + r"(?![\w])"
                if re.search(pattern, text):
                    found.append({"skill": canonical, "category": category, "matched_as": alias})
                    break
    return found

if __name__ == "__main__":
    print(extract_skills("Python, sklearn, pandas, SQL, MongoDB and AWS"))
