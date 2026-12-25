"""Create offline Pages examples from the real verdict rules and invented evidence."""
from app.verdict import evaluate_verdict
from datetime import date
from pathlib import Path
import json

def examples():
    answer = "Widget demand grew 45% this month."
    for group, value, stamp in [
        ("Exact figure", "45%", "2025-01-03"),
        ("Different figure", "145%", "2025-01-03"),
        ("Old evidence", "45%", "2023-01-01"),
        ("Newer evidence", "45%", "2025-06-01"),
        ("No evidence", "", None),
    ]:
        snippet = f"Widget demand grew {value} this month." if value else ""
        evidence = [dict(snippet=snippet,date=stamp)] if stamp else []
        outcome = evaluate_verdict(answer,date(2025,1,1),evidence)
        yield dict(group=group, title=group, input=answer, sample=snippet or "No documents supplied",
                   context=f"Answer dated 2025-01-01 · Evidence dated {stamp or 'unknown'}",
                   result=outcome["verdict"].replace("_"," "),notes=outcome["reasons"])

if __name__ == "__main__":
    path = Path(__file__).resolve().parents[1]/"docs/examples.json"
    path.write_text(json.dumps(list(examples()), indent=2)+"\n",encoding="utf8")
