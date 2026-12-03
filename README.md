# Wanderly — AICT Lab 08 (Open Ended Lab)

A multi-page travel website built with **Python Flask**, **HTML** and **CSS** for the AICT (SE-112L) open-ended lab.

The site simulates a login and registration system **without a database and without file handling** — accounts live in a plain Python dictionary in `app.py` and reset whenever the server restarts.

---

## Pages

| Route | Template | What it shows |
| --- | --- | --- |
| `/` | `index.html` | Hero banner, stats, featured destinations, features, CTA |
| `/about` | `about.html` | Story, values, stats and the site creator |
| `/services` | `services.html` | Six service cards and a travel-package table |
| `/gallery` | `gallery.html` | Filterable image grid with hover captions |
| `/contact` | `contact.html` | Contact details + validated Name/Email/Message form |
| `/login` | `login.html` | Username/password login with link to register |
| `/register` | `register.html` | Full name, email, username, password + confirmation |

Extra routes: `/logout`.

## Run it

```bash
cd AICT_Lab08_Travel_Project
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open <http://127.0.0.1:5000>.

### Demo account

- **Username:** `demo`
- **Password:** `demo123`

You can also create a new account from `/register`; it is stored in memory for the current server session.

## Project structure

```
travel-website/
├── .gitignore              # Python/venv files kept out of Git
├── README.md               # This file
└── AICT_Lab08_Travel_Project/
    ├── app.py              # Flask routes, page data and simulated auth
    ├── requirements.txt
    ├── static/
    │   ├── css/style.css   # All styling, responsive layout and CSS-only interactions
    │   └── images/         # Local photography used across the site
    └── templates/
        ├── base.html       # Shared layout: navbar, flash messages, footer
        ├── macros.html     # Reusable inline SVG icons
        ├── index.html
        ├── about.html
        ├── services.html
        ├── gallery.html
        ├── contact.html
        ├── login.html
        └── register.html
```

## Lab requirements checklist

- [x] Multi-page website integrating HTML + CSS frontend with Flask backend
- [x] Built with HTML, CSS and Python only — no JavaScript required
- [x] Home page with navigation bar and hero/welcome banner
- [x] About page with styled image + text sections
- [x] Services page using cards and a table
- [x] Gallery page using a CSS grid layout
- [x] Contact page with Name, Email, Message and Submit (plus server-side validation)
- [x] Login page with Username, Password and a link to registration
- [x] Registration page with Full Name, Email, Username, Password and a link to login
- [x] A Flask route for every page using `render_template()`
- [x] Flask folder structure with `templates/` and `static/`
- [x] Login/registration simulated without a database or file handling

## Notes

- The user store is intentionally simple and stores passwords as plain text because this is a classroom simulation, **not** a production authentication system.
- Contact form submissions are validated and acknowledged with a flash message; nothing is persisted.
- The mobile menu and gallery filters are built with pure CSS (checkbox and radio inputs), so the project contains no JavaScript.
- Images are stored locally in `static/images/` so the site works without an internet connection. Google Fonts load from a CDN and gracefully fall back to system fonts when offline.
