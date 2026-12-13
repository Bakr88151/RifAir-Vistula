import re
import string
import secrets
from functools import wraps
import os
import db
import random
from flask import session, redirect, url_for
import sqlparse
from werkzeug.security import check_password_hash
import json


# ============================================================
# INPUT VALIDATION
# ============================================================

def is_valid_passport_file(file):
    # checks if a passport file is of a valid format
    allowed_signatures = {
        ".pdf": lambda data: data.startswith(b"%PDF-"),
        ".jpg": lambda data: data.startswith(b"\xff\xd8\xff"),
        ".jpeg": lambda data: data.startswith(b"\xff\xd8\xff"),
        ".png": lambda data: data.startswith(b"\x89PNG\r\n\x1a\n"),
        ".gif": lambda data: data.startswith((b"GIF87a", b"GIF89a")),
        ".webp": lambda data: (
            len(data) >= 12
            and data[:4] == b"RIFF"
            and data[8:12] == b"WEBP"
        ),
        ".bmp": lambda data: data.startswith(b"BM"),
        ".tif": lambda data: data.startswith((b"II*\x00", b"MM\x00*")),
        ".tiff": lambda data: data.startswith((b"II*\x00", b"MM\x00*")),
    }

    if not file or not file.filename:
        return False

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in allowed_signatures:
        return False

    file.seek(0)
    header = file.read(12)
    file.seek(0)

    return allowed_signatures[extension](header)

def validate_email(email):
    """
    Validate an email address before processing it.

    Checks:
        - Email must not be empty.
        - Email must not exceed 254 characters.
        - Email must follow a basic email address format.
        - Whitespace and multiple @ symbols are rejected.

    Args:
        email (str): Email address submitted by the user.

    Returns:
        bool: True if the email passes validation,
              otherwise False.

    Note:
        This is basic format validation, not proof that
        an email address exists or belongs to the user.
    """

    if not isinstance(email, str):
        return False

    if not email or len(email) > 254:
        return False

    return bool(
        re.fullmatch(
            r"[^@\s]+@[^@\s]+\.[^@\s]+",
            email
        )
    )


def validate_password(password):
    """
    Validate the strength of a newly created password.

    Requirements:
    - Must be a string.
    - Must contain at least 8 characters.
    - Must not exceed 128 characters.
    - Must contain at least one lowercase letter.
    - Must contain at least one uppercase letter.
    - Must contain at least one digit.
    - Must contain at least one special character.

    Returns:
        bool: True if the password meets all requirements,
              otherwise False.
    """

    if not isinstance(password, str):
        return False

    if len(password) < 8 or len(password) > 128:
        return False

    if not re.search(r"[a-z]", password):
        return False

    if not re.search(r"[A-Z]", password):
        return False

    if not re.search(r"[0-9]", password):
        return False

    if not re.search(r"[^a-zA-Z0-9]", password):
        return False

    return True

def validate_password_input(password):
    """
    Perform basic input validation for a login password.

    This deliberately does not enforce password strength,
    because existing users may have older passwords that
    do not satisfy the current registration requirements.
    """

    if not isinstance(password, str):
        return False

    if not password or len(password) > 1024:
        return False

    return True

# ============================================================
# PASSWORD VERIFICATION
# ============================================================

def verify_user_password(user, password):
    """
    Verify whether a submitted password matches a user's
    stored password hash.

    Uses Werkzeug's check_password_hash(), which automatically
    handles the salt and hashing parameters stored in the hash.

    Args:
        user (sqlite3.Row | None): User retrieved from the database.
        password (str): Plain-text password submitted by the user.

    Returns:
        bool:
            True  - Password matches the stored hash.
            False - User does not exist or password is incorrect.

    Security:
        Never compares plain-text passwords against database
        values and never returns the stored password hash.
    """

    if not user:
        return False

    return check_password_hash(
        user["password_hash"],
        password
    )

# ============================================================
# AUTHENTICATION
# ============================================================

def login_required(view):
    """
    Decorator that restricts access to authenticated routes.

    Checks whether a user ID exists in the Flask session.

    If the user is not authenticated:
        Redirects them to the login page.

    If the user is authenticated:
        Allows the requested route to execute.

    Usage:

        @app.route("/dashboard")
        @login_required
        def dashboard():
            return render_template("dashboard.html")

    Args:
        view: Flask route function being protected.

    Returns:
        function: Wrapped route function.

    Note:
        Session presence alone does not establish that the
        account still exists. For stronger protection, validate
        the user ID against the database as well.
    """

    @wraps(view)
    def wrapped_view(*args, **kwargs):

        if "user_id" not in session:
            return redirect(url_for("login"))

        return view(*args, **kwargs)

    return wrapped_view

# ============================================================
#  CREATING NEW USER
# ============================================================

def validate_and_create_new_user(email, password, confirm_password):
    """
    Validate registration information and create a new user.

    Returns:
        tuple: (success, message, user)
    """

    email = email.strip().lower() if isinstance(email, str) else ""

    # Step 1: Validate email.
    if not validate_email(email):
        return False, "Please enter a valid email address.", None

    # Step 2: Check whether the account already exists.
    existing_user = db.get_user_by_email(email)

    if existing_user:
        return False, "An account with this email already exists.", None

    # Step 3: Check whether passwords match.
    if password != confirm_password:
        return False, "Password and confirm password do not match.", None

    # Step 4: Validate password strength.
    if not validate_password(password):
        print("validagte password fail")
        return False, (
            "Password must contain at least 12 characters, "
            "including an uppercase letter, a lowercase letter, "
            "a number, and a special character."
        ), None

    # Step 5: Create the account.
    user_created = db.create_user(email, password)

    if not user_created:
        return False, (
            "An account with this email address already exists."
        ), None

    # Step 6: Retrieve the newly created user.
    user = db.get_user_by_email(email)

    if not user:
        return False, "Account created, but login could not be completed.", None

    return True, "Your account has been created successfully.", user

# ============================================================
#  ADMIN USER PERVELIGAES
# ============================================================

def admin_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        # Check if the user is logged in
        if 'user_id' not in session:
            return redirect(url_for('breach_display', breach_ID='UAAA'))

        # Check the user's rank
        if db.get_user_by_id(session.get('user_id'))['rank'] != 'admin':
            #Basic user attempting adming preveligaes breach Unauthorized Admin Access Attempt
            return redirect(url_for('breach_display', breach_ID='UAAA'))

        return f(*args, **kwargs)

    return decorated_function

# ============================================================
#  GENERATORS
# ============================================================
def generate_reservation_code():
    """
    Generate a unique 10-character reservation code.

    Returns:
        str: Unique reservation code.
    """

    characters = string.ascii_uppercase + string.digits

    while True:

        code = ''.join(
            secrets.choice(characters)
            for _ in range(10)
        )

        if not db.get_reservation_by_code(code):
            return code

def generate_airway_id(origin_city, destination_city):
    """
    Generate an airway ID.

    Format:
        First 2 letters of origin city
        + First 2 letters of destination city
        + 6 random digits.

    Example:
        Warsaw -> Nador = WAN D123456 (without spaces: WAND123456)
    """

    origin_prefix = ''.join(
        char for char in origin_city.strip().upper()
        if char.isalpha()
    )[:2]

    destination_prefix = ''.join(
        char for char in destination_city.strip().upper()
        if char.isalpha()
    )[:2]

    if len(origin_prefix) != 2 or len(destination_prefix) != 2:
        raise ValueError("Airport city names must contain at least two letters.")

    random_digits = ''.join(random.choices(string.digits, k=6))

    return f"{origin_prefix}{destination_prefix}{random_digits}"

#check for SQLI inection
def has_sqli(value: str) -> bool:
    if not value:
        return False
    
    parsed = sqlparse.parse(value)
    for statement in parsed:
        for token in statement.flatten():
            if token.is_keyword and token.value.upper() in {
                "SELECT",
                "UNION",
                "INSERT",
                "UPDATE",
                "DELETE",
                "DROP",
                "OR",
                "AND",
            }:
                return True
    return False

#check for XSS
def contains_xss(text):
    # Common XSS patterns
    xss_patterns = [
        r"<\s*script\b",
        r"</\s*script\s*>",
        r"javascript\s*:",
        r"vbscript\s*:",
        r"data\s*:\s*text/html",
        r"\bon\w+\s*=",
        r"<\s*iframe\b",
        r"<\s*object\b",
        r"<\s*embed\b",
        r"<\s*svg\b",
        r"<\s*img\b[^>]*\bonerror\s*=",
        r"<\s*body\b[^>]*\bonload\s*=",
    ]

    for pattern in xss_patterns:
        if re.search(pattern, text, re.IGNORECASE):
            return True

    return False

#find Breach
def find_Breach(breach_ID):
    json_path = './breaches.json'

    with open(json_path, 'r', encoding='utf-8') as file:
        breaches = json.load(file)

    # Find the breach matching the provided ID
    breach = next(
        (b for b in breaches if b['breachId'].lower() == breach_ID.lower()),
        None
    )
    return breach