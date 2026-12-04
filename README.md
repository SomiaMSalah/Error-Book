# 🐞 Error Book

A small Django web app where I document the programming errors I run into: what happened, why, and how I fixed it.

## Features
- Browse all errors, each rendered from Markdown
- Search by full name or part of a name
- Add and edit errors from the browser
- Random error button for quick review
- Reading time and "similar errors" suggestions
- Title validation to keep file names safe

## Run it locally
pip install -r requirements.txt
python manage.py runserver
Then open http://127.0.0.1:8000/journal/

## Screenshots
![Home](screenshots/home.png)
![Entry](screenshots/entry.png)

## What I learned
- How Django routes a URL to a view and a template
- GET vs POST, forms and CSRF protection
- Why safe_mode matters when rendering user content
- Debugging by reading error messages carefully

## Notes
Built as my own project while learning web development. Entries are stored as Markdown files in the entries/ folder.