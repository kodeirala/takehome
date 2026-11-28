import json
import re
from collections import Counter
from pathlib import Path

DATA_DIR = Path(__file__).parent / "data"

STOP_WORDS = {
    "the", "is", "on", "and", "do", "i", "my", "to",
    "from", "or", "can", "how", "what", "after",
}


def load_tickets(path=None):
    path = path or DATA_DIR / "support_tickets.json"
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def clean_tickets(tickets):
    cleaned = []
    seen_ids = set()

    for ticket in tickets:
        ticket_id = ticket["ticket_id"]
        if ticket_id in seen_ids:
            continue
        seen_ids.add(ticket_id)

        query = ticket.get("query")
        if not query or not query.strip():
            continue

        # Remove HTML tags like <br>, then collapse extra spaces.
        query = re.sub(r"<[^>]+>", " ", query)
        query = " ".join(query.split())

        cleaned.append({
            "ticket_id": ticket_id,
            "category": ticket["category"],
            "query": query,
            "status": ticket["status"],
        })

    return cleaned


def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    words = text.split()
    return [w for w in words if w not in STOP_WORDS]


def analyze_tickets(cleaned_tickets):
    category_counts = {}
    all_keywords = []
    records = []

    for ticket in cleaned_tickets:
        category = ticket["category"]
        category_counts[category] = category_counts.get(category, 0) + 1

        tokens = preprocess_text(ticket["query"])
        all_keywords.extend(tokens)
        records.append({**ticket, "tokens": tokens})

    print("Valid tickets per category:")
    print(category_counts)

    print("\nTop 5 keywords:")
    for word, count in Counter(all_keywords).most_common(5):
        print(f"  {word}: {count}")

    return records


def main():
    tickets = load_tickets()
    cleaned = clean_tickets(tickets)
    records = analyze_tickets(cleaned)

    output_path = DATA_DIR / "cleaned_tickets.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)
    print(f"\nSaved cleaned tickets to {output_path}")


if __name__ == "__main__":
    main()
