"""Accessibility choices: colour-blind friendly colours, bigger text, less motion and an easy-read font.

Anyone can use them, with or without an account. The choices are kept in the visitor's signed
cookie (session "access"), so the server can write them straight into the page's <html> tag and
the page never flashes from one look to the other. With an account they are also saved in
accounts.access, so they follow you to your other devices.

Only choices that differ from normal are stored, and only values from the list below are ever
accepted, so nothing a visitor types can end up in the page.
"""
import json

from flask import Blueprint, redirect, render_template, request, session

from database import get_db

bp = Blueprint("accessibility", __name__)

# For each setting, the first option is the normal look
OPTIONS = {
    "colours": {"standard": "Standard", "safe": "Colour-blind friendly"},
    "text": {"normal": "Normal", "large": "Large", "larger": "Extra large"},
    "motion": {"device": "Same as my device", "less": "Reduce motion"},
    "font": {"standard": "Standard", "easy": "Easy-read (Lexend)"},
}


def clean(choices):
    """Keep only real choices that aren't the normal look."""
    if not isinstance(choices, dict):
        return {}
    kept = {}
    for name, options in OPTIONS.items():
        value = choices.get(name)
        if isinstance(value, str) and value in options and value != next(iter(options)):
            kept[name] = value
    return kept


def from_text(saved):
    """Read what's saved on an account. None means "never chosen"."""
    if not saved:
        return None
    try:
        return clean(json.loads(saved))
    except ValueError:
        return None


def current():
    return clean(session.get("access"))


def save_to_account(choices):
    db = get_db()
    db.execute("UPDATE accounts SET access = ? WHERE id = ?", (json.dumps(choices), session["account_id"]))
    db.commit()
    db.close()


def on_sign_in(account, guest_choices):
    """The account's choices win. If it has none yet, it takes on what this browser was using."""
    saved = from_text(account["access"])
    if saved is not None:
        session["access"] = saved
    elif clean(guest_choices):
        session["access"] = clean(guest_choices)
        save_to_account(session["access"])


@bp.app_context_processor
def template_values():
    chosen = current()
    return {"access": {name: chosen.get(name, next(iter(options))) for name, options in OPTIONS.items()},
            "access_on": chosen}


@bp.route("/accessibility", methods=["GET", "POST"])
def page():
    if request.method == "POST":
        choices = {} if request.form.get("reset") else clean(request.form.to_dict())
        session.permanent = True
        session["access"] = choices
        if session.get("account_id"):
            save_to_account(choices)
        if request.headers.get("X-Requested-With") == "fetch":
            return "", 204   # saved as you tapped, no page reload needed
        return redirect("/accessibility?done=" + ("reset" if request.form.get("reset") else "saved"))
    return render_template("accessibility.html", options=OPTIONS, done=request.args.get("done"))
