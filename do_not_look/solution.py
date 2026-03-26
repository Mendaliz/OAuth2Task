import base64
import json

import requests
from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = "dev-secret"

with open("client_secret.json", "r", encoding="utf-8") as file:
    google = json.load(file)["web"]

CLIENT_ID = google["client_id"]
CLIENT_SECRET = google["client_secret"]
REDIRECT_URI = google["redirect_uris"][0]
AUTH_URL = "https://accounts.google.com/o/oauth2/v2/auth"
TOKEN_URL = "https://oauth2.googleapis.com/token"
FILES_URL = "https://www.googleapis.com/drive/v3/files"
SCOPES = "openid email profile https://www.googleapis.com/auth/drive.metadata.readonly"



@app.route("/")
def index():
    return render_template(
        "index.html",
        is_logged_in="credentials" in session,
        user=session.get("user"),
    )


@app.route("/login")
def login_page():
    return render_template(
        "login.html",
        is_logged_in="credentials" in session,
        user=session.get("user"),
    )


@app.route("/files")
def files():
    if "credentials" not in session:
        return redirect(url_for("login_page"))

    current_folder_id = request.args.get("folder", "root")
    back_folder_id = request.args.get("back")

    response = requests.get(
        FILES_URL,
        headers={"Authorization": f"Bearer {session['credentials']['access_token']}"},
        params={
            "q": f"'{current_folder_id}' in parents and trashed = false",
            "pageSize": 50,
            "orderBy": "folder,name",
            "fields": "files(id,name,mimeType,size,webViewLink)",
        },
    )

    items = []
    for item in response.json().get("files", []):
        items.append(
            {
                "id": item.get("id"),
                "name": item.get("name"),
                "is_folder": item.get("mimeType") == "application/vnd.google-apps.folder",
                "size": item.get("size"),
                "web_view_link": item.get("webViewLink"),
            }
        )

    return render_template(
        "files.html",
        items=items,
        current_folder_id=current_folder_id,
        current_folder_name="My Drive" if current_folder_id == "root" else "Folder",
        back_folder_id=back_folder_id,
        is_root=current_folder_id == "root",
        user=session.get("user"),
    )


@app.route("/auth/google")
def auth_google():
    auth_url = requests.Request(
        "GET",
        AUTH_URL,
        params={
            "client_id": CLIENT_ID,
            "response_type": "code",
            "scope": SCOPES,
            "redirect_uri": REDIRECT_URI,
            "access_type": "offline",
            "prompt": "consent",
        },
    ).prepare().url

    return redirect(auth_url)


@app.route("/callback")
def callback():
    response = requests.post(
        TOKEN_URL,
        data={
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "code": request.args.get("code"),
            "grant_type": "authorization_code",
            "redirect_uri": REDIRECT_URI,
        },
    )

    session["credentials"] = response.json()
    payload = session["credentials"]["id_token"].split(".")[1]
    payload += "=" * (-len(payload) % 4)
    user = json.loads(base64.urlsafe_b64decode(payload))
    session["user"] = {"name": user.get("name"), "email": user.get("email")}
    return redirect(url_for("files"))


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5000)
