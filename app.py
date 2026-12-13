
import os
from datetime import date, datetime
from dotenv import load_dotenv
from pathlib import Path
import math
from urllib.parse import urlencode
import libinjection
import time
import threading
# Load .env from the same directory as app.py
BASE_DIR = Path(__file__).resolve().parent
load_dotenv(BASE_DIR / ".env")

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    session,
    flash,
    jsonify
)

from flask_wtf.csrf import CSRFProtect, CSRFError

import db

from helpers import *


# ============================================================
# APPLICATION CONFIGURATION
# ============================================================

app = Flask(__name__)

# Secret key used to sign sessions and CSRF tokens.
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")

if not app.config["SECRET_KEY"]:
    raise RuntimeError("SECRET_KEY environment variable is required.")

authenticated_sessions = set()
# Secure session cookie configuration.
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SECURE=True,  # Requires HTTPS
    SESSION_COOKIE_SAMESITE="Lax",
    PERMANENT_SESSION_LIFETIME=1800
)

# Enable CSRF protection.
csrf = CSRFProtect(app)
@app.errorhandler(CSRFError)
def handle_csrf_error(error):
    return redirect(url_for("breach_display", breach_ID="CSRF"))

#route unvalid sessions:
PROTECTED_ENDPOINTS = {
    "book",
    "reservations",
    "user_reservations",
    "check_in",
    "admin",
    "admin_users",
    "admin_generate_users",
    "admin_delete_user",
    "admin_create_user",
    "admin_airports",
    "admin_airways",
    "admin_create_airway",
    "admin_delete_airway",
    "admin_flights",
    "admin_delete_flight",
    "admin_schedule_flight"
}

#PTB-File targets
PTB_FILE_TARGETS = [
    "/uploads",
    "/documents",
    "/files",
    "/download",
    "/attachments",
    "/media",
    "/exports",
    "/backups",
    "/logs",
    "/config",
    "/reports",
    "/invoices"
]

@app.before_request
def detect_expired_session_reuse():

    # Only monitor protected routes
    if request.endpoint not in PROTECTED_ENDPOINTS:
        return

    # Check whether the browser sent a session cookie
    session_cookie = request.cookies.get(
        app.config.get("SESSION_COOKIE_NAME", "session")
    )

    # Check whether this browser previously authenticated
    previously_authenticated = session.get("authenticated", False)

    # Detect a potentially expired or rejected authenticated session
    if session_cookie and previously_authenticated and not session.get("user_id"):

        app.logger.warning(
            "SESSION EXPIRATION BYPASS DETECTED: "
            "Protected endpoint: %s | IP: %s",
            request.endpoint,
            request.remote_addr
        )

        return redirect(url_for('breach_display', breach_ID='SBF'))
    

#PTB-File Protection
@app.before_request
def detect_path_traversal_attempt():
    requested_path = request.path.lower()

    for target in PTB_FILE_TARGETS:

        if requested_path == target or requested_path.startswith(target + "/"):

            return redirect(
                url_for("breach_display", breach_ID="PTB-File")
            )



# ============================================================
# LOGIN BRUTE FORCE DETECTION
# ============================================================

MAX_LOGIN_ATTEMPTS = 5
LOGIN_ATTEMPT_WINDOW = 60      # 1 minute
LOGIN_LOCKOUT_DURATION = 10     # 10 seconds, for production purpeses should be higher
login_attempts = {}
login_attempts_lock = threading.Lock()


def record_failed_login(ip, email):

    key = (ip, email.lower())
    current_time = time.monotonic()

    with login_attempts_lock:

        data = login_attempts.get(key, {
            "attempts": [],
            "blocked_until": 0
        })

        # Already blocked
        if current_time < data["blocked_until"]:
            return True

        # Remove attempts outside the 10-minute window
        data["attempts"] = [
            attempt for attempt in data["attempts"]
            if current_time - attempt < LOGIN_ATTEMPT_WINDOW
        ]

        # Record the failed attempt
        data["attempts"].append(current_time)

        # Check whether the threshold was exceeded
        if len(data["attempts"]) >= MAX_LOGIN_ATTEMPTS:

            data["blocked_until"] = (
                current_time + LOGIN_LOCKOUT_DURATION
            )

            login_attempts[key] = data
            return True

        login_attempts[key] = data
        return False


def clear_login_attempts(ip, email):

    key = (ip, email.lower())

    with login_attempts_lock:
        login_attempts.pop(key, None)


# ============================================================
# DATABASE INITIALIZATION
# ============================================================

db.init_db()

airports_list = []
def get_all_avalibale_cities():
    # get's all avalibale cities at the start of the deployment and when a new city is added for optimiation
    global airports_list
    airports_list = []
    for item in db.get_all_airports():
        airports_list.append(item['city_name'])

get_all_avalibale_cities()
# ============================================================
# HOME PAGE
# ============================================================

@app.route("/")
def index():
    return render_template("index.html", available_cities= airports_list)


# ============================================================
# DISCOVER PAGE
# ============================================================


@app.route('/discover', methods=['GET', 'POST'])
def discover():

    # Retrieve all airports for the dropdowns
    airports_list = []
    for item in db.get_all_airports():
        airports_list.append(item['city_name'])

    results = []
    error = None

    selected_origin = ''
    selected_destination = ''

    if request.method == 'POST':

        # Retrieve submitted form values
        selected_origin = request.form.get('origin', '').strip()
        selected_destination = request.form.get('destination', '').strip()

        # At least one field must be completed
        if not selected_origin and not selected_destination:
            error = "Please select at least an origin or a destination."

        # Validate that submitted cities actually exist
        else:

            origin = None
            destination = None

            if selected_origin:
                origin = db.get_airport_by_city(selected_origin)

                if not origin:
                    error = "Invalid origin airport."

            if selected_destination and not error:
                destination = db.get_airport_by_city(selected_destination)

                if not destination:
                    error = "Invalid destination airport."

            # Search only if validation was successful
            if not error:

                if origin and destination:

                    # Search for a specific route
                    airway = db.get_airway_by_route(
                        origin['id'],
                        destination['id']
                    )

                    if airway:
                        results.append(airway)

                elif origin:

                    # Find all airways departing from the origin
                    results = db.get_airways_by_origin(origin['id'])

                elif destination:

                    # Find all airways arriving at the destination
                    results = db.get_airways_by_destination(destination['id'])

                # Attach airport information to each airway
                for airway in results:

                    origin_airport = db.get_airport_by_id(
                        airway['origin_id']
                    )

                    destination_airport = db.get_airport_by_id(
                        airway['destination_id']
                    )

                    airway['origin_city'] = origin_airport['city_name']
                    airway['origin_code'] = origin_airport['airport_code']

                    airway['destination_city'] = destination_airport['city_name']
                    airway['destination_code'] = destination_airport['airport_code']

    return render_template(
        'discover.html',
        airports_list=airports_list,
        results=results,
        error=error,
        selected_origin=selected_origin,
        selected_destination=selected_destination
    )


# ============================================================
# LOGIN
# ============================================================


@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "GET":
        return render_template(
            "login.html",
            auth_mode="login",
            auth_message=None
        )

    if request.form.get("form_type") != "login":
        return redirect(url_for("login"))

    email = request.form.get("email", "").strip().lower()
    password = request.form.get("password", "")

    #detection of SQLIection breach
    if has_sqli(password) or has_sqli(email):
        return redirect(url_for('breach_display', breach_ID='SQLI'))

    #detection of XSS
    if contains_xss(password) or contains_xss(email):
        return redirect(url_for('breach_display', breach_ID='XSS'))
    
    ip = request.remote_addr or "unknown"

    # Check whether this IP/email combination is blocked
    key = (ip, email)

    with login_attempts_lock:
        data = login_attempts.get(key, {})
        is_blocked = time.monotonic() < data.get("blocked_until", 0)

    if is_blocked:
        app.logger.warning(
            "LOGIN BRUTE FORCE DETECTED: IP=%s EMAIL=%s",
            ip, email
        )
        return redirect(url_for('breach_display', breach_ID='WAC'))

    # Weak admin credentials detection
    if password in [
        'admin', 'Admin', 'Admin1234',
        'admin1234', '012345689', '012345678'
    ]:
        return redirect(url_for('breach_display', breach_ID='WAC'))

    # Validate submitted information
    if not validate_email(email) or not validate_password(password):

        if record_failed_login(ip, email):
            app.logger.warning(
                "LOGIN BRUTE FORCE DETECTED: IP=%s EMAIL=%s",
                ip, email
            )
            return redirect(url_for('breach_display', breach_ID='LBF'))

        return render_template(
            "login.html",
            auth_mode="login",
            auth_message="Wrong email or password."
        ), 401

    # Retrieve user
    user = db.get_user_by_email(email)

    # Verify credentials
    if verify_user_password(user, password):

        # Reset failed attempts after successful login
        clear_login_attempts(ip, email)

        session.clear()
        session_id = secrets.token_hex(32)
        session["user_id"] = user["id"]
        session.permanent = True
        session['authenticated'] = True
        session['auth_session_id'] = session_id

        authenticated_sessions.add(session_id)

        return redirect(url_for("index"))

    # Incorrect credentials: record failed attempt
    if record_failed_login(ip, email):

        app.logger.warning(
            "LOGIN BRUTE FORCE DETECTED: IP=%s EMAIL=%s",
            ip, email
        )

        return redirect("/breach_display/LBF")

    return render_template(
        "login.html",
        auth_mode="login",
        auth_message="Wrong email or password."
    ), 401


# ============================================================
# CREATE ACCOUNT    
# ============================================================

@app.route("/createaccount", methods=["POST"])
def createaccount():
    # Retrieve registration information.
    email = request.form.get("email", "")
    password = request.form.get("password", "")
    confirm_password = request.form.get("confirm_password", "")

    # Validate information and create the account.
    success, message, user = validate_and_create_new_user(
        email,
        password,
        confirm_password
    )

    # Handle registration failure.
    if not success:
        flash(message, "error")
        return redirect(url_for("login", mode="register"))

    # Clear any previous session data.
    session.clear()

    # Authenticate the newly created user.
    session_id = secrets.token_hex(32)
    session["user_id"] = user["id"]
    session.permanent = True
    session['auth_session_id'] = session_id

    authenticated_sessions.add(session_id)

    # Display a welcome message on the home page.
    flash(message, "success")

    # Redirect the authenticated user to the home page.
    return redirect(url_for("index"))

# ============================================================
# LOGOUT
# ============================================================

@app.route("/logout")
@login_required
def logout():

    # Remove all session information.
    session.clear()

    return redirect(url_for("login"))



# ============================================================
# AIRPORTS
# ============================================================

@app.route('/airports', methods=['GET'])
def airports_api():

    airports = db.get_all_airports()

    return jsonify({
        "success": True,
        "count": len(airports),
        "airports": airports
    }), 200

# ============================================================
# AIRWAYS
# ============================================================
@app.route('/airways', methods=['GET'])
def airways_api():

    airways = db.get_all_airways()

    return jsonify({
        "success": True,
        "count": len(airways),
        "airways": airways
    }), 200

# ============================================================
# FLIGHTS
# ============================================================
@app.route('/flights')
def flights():
    origin = request.args.get('origin', '').strip()
    destination = request.args.get('destination', '').strip()
    departure = request.args.get('departure', '').strip()
    passengers = request.args.get('passengers', '1')

    flights_list = []
    error = None

    # Validate passenger count
    try:
        passengers = int(passengers)
        if passengers < 1:
            passengers = 1
        elif passengers > 9:
            passengers = 9
    except (ValueError, TypeError):
        passengers = 1

    # Search only when all required criteria are provided
    if origin and destination and departure:
        try:
            # Convert airport names to database IDs
            origin_airport = db.get_airport_by_name(origin)
            destination_airport = db.get_airport_by_name(destination)

            if not origin_airport or not destination_airport:
                error = "One or both selected airports could not be found."
            else:
                flights_list = db.get_available_flights(
                    origin_airport['id'],
                    destination_airport['id'],
                    departure
                )

                # Keep only flights that can accommodate
                # the requested number of passengers
                flights_list = [
                    flight for flight in flights_list
                    if flight['available_seats'] >= passengers
                ]

        except Exception as e:
            print(f"Error searching flights: {e}")
            error = "Something went wrong while searching for flights."

    return render_template(
        'flights.html',
        flights=flights_list,
        origin=origin,
        destination=destination,
        departure=departure,
        passengers=passengers,
        error=error,
        searched=bool(origin and destination and departure)
    )

# ============================================================
# BOOK
# ============================================================

@app.route('/book', methods=['POST'])
def book():

    # Check authentication
    if 'user_id' not in session:
        flash("You must be logged in to book a flight.", "error")
        return redirect(url_for('login'))

    # Retrieve submitted information
    flight_id = request.form.get('flight_id', type=int)
    passengers = request.form.get('passengers', type=int, default=1)

    origin = request.form.get('origin', '')
    destination = request.form.get('destination', '')
    departure = request.form.get('departure', '')

    # Prepare the return URL
    return_url = url_for(
        'flights',
        origin=origin,
        destination=destination,
        departure=departure,
        passengers=passengers
    )

    # Validate submitted information
    if not flight_id or not passengers or passengers < 1:
        flash("Invalid booking information.", "error")
        return redirect(return_url)

    try:
        # Add the logged-in user to the selected flight
        result = db.add_passenger(
            session['user_id'],
            flight_id
        )

        if result:
            flash("Your flight has been booked successfully!", "success")
        else:
            flash("Unable to book this flight. Please try again.", "error")

    except Exception as e:
        print(f"Booking error: {e}")
        flash("An unexpected error occurred while booking your flight.", "error")

    return redirect(url_for('reservations'))

# ============================================================
# RESERVATIONS
# ============================================================

@app.route('/reservations')
def reservations():

    # Check if the user is logged in
    if 'user_id' not in session:
        flash("Please log in to view your reservations.", "error")
        return redirect(url_for('login'))

    # Redirect to the user's personal reservations page
    return redirect(
        url_for('user_reservations', user_id=session['user_id'])
    )


@app.route('/reservations/<int:user_id>')
def user_reservations(user_id):

    # Check authentication
    if 'user_id' not in session:
        flash("Please log in to continue.", "error")
        return redirect(url_for('login'))

    # Prevent users from accessing another user's reservations
    if user_id != session['user_id']:
        #URL ID INJECTION breach (Insecure Direct Object Reference)
        return redirect(url_for('breach_display', breach_ID='IDOR-reservations'))

    # Retrieve the user's reservations
    reservations_list = db.get_passenger_flights(user_id)
    print(reservations_list)
    return render_template(
        'reservations.html',
        reservations=reservations_list
    )

# ============================================================
# CHECKIN
# ============================================================

@app.route("/check-in/<reservation_code>", methods=["GET", "POST"])
def check_in(reservation_code):

    if "user_id" not in session:
        return redirect(url_for("login"))

    reservation = db.get_reservation_by_code(reservation_code)

    if not reservation:
        #IDOR breach
        return redirect(url_for('breach_display', breach_ID='IDOR-reservation'))

    if int(reservation["passenger_id"]) != int(session["user_id"]):
        #IDOR breach
        return redirect(url_for('breach_display', breach_ID='IDOR-reservation'))

    if reservation["checked_in"]:
        flash("You are already checked in.", "info")
        return redirect(
            url_for("user_reservations", user_id=session["user_id"])
        )


    if request.method == "POST":

        # MSA - Mass Assignment Attempt Detection
        allowed_fields = {
            "first_name",
            "last_name",
            "passport",
            "csrf_token"
        }
        submitted_fields = set(request.form.keys())
        # Detect fields that are not part of the check-in form
        unexpected_fields = submitted_fields - allowed_fields
        if unexpected_fields:
            return redirect(url_for('breach_display', breach_ID='MSA'))

        first_name = request.form.get("first_name", "").strip()
        last_name = request.form.get("last_name", "").strip()
        passport = request.files.get("passport")

        # Check required fields
        if not first_name or not last_name or not passport or not passport.filename:
            flash("Please fill in all fields and upload your passport.", "error")
            #removing reaiuredi nput tag breach (Client-Side Validation Bypass)
            return redirect(url_for('breach_display', breach_ID='CSVB'))

        # Check passport file type
        if not is_valid_passport_file(passport):
            #file injection breach(Client-Side File Type Validation Bypass)
            return redirect(url_for('breach_display', breach_ID='CSFTVB'))

        # Complete check-in
        if db.check_in_passenger(reservation_code):
            flash("Check-in completed successfully!", "success")
        else:
            flash("Unable to complete check-in.", "error")

        return redirect(
            url_for("user_reservations", user_id=session["user_id"])
        )
    return render_template(
    "check_in.html",
    reservation=reservation
)

# ============================================================
# ADMIN PANEL
# ============================================================
@app.route('/admin')
@admin_required
def admin():
    return render_template('admin.html')


@app.route('/admin/users')
@admin_required
def admin_users():

    search = request.args.get("search", "").strip()
    rank = request.args.get("rank", "all")

    if rank not in ("all", "admin", "Basic"):
        rank = "all"

    try:
        page = int(request.args.get("page", 1))
        page = max(1, page)
    except (ValueError, TypeError):
        page = 1

    users, total_users, total_pages = db.get_users_paginated(
        page=page,
        per_page=50,
        search=search,
        rank=rank
    )

    page = min(page, total_pages)

    return render_template(
        "admin_users.html",
        users=users,
        total_users=total_users,
        total_pages=total_pages,
        current_page=page,
        search=search,
        rank=rank,
        current_user_id=session.get("user_id")
    )

@app.route('/admin/users/generate', methods=['POST'])
@admin_required
def admin_generate_users():

    created = db.create_random_users(500)

    if created == 500:

        flash(
            "Successfully generated 500 random users.",
            "success"
        )

    else:

        flash(
            f"User generation failed or was incomplete. "
            f"Created: {created}.",
            "error"
        )

    return redirect(url_for("admin_users"))

@app.route('/admin/users/delete/<int:user_id>', methods=['POST'])
@admin_required
def admin_delete_user(user_id):

    if user_id == session.get("user_id"):
        flash("You cannot delete your own account.", "error")
        return redirect(url_for("admin_users"))

    if db.delete_user(user_id):
        flash("User successfully deleted.", "success")
    else:
        flash("User could not be deleted.", "error")

    return redirect(url_for("admin_users"))

@app.route("/admin/users/create", methods=["POST"])
@admin_required
def admin_create_user():

    email = request.form.get("email", "").strip()
    confirm_email = request.form.get("confirm_email", "").strip()

    is_admin = request.form.get("is_admin") == "on"

    if not email or not confirm_email:  
        flash("Please fill in all required fields.", "error")
        return redirect(url_for("admin_users"))

    if not validate_email(email):
        flash("Please enter a valid email address.", "error")
        return redirect(url_for("admin_users"))

    if email.lower() != confirm_email.lower():
        flash("Email addresses do not match.", "error")
        return redirect(url_for("admin_users"))

    if db.get_user_by_email(email):
        flash("An account with this email already exists.", "error")
        return redirect(url_for("admin_users"))

    alphabet = string.ascii_letters + string.digits + "!@#$%^&*"

    password = "".join(
        secrets.choice(alphabet) for _ in range(20)
    )

    rank = "admin" if is_admin else "Basic"

    if db.create_user(email, password, rank):

        # Show password once after successful creation
        flash("User successfully created.", "success")
        flash(password, "generated_password")

    else:
        flash("User could not be created.", "error")

    return redirect(url_for("admin_users"))

@app.route("/admin/airports", methods=["GET", "POST"])
@admin_required
def admin_airports():

    if request.method == "POST":

        city_name = request.form.get("city_name", "").strip()
        airport_code = request.form.get("airport_code", "").strip().upper()

        # Validate city name
        if not city_name:
            flash("City name is required.", "danger")
            return redirect(url_for("admin_airports"))

        # Validate airport code
        if not re.fullmatch(r"[A-Z]{3}", airport_code):
            flash(
                "Airport code must contain exactly three letters.",
                "danger"
            )
            return redirect(url_for("admin_airports"))

        # Check whether the airport code already exists
        if db.get_airport_by_code(airport_code):
            flash(
                f"Airport code {airport_code} already exists.",
                "danger"
            )
            return redirect(url_for("admin_airports"))

        # Create airport
        if db.create_airport(city_name, airport_code):
            get_all_avalibale_cities()
            flash("Airport created successfully.", "success")
        else:
            flash(
                "Could not create airport. The airport code may already exist.",
                "danger"
            )

        return redirect(url_for("admin_airports"))

    # Search and pagination
    search = request.args.get("search", "").strip()

    try:
        page = max(1, int(request.args.get("page", 1)))
    except (ValueError, TypeError):
        page = 1

    result = db.search_airports(search=search, page=page)

    return render_template(
        "admin_airports.html",
        airports=result["airports"],
        search=search,
        page=result["page"],
        total_pages=result["total_pages"],
        total=result["total"]
    )

@app.route("/admin/airways")
@admin_required
def admin_airways():

    # Search
    search = request.args.get("search", "").strip()

    # Pagination
    try:
        current_page = max(1, int(request.args.get("page", 1)))
    except (ValueError, TypeError):
        current_page = 1

    per_page = 50
    offset = (current_page - 1) * per_page

    # Retrieve available airports using the existing function
    airports = db.get_all_airports()

    # Retrieve matching airways
    airways = db.get_airways_page(
        search=search,
        limit=per_page,
        offset=offset
    )

    total_airways = db.count_airways(search)

    total_pages = max(1, math.ceil(total_airways / per_page))

    # Prevent invalid page numbers
    if current_page > total_pages:
        return redirect(url_for(
            "admin_airways",
            search=search,
            page=total_pages
        ))

    return render_template(
        "admin_airways.html",
        airports=airports,
        airways=airways,
        search=search,
        total_airways=total_airways,
        current_page=current_page,
        total_pages=total_pages
    )

@app.route("/admin/airways/create", methods=["POST"])
@admin_required
def admin_create_airway():

    origin_id = request.form.get("origin", "").strip()
    destination_id = request.form.get("destination", "").strip()

    # Retrieve the actual available airports from the database
    airports = db.get_all_airports()

    # Build a dictionary of valid airport IDs
    valid_airports = {
        str(airport["id"]): airport
        for airport in airports
    }

    # Validate that both fields were submitted
    if not origin_id or not destination_id:
        flash("Both origin and destination are required.", "error")
        return redirect(url_for("admin_airways"))

    # Validate that submitted IDs are actually available
    if (
        origin_id not in valid_airports
        or destination_id not in valid_airports
    ):
        flash("Invalid airport selection.", "error")
        return redirect(url_for("admin_airways"))

    # Convert validated IDs to integers
    origin_id = int(origin_id)
    destination_id = int(destination_id)

    # Origin and destination cannot be identical
    if origin_id == destination_id:
        flash("Origin and destination cannot be the same.", "error")
        return redirect(url_for("admin_airways"))

    origin = valid_airports[str(origin_id)]
    destination = valid_airports[str(destination_id)]

    # Prevent duplicate airport combinations
    if db.airway_route_exists(origin_id, destination_id):
        flash(
            "An airway already exists between these airports.",
            "error"
        )
        return redirect(url_for("admin_airways"))

    # Generate and insert a unique airway ID
    max_attempts = 10

    for attempt in range(max_attempts):

        airway_id = generate_airway_id(
            origin["city_name"],
            destination["city_name"]
        )

        if db.create_airway(origin_id, destination_id, airway_id):

            flash(
                f"Airway {airway_id} created successfully!",
                "success"
            )

            return redirect(url_for("admin_airways"))

    flash(
        "Unable to generate a unique airway ID. Please try again.",
        "error"
    )

    return redirect(url_for("admin_airways"))

@app.route("/admin/airways/delete/<int:airway_db_id>", methods=["POST"])
@admin_required
def admin_delete_airway(airway_db_id):

    deleted = db.delete_airway(airway_db_id)

    if deleted:
        flash("Airway deleted successfully.", "success")
    else:
        flash("Airway not found.", "error")

    # Preserve the current search and pagination
    search = request.form.get("search", "").strip()

    try:
        page = max(1, int(request.form.get("page", 1)))
    except (ValueError, TypeError):
        page = 1

    return redirect(url_for(
        "admin_airways",
        search=search,
        page=page
    ))

@app.route("/admin/flights", methods=["GET"])
@admin_required
def admin_flights():
    """Admin page showing all flights with airway/date filters and pagination."""
    page_raw = request.args.get("page", "1")
    try:
        page = max(1, int(page_raw))
    except (TypeError, ValueError):
        page = 1

    selected_airway = request.args.get("airway", "").strip()
    airway_code = request.args.get("airway_code", "").strip().upper()
    date_filter = request.args.get("date_filter", "").strip().lower()
    date_value = request.args.get("date_value", "").strip()

    # Accept only known date operators. A date operator without a date
    # is ignored, and malformed dates are rejected with a flash message.
    if date_filter not in ("", "after", "before", "on"):
        date_filter = ""

    if date_filter and not date_value:
        date_filter = ""
    elif date_value:
        try:
            date.fromisoformat(date_value)
        except ValueError:
            flash("Please enter a valid date.", "error")
            date_value = ""
            date_filter = ""

    result = db.get_admin_flights_paginated(
        page=page,
        per_page=50,
        airway_id=selected_airway,
        airway_code=airway_code,
        date_filter=date_filter,
        date_value=date_value
    )

    return render_template(
        "admin_flights.html",
        flights=result["flights"],
        airways=db.get_admin_airways(),
        total_flights=result["total"],
        current_page=result["page"],
        total_pages=result["total_pages"],
        selected_airway=selected_airway,
        airway_code=airway_code,
        date_filter=date_filter,
        date_value=date_value
    )

@app.route("/admin/flights/<int:flight_id>/delete", methods=["POST"])
@admin_required
def admin_delete_flight(flight_id):
    """Delete a flight and return to the same filtered page."""
    deleted = db.delete_flight(flight_id)

    if deleted:
        flash(
            f"Flight #{flight_id} was deleted. Its passenger reservations were also removed.",
            "success"
        )
    else:
        flash("Flight could not be deleted, or it no longer exists.", "error")

    # Preserve the current filter and page after deletion.
    return redirect(url_for(
        "admin_flights",
        page=request.form.get("page", "1"),
        airway=request.form.get("airway", ""),
        airway_code=request.form.get("airway_code", "").upper(),
        date_filter=request.form.get("date_filter", ""),
        date_value=request.form.get("date_value", "")
    ))

@app.route("/admin/flights/schedule/<string:airway_id>", methods=["GET", "POST"])
@admin_required
def admin_schedule_flight(airway_id):

    # Look up the airway using its external airway code.
    airway = db.get_airway_for_scheduling(airway_id)

    # Reject invalid airway identifiers.
    if airway is None:
        #IDOR breach
        return redirect(url_for('breach_display', breach_ID='IDOR-schedule'))

    if request.method == "POST":
        departure_value = request.form.get("departure_time", "").strip()
        arrival_value = request.form.get("arrival_time", "").strip()
        seats_value = request.form.get("total_seats", "").strip()

        try:
            # Convert the submitted values into Python datetime objects.
            departure_time = datetime.fromisoformat(departure_value)
            arrival_time = datetime.fromisoformat(arrival_value)

            # Validate the departure and arrival times.
            if arrival_time <= departure_time:
                raise ValueError("Arrival must be later than departure.")

            # Validate the number of seats.
            total_seats = int(seats_value)

            if total_seats <= 0:
                raise ValueError("Total seats must be greater than zero.")

            # Store the dates in a consistent SQLite-compatible format.
            departure_db = departure_time.strftime("%Y-%m-%d %H:%M:%S")
            arrival_db = arrival_time.strftime("%Y-%m-%d %H:%M:%S")

            # Create the flight using the internal airways.id value.
            db.create_flight(
                airway["id"],
                departure_db,
                arrival_db,
                total_seats
            )

            # Redirect to the admin flights page, filtering by airway and
            # the departure date.
            query = urlencode({
                "airway": "",
                "airway_code": airway["airway_id"],
                "date_filter": "on",
                "date_value": departure_time.strftime("%Y-%m-%d")
            })

            flash("Flight successfully created.", "success")

            return redirect(f"/admin/flights?{query}")

        except (ValueError, TypeError, OverflowError) as error:
            flash(str(error), "error")

        except Exception:
            app.logger.exception("Failed to create a scheduled flight.")
            flash("An unexpected error occurred while creating the flight.", "error")

    return render_template(
        "admin_schedule_flight.html",
        airway=airway
    )

# ============================================================
# BREACH
# ============================================================

@app.route('/Breachdsipaly/<breach_ID>')
def breach_display(breach_ID):

    breach = find_Breach(breach_ID)

    return render_template(
        'Breachdisplay.html',
        breach_id=breach['breachId'],
        breach_name=breach['breachName'],
        severity=breach['breachSeverity'],
        category=breach['category'],
        affected_areas=breach['location'],
        description=breach['description'],
        prevention=breach['prevention']
    )

# ============================================================
# APPLICATION ENTRY POINT
# ============================================================
if __name__ == "__main__":
    app.run(debug=False)
