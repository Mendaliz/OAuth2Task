# OAuth 2.0 and OpenID Connect

---

## Slide 1. Title

**OAuth 2.0 and OpenID Connect**

- What they are
- Why they matter

---

## Slide 2. The Problem

Suppose our app wants to:

- read a user's Google Drive metadata
- know who the signed-in user is

The bad approach would be:

- asking the user for their Google password

Why that is bad:

- insecure
- the app gets too much power
- passwords can leak

---

## Slide 3. What OAuth 2.0 Is

**OAuth 2.0** is an authorization protocol.

It allows an app to:

- get limited access to a user's data without receiving the user's password

OAuth answers this question:

**"What is the app allowed to do?"**

---

## Slide 4. What OIDC Is

**OpenID Connect (OIDC)** is an identity layer on top of OAuth 2.0.

It allows the app to know:

- who the user is
- the user's unique ID
- basic profile data such as email and name

OIDC answers this question:

**"Who is the user?"**

---

## Slide 5. OAuth vs OIDC

OAuth 2.0:

- is about access to resources
- example: read Google Drive files

OIDC:

- is about user identity
- example: get the user's email and name



---

## Slide 6. Key Terms

- **Redirect URI**: where Google sends the user back after login
- **Scope**: what access we request
- **Authorization Code**: a short-lived temporary code
- **Access Token**: used to call APIs
- **Refresh Token**: used to get a new access token
- **ID Token**: used to identify the user in OIDC

---

## Slide 7. Flow

1. The user clicks **Login with Google**
2. Our app redirects the user to Google
3. The user signs in and grants consent
4. Google redirects back to our `callback` URL with a `code`
5. Our server exchanges the `code` for tokens
6. Our app uses the `access_token` to call Google APIs

---


## Slide 8. Access Token vs ID Token

**Access Token**

- is used to call APIs
- is sent in `Authorization: Bearer ...`
- is meant for the resource server

**ID Token**

- is used to identify the user
- usually contains claims such as `sub`, `email`, and `name`
- is meant for the client application

---

## Slide 9. Scopes

`scope` defines what our app is asking for.

Examples:

- `openid`
- `email`
- `profile`
- `https://www.googleapis.com/auth/drive.metadata.readonly`


---

## Slide 10. Refresh Token

An `access_token` usually expires quickly.

A `refresh_token` exists so that the app can:

- get a new access token later
- avoid asking the user to sign in again every time

Short version:

- access token = short-lived
- refresh token = long-lived helper token

