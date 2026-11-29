import functools
from functools import wraps
import sqlalchemy as db
from flask import Flask, render_template, request, redirect, url_for, session
from sqlalchemy import func

app = Flask(__name__)

# session config
app.secret_key = "secret_key"


# 自訂裝飾器
def login_required(role=None):
    def decorator(f):
        @wraps(f)
        def wrapper(*args, **kwargs):
            if "username" not in session:
                # ========== practice start ==============
                # ========== practice end ==============
            if role and session.get("role") != role:
                print(f"session.get('role')={session.get('role')}, role={role}")
                return render_template(
                    "login.html",
                    status="Fail: Role verification failed",
                    page_header="login",
                )
            return f(*args, **kwargs)

        return wrapper

    return decorator
