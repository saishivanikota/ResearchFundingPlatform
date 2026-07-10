# Running the Platform on Windows

A step-by-step guide for setting up this project on Windows, even if you've never
done this before.

## 1. Install these programs

Download and install each one (defaults are fine during install):

1. [Git for Windows](https://git-scm.com/download/win)
2. [Python 3.12+](https://www.python.org/downloads/windows/) — on the first
   install screen, check **"Add python.exe to PATH"**.
3. [Node.js LTS](https://nodejs.org/)
4. [Docker Desktop](https://www.docker.com/products/docker-desktop/) — this runs
   the database. If it asks to enable WSL2, follow the prompt and restart your
   computer once.

After installing, open **PowerShell** (search for it in the Start menu) and
open Docker Desktop once so it's running in the background.

## 2. Download the project

In PowerShell:

```powershell
git clone https://github.com/saishivanikota/ResearchFundingPlatform.git ResearchFundingPlatform
cd ResearchFundingPlatform
```

## 3. One-time setup

Run these commands one block at a time, in order, from the `ResearchFundingPlatform` folder.

**Backend:**

```powershell
cd backend
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

If PowerShell refuses to run `Activate.ps1`, run this once and try again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

**Frontend:**

```powershell
cd ..\frontend
Copy-Item .env.example .env
npm install
```

Setup is now done — go back to the `ResearchFundingPlatform` folder:

```powershell
cd ..
```

## 4. Run the project

From the `ResearchFundingPlatform` folder, one command starts the database, sets
up the database tables, and starts the backend and frontend together:

```powershell
npm run dev
```

Leave that window open while you work. The first time you run it, it also creates
a set of ready-made login accounts, one for each role:

| Role | Email | Password |
|---|---|---|
| Researcher | researcher@example.com | Researcher123! |
| Startup Founder | founder@example.com | Founder123! |
| Innovation Manager | manager@example.com | Manager123! |
| Administrator | admin@example.com | Admin123! |

The Researcher and Startup Founder accounts already have a sample research profile
filled in, so logging in shows a populated Dashboard, Profile, and Publications
page instead of an empty one.

Now open your browser to:

- **App:** http://localhost:5173
- **API docs:** http://localhost:8000/docs

To stop everything, click into that window and press `Ctrl+C`.

Every time after today, running the project is just step 4 — `npm run dev`.

## 5. Optional: patent search

Publication search works right away. To also search patents, get a free key at
https://patentsview.org/apis/keyrequest, then open `backend\.env` and set:

```
PATENTSVIEW_API_KEY=your-key-here
```
