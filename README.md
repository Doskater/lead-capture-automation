# Lead Capture Automation

## Project Overview

Lead Capture Automation is a small freelance portfolio project that shows how a simple AI-assisted workflow can help small businesses respond to new sales inquiries faster.

The app gives a business owner a lead form, saves each submission to a CSV file, generates a short summary, assigns a priority, and drafts a follow-up email. The AI behavior is mocked locally, so the project is easy to run without API keys, billing setup, or external services.

## Business Problem

Small businesses often receive inquiries through website forms, email, referrals, and social messages. Those leads can sit unanswered while the owner manually reads each request, estimates urgency, and writes a reply.

Slow follow-up creates two problems:

- High-value leads are not always handled first.
- Repetitive admin work takes time away from sales and delivery.

## Solution

This project demonstrates a lightweight automation workflow for lead intake:

1. Capture lead details through a web form.
2. Store the lead in a structured CSV file.
3. Summarize the customer request.
4. Score the lead as low, medium, or high priority.
5. Generate a ready-to-edit follow-up email draft.

For a real client, this same workflow could be connected to an inbox, CRM, spreadsheet, or OpenAI API. This version stays intentionally simple to make the core business value clear.

## Features

- Lead capture form for name, email, company, service needed, budget, and message
- CSV-based storage with no database required
- Local mock AI summary generation
- Priority assignment based on budget and urgency keywords
- Follow-up email draft generation
- Success page showing the summary, priority, and draft response
- Example CSV output for portfolio review

## Tech Stack

- Python
- Flask
- HTML templates with Jinja
- CSV file storage
- Local mock AI functions

## Screenshots

Add screenshots with these filenames:

- `screenshots/form.png`
- `screenshots/success.png`
- `screenshots/csv-output.png`

## How to Run

From the project folder, create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the Flask development server:

```bash
python app.py
```

Open the app in your browser:

```text
http://127.0.0.1:5000
```

## Example Output

Example demo leads are available in:

```text
sample_output/leads_example.csv
```

The sample file includes:

- A low-priority lead with a small budget
- A medium-priority lead with a mid-range budget
- A high-priority lead with an urgent request

Example high-priority output:

```text
Summary: Nina Patel from BrightPath Dental is interested in Emergency landing page. Message: We need an urgent landing page for a weekend promotion and want it live quickly.
Priority: high
Follow-up: Thanks for reaching out about Emergency landing page. Could we schedule a short call today?
```

## Possible Real-World Extensions

- Replace the mock AI functions with the OpenAI API
- Send follow-up drafts through Gmail or another email provider
- Push leads into a CRM such as HubSpot, Pipedrive, or Airtable
- Add authentication for internal business users
- Add lead status tracking and notes
- Create a dashboard for priority queues and response times
- Add validation, spam protection, and duplicate lead detection
- Export weekly lead summaries for business reporting
