# Task: Flask Application with Google OAuth, OIDC, and Google Drive

## Goal

You need to complete a simple Flask application that:

- authorizes a user with Google
- gets tokens through OAuth 2.0
- gets the user's name and email through OIDC
- shows a list of files and folders from Google Drive

---

## What Is Already Provided

The project already contains:

- page templates
- route structure in `app.py`
- constants for Google OAuth and Google Drive API
- `TODO` placeholders that must be completed

The main work should be done in [app.py](/home/iliamikado/prog/OAuthTask/app.py).

---

## What Needs to Be Implemented

You need to complete three parts:

1. `auth_google()`
2. `callback()`
3. `files()`


---

## What Needs to Be Done in Google Cloud Console

Before running the application, you need to create an OAuth application in Google Cloud Console.

Steps:

1. Open Google Cloud Console https://console.cloud.google.com
2. Create a new project
3. Enable the Google Drive API:
    1. Open **APIs & Services → Library**
    2. Find **Google drive api** and enable it
4. Create OAuth Consent Screen:
    1. **APIs & Services → OAuth consent screen**
    2. Choose type **External**
    3. Fill form, add scopes `.../auth/drive.readonly`
    4. Add yourself to Test users
5. Create OAuth 2.0 Client
    1. **APIs & Services → Credentials**
    2. **Create Credentials → OAuth Client ID**
    3. Choose type **Web application**
    4. redirect url: `http://localhost:5000/callback`
    5. Download the JSON credentials file

---

## What to Do with `client_secret.json`

After creating the OAuth client, Google provides a JSON file with the client settings.

It contains fields such as:

- `client_id`
- `client_secret`
- `redirect_uris`

This file must be:

- placed in the project root
- named `client_secret.json`

The application reads these values from this file:

- `CLIENT_ID`
- `CLIENT_SECRET`
- `REDIRECT_URI`

---

## How to Run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 app.py
```

Then open:

`http://localhost:5000`

