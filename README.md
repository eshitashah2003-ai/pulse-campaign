# Pulse | Airtribe Marketing & Growth
Use Python 3.11+ in this directory. No pip dependencies.
Set ADMIN_KEY to a private printable ASCII password in Replit Secrets, then Run.
For local use on Mac or Linux:

    read -s ADMIN_KEY
    export ADMIN_KEY
    python3 server.py

Open http://localhost:3000 and choose Use example, Generate campaign, Admin.
The admin form uses the same key. Without a key, history access is disabled.
Keep the SQLite file on persistent storage. Set DB_PATH to change its location.
Use sample data only. This classroom prototype allows public submissions and
has no rate limiting. Use HTTPS for remote access. Never commit credentials.

## Preserve the commit history
From the extracted ZIP root, run these commands with Git and a signed-in GitHub CLI.
Choose an unused repo name. The command creates a private repository.

    git clone Pulse.bundle pulse-project
    cd pulse-project
    git remote remove origin
    git log --oneline
    gh repo create pulse-campaign --private --source=. --remote=origin --push

Import that GitHub repository into Replit. Check that python3 server.py runs
on port 3000. Give your assessor access to both projects and the Drive recording.
For a live demo, show the sample, change the budget to 4000, then show both saved
plans in Admin. Archive and restore one. Refresh and reopen it to show persistence.

## Checks
Run sh check.sh with Node 20+ and Python. It uses port 3456, a disposable
database and mock DOM elements. It writes example.json with two test outputs.

## Render demo
Deploy render.yaml as a Blueprint with both plans set to free. The service
uses PostgreSQL through DATABASE_URL and generates a private ADMIN_KEY.
Use the service Environment panel to retrieve the key privately for Admin.
Free Render Postgres expires after 30 days. Export any needed data beforehand.
Local development without DATABASE_URL uses SQLite. The test script isolates
its temporary SQLite database from the hosted database.
