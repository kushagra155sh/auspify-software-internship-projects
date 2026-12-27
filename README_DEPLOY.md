# Auspify Internship Portal — Deployment Package

This package combines the six existing Flask projects into one portal. The landing page is `/`; each project is mounted at `/student`, `/library`, `/inventory`, `/employee`, `/exam`, and `/tasks`.

## Local run (Windows)
1. Install Python 3.10+.
2. Open this folder in a terminal.
3. Run: `py -m venv .venv`
4. Run: `.venv\\Scripts\\activate`
5. Run: `py -m pip install -r requirements.txt`
6. Run: `py portal.py`
7. Open `http://127.0.0.1:5000`.

## Deploy to Render
1. Create a GitHub repository under your own account and upload the contents of this folder (not the parent folder).
2. In Render, choose **New → Blueprint**, connect that repository, and approve the `render.yaml` configuration.
3. Review the service plan and any costs before confirming. The included Blueprint selects the free plan.
4. Wait for the deployment to finish; Render will show the public `onrender.com` address.

Official guide: https://render.com/docs/deploy-flask

## Important data note
The included free Render configuration uses a local SQLite database. Render free services have ephemeral filesystems, so records can be lost when the service restarts, spins down, or redeploys. Use a paid persistent disk or migrate the applications to a managed persistent database before using this for real records. Do not enter real personal/student/employee data in a public demo.

## Security before public sharing
- Set a strong, private `SECRET_KEY` in the hosting dashboard.
- Replace demo/default credentials in the advanced applications before sharing.
- Use sample data only for evaluation demos.
- The portal is a project demonstration package, not a production-hardened system.
