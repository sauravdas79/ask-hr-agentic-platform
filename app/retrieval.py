from pathlib import Path

POLICY_DIR = Path(__file__).parent / "data" / "policies"

def retrieve_policy_snippets(question: str, limit: int = 3) -> list[str]:
    # Demonstration-only lexical retrieval. Replace with hybrid retrieval and metadata filters.
    terms = {t.casefold().strip(".,?!") for t in question.split() if len(t) > 2}
    scored = []
    for path in POLICY_DIR.glob("*.md"):
        content = path.read_text(encoding="utf-8")
        score = sum(1 for term in terms if term in content.casefold())
        if score:
            scored.append((score, content[:3000]))
    return [content for _, content in sorted(scored, reverse=True)[:limit]]
