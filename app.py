import csv
from datetime import datetime
from pathlib import Path

from flask import Flask, render_template, request


app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
LEADS_FILE = BASE_DIR / "leads.csv"

CSV_FIELDS = [
    "created_at",
    "name",
    "email",
    "company",
    "service_needed",
    "budget",
    "message",
    "summary",
    "priority",
    "follow_up_draft",
]


def parse_budget(value):
    """Convert form budget text into a number for priority scoring."""
    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def generate_summary(name, company, service_needed, message):
    clean_message = " ".join(message.split())
    short_message = clean_message[:140]

    if len(clean_message) > 140:
        short_message += "..."

    return (
        f"{name} from {company} is interested in {service_needed}. "
        f"Message: {short_message}"
    )


def assign_priority(budget, message):
    message_lower = message.lower()

    if budget > 1000 or "urgent" in message_lower:
        return "high"

    if budget > 300:
        return "medium"

    return "low"


def generate_follow_up(name, service_needed, priority):
    if priority == "high":
        timing = "today"
    elif priority == "medium":
        timing = "within the next 2 business days"
    else:
        timing = "later this week"

    return (
        f"Hi {name},\n\n"
        f"Thanks for reaching out about {service_needed}. "
        f"I reviewed your request and would be happy to discuss next steps. "
        f"Could we schedule a short call {timing}?\n\n"
        f"Best,\n"
        f"Your Name"
    )


def save_lead(lead):
    file_exists = LEADS_FILE.exists()

    with LEADS_FILE.open("a", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=CSV_FIELDS)

        if not file_exists:
            writer.writeheader()

        writer.writerow(lead)


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    company = request.form.get("company", "").strip()
    service_needed = request.form.get("service_needed", "").strip()
    budget_text = request.form.get("budget", "").strip()
    message = request.form.get("message", "").strip()

    budget = parse_budget(budget_text)
    summary = generate_summary(name, company, service_needed, message)
    priority = assign_priority(budget, message)
    follow_up_draft = generate_follow_up(name, service_needed, priority)

    lead = {
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "name": name,
        "email": email,
        "company": company,
        "service_needed": service_needed,
        "budget": budget_text,
        "message": message,
        "summary": summary,
        "priority": priority,
        "follow_up_draft": follow_up_draft,
    }

    save_lead(lead)

    return render_template(
        "success.html",
        name=name,
        email=email,
        summary=summary,
        priority=priority,
        follow_up_draft=follow_up_draft,
    )


if __name__ == "__main__":
    app.run(debug=True)
