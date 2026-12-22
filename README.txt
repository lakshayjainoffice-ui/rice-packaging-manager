RICE PACKAGING MANAGER — CLOUD VERSION

This version stores inventory in the Supabase PostgreSQL database.

Required environment variables:
1. DATABASE_URL = Supabase PostgreSQL connection string (use the Session Pooler URI if deploying on Render; replace [YOUR-PASSWORD] locally in the host's environment settings only).
2. APP_PASSWORD = a strong private password for the single-user app login.

Do not paste database passwords or APP_PASSWORD into chat, source code, or a public repository.

Run locally:
  python3 -m venv .venv
  source .venv/bin/activate
  pip install -r requirements.txt
  export DATABASE_URL='your Supabase connection string'
  export APP_PASSWORD='your private app password'
  streamlit run app.py

The cloud schema must be created in Supabase before first run. The current project has the tables and row-level security enabled. The app connects using the server-side DATABASE_URL; do not expose it to browsers or commit it to GitHub.

Sales import keeps the original behavior: tracked variants deduct stock; ignored and unlisted items are skipped. Exact duplicate file uploads are blocked, but overlapping/revised exports cannot be detected because the sample export lacks invoice/date identifiers.

Keep the original local SQLite database and its backup until cloud migration, login, import, persistence, export and restore tests have all passed. Do not enter live stock until those tests are complete.
