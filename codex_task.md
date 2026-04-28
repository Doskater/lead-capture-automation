# Project: Lead Capture Automation

Build a small portfolio project that demonstrates an AI workflow and web automation for small businesses.

Goal:
Create a simple web app where a user can submit a lead form. The app saves the lead, generates a simple summary, assigns a priority, creates a follow-up message, and stores everything in a CSV file.

Tech requirements:
- Use Python.
- Use Flask for the web app.
- Use CSV storage for the first version.
- No database needed.
- No real OpenAI API needed yet. Use a local mock AI function.
- Keep the project simple and easy to run.

Form fields:
- name
- email
- company
- service_needed
- budget
- message

After form submission:
- Save lead data to leads.csv
- Generate a summary from the message
- Assign priority:
  - high if budget is above 1000 or message contains urgent
  - medium if budget is above 300
  - low otherwise
- Generate a simple follow-up email draft
- Save summary, priority and follow-up draft to leads.csv
- Show a success page with the summary and priority

Project files:
- app.py
- requirements.txt
- README.md
- templates/index.html
- templates/success.html
- sample_output/leads_example.csv

README should include:
- what the project does
- business problem it solves
- how to install dependencies
- how to run the app
- example use case

Make the code clean, simple and beginner-friendly.
