import sqlite3
import random
from datetime import datetime, timedelta
from werkzeug.security import generate_password_hash
from helpers import generate_reservation_code


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

# SQLite database file.
# The database will be created in the application's
# current working directory if it does not already exist.
DATABASE_PATH = "./db.db"


# ============================================================
# DATABASE CONNECTION
# ============================================================

def get_db_connection():
    """
    Establish and return a connection to the SQLite database.

    - Uses the database file specified by DATABASE_PATH.
    - Sets sqlite3.Row as the row factory, allowing database
      results to be accessed using column names.
    - Enables foreign key constraints.

    Returns:
        sqlite3.Connection: An active SQLite database connection.
    """

    connection = sqlite3.connect(
        DATABASE_PATH,
        timeout=10
    )

    # Allow accessing query results using column names.
    connection.row_factory = sqlite3.Row

    # Enforce foreign key constraints.
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# ============================================================
# DATABASE INITIALIZATION
# ============================================================

def creat_airports_table():
    """
    Initialize the SQLite database.

    Creates the users table if it does not already exist.

    airports table structure:
        id:            Unique airport identifier (primary key).
        city_name:     Name of the city.
        airport_code:  Three-letter IATA airport code.

    Also creates multiple demo airports
    """

    with get_db_connection() as connection:

        # Create users table.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS airports (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                city_name VARCHAR(100) NOT NULL,
                airport_code VARCHAR(3) NOT NULL UNIQUE
            );
        """)
        print("Airports table created")


# Insert mock airports
        airports = [
            ("Warsaw", "WAW"),
            ("Nador", "NDR"),
            ("Tetouan", "TTU"),
            ("Tangier", "TNG"),
            ("Casablanca", "CMN")
        ]

        connection.executemany("""
            INSERT OR IGNORE INTO airports (city_name, airport_code)
            VALUES (?, ?)
        """, airports)
        print("Demo Airports added to the databse ")

        connection.commit()

def creat_users_table():
    """
    Initialize the SQLite database.

    Creates the users table if it does not already exist.

    Users table structure:
        id:            Unique user identifier.
        email:         User's email address (unique).
        password_hash: Securely hashed user password.
        Rank:          User Rank (admin/basic)
        created_at:   Account creation timestamp.

    Also creates a demo account if one does not already exist:
        Email:    demo@rifair.com
        Password: Demo123#
    And Admin Accoune if one does not already esixt:
        Email:    admin@rifair.com
        Password: RzE&Z&w78sj3

    The demo password is securely hashed before storage.

    Calling this function multiple times will not create
    duplicate demo accounts.
    """

    with get_db_connection() as connection:

        # Create users table.
        connection.execute("""
                            CREATE TABLE IF NOT EXISTS users (
                                id INTEGER PRIMARY KEY AUTOINCREMENT,
                                email TEXT NOT NULL UNIQUE COLLATE NOCASE,
                                password_hash TEXT NOT NULL,
                                rank TEXT NOT NULL DEFAULT 'Basic' CHECK (rank IN ('Basic', 'admin')),
                                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                            );
        """)
        print("Databse created as db.db")

        # Check whether the demo account already exists.
        demo_user = connection.execute(
            """
            SELECT id
            FROM users
            WHERE email = ?
            """,
            ("demo@rifair.com",)
        ).fetchone()

        # Create the demo account only if it does not exist.
        if demo_user is None:
            demo_password = "Demo123#"
            demo_password_hash = generate_password_hash(
                demo_password,
                method="scrypt"
            )

            connection.execute(
                """
                INSERT INTO users (email, password_hash)
                VALUES (?, ?)
                """,
                ("demo@rifair.com", demo_password_hash)
            )
            print(
                f"Demo account created "
                f"email: demo@rifair.com | "
                f"password: {demo_password}"
            )

        admin_email = "admin@rifair.com"
        admin_user = connection.execute(
            """
            SELECT id
            FROM users
            WHERE email = ?
            """,
            (admin_email,)
        ).fetchone()

        # Create the admin account only if it does not exist.
        if admin_user is None:
            admin_password = "RzE&Z&w78sj3"

            admin_password_hash = generate_password_hash(
                admin_password,
                method="scrypt"
            )

            connection.execute(
                """
                INSERT INTO users (email, password_hash, rank)
                VALUES (?, ?, ?)
                """,
                (admin_email, admin_password_hash, "admin")
            )
            print(
                f"Admin account created "
                f"email: {admin_email} | "
                f"generated password: {admin_password}"
            )

        connection.commit()

def creat_airways_table():
    """
    Initialize the airways table.

    Airways table structure:
        id:             Unique airway identifier.
        origin_id:      Foreign key referencing the origin airport.
        destination_id: Foreign key referencing the destination airport.
        airway_id :     The ID for the airway  used for aviation agencies

    Also creates one demo airway between airport(WAW) 1 and 3 (TET).
    """

    with get_db_connection() as connection:

        # Create airways table.
        connection.execute("""
            CREATE TABLE IF NOT EXISTS airways (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                origin_id INTEGER NOT NULL,
                destination_id INTEGER NOT NULL,
                airway_id TEXT NOT NULL UNIQUE,

                FOREIGN KEY (origin_id) REFERENCES airports(id),
                FOREIGN KEY (destination_id) REFERENCES airports(id),

                UNIQUE (origin_id, destination_id),

                CHECK (origin_id != destination_id)
            )
        """)

        print("Airways table created")

        # Insert mock airway: Warsaw -> Tetouan.
        connection.execute("""
            INSERT OR IGNORE INTO airways (origin_id, destination_id, airway_id)
            VALUES (?, ?, ?)
        """, (1, 3, "TEWA001235"))

        print("Demo airway added to the database")

        connection.commit()

def creat_flights_table():
    """
    Initialize the flights table.

    Flights table structure:
        id:             Unique flight identifier.
        airway_id:      Foreign key referencing airways.id.
        airway_code:    External aviation airway code.
        departure_time: Flight departure date and time.
        arrival_time:   Flight arrival date and time.
        total_seats:    Total number of seats.
        available_seats: Number of remaining seats.
    """

    with get_db_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS flights (
                id INTEGER PRIMARY KEY AUTOINCREMENT,

                airway_id INTEGER NOT NULL,
                airway_code TEXT NOT NULL,

                departure_time DATETIME NOT NULL,
                arrival_time DATETIME NOT NULL,

                total_seats INTEGER NOT NULL,
                available_seats INTEGER NOT NULL,

                FOREIGN KEY (airway_id) REFERENCES airways(id) ON DELETE CASCADE,

                CHECK (total_seats > 0),
                CHECK (available_seats >= 0),
                CHECK (available_seats <= total_seats),
                CHECK (arrival_time > departure_time)
            )
        """)

        print("Flights table created")

        connection.commit()

def creat_passengers_table():
    """
    Initialize the passengers/reservations table.

    Table structure:
        id:              Unique reservation identifier.
        passenger_id:    Foreign key referencing users.id.
        flight_id:       Foreign key referencing flights.id.
        reservation_code: Unique 10-character reservation code.
    """

    with get_db_connection() as connection:

        connection.execute("""
            CREATE TABLE IF NOT EXISTS passengers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                passenger_id INTEGER NOT NULL,
                flight_id INTEGER NOT NULL,
                reservation_code TEXT UNIQUE NOT NULL,
                checked_in INTEGER NOT NULL DEFAULT 0,

                FOREIGN KEY (passenger_id) REFERENCES users(id) ON DELETE CASCADE,
                FOREIGN KEY (flight_id) REFERENCES flights(id) ON DELETE CASCADE
            );
        """)

        print("Passengers table created")

        connection.commit()

def init_db():
    creat_users_table()
    creat_airports_table()
    creat_airways_table()
    creat_flights_table()
    creat_passengers_table()

# ============================================================
# USER RETRIEVAL
# ============================================================

def get_user_by_email(email):
    """
    Retrieve a user from the database using their email address.

    The query uses a parameterized SQL statement to prevent
    SQL injection attacks.

    Args:
        email (str): Email address of the requested user.

    Returns:
        sqlite3.Row | None:
            User information if an account exists,
            otherwise None.

    Note:
        The returned row includes the password hash.
        Never expose it to the frontend.
    """

    with get_db_connection() as connection:

        user = connection.execute(
            """
            SELECT id, email, password_hash, rank, created_at
            FROM users
            WHERE email = ? COLLATE NOCASE
            """,
            (email,)
        ).fetchone()

        return user

def get_user_by_id(user_id):
    """
    Retrieve a user using their unique database ID.

    This function is useful for checking whether a user
    associated with an existing Flask session still exists.

    Args:
        user_id (int): Unique identifier of the user.

    Returns:
        sqlite3.Row | None:
            User information if found, otherwise None.

        Password hashes are deliberately excluded from the result.
    """

    with get_db_connection() as connection:

        user = connection.execute(
            """
            SELECT id, email, created_at, rank, created_at
            FROM users
            WHERE id = ?
            """,
            (user_id,)
        ).fetchone()

        return user

def get_users_paginated(page=1, per_page=50, search="", rank="all"):
    """
    Retrieve a paginated list of users.

    Supports:
        - Searching by email (partial match).
        - Searching by ID (exact match).
        - Filtering by rank.

    Returns:
        tuple: (users, total_users, total_pages)
    """

    page = max(1, int(page))
    per_page = min(50, max(1, int(per_page)))

    conditions = []
    params = []

    # Search by email or ID
    if search:
        search = search.strip()

        if search.isdigit():
            conditions.append("(id = ? OR email LIKE ?)")
            params.extend((int(search), f"%{search}%"))
        else:
            conditions.append("email LIKE ?")
            params.append(f"%{search}%")

    # Filter by rank
    if rank in ("admin", "Basic"):
        conditions.append("rank = ?")
        params.append(rank)

    where_clause = ""

    if conditions:
        where_clause = "WHERE " + " AND ".join(conditions)

    with get_db_connection() as connection:

        # Get total matching users
        total_users = connection.execute(
            f"""
            SELECT COUNT(*)
            FROM users
            {where_clause}
            """,
            params
        ).fetchone()[0]

        total_pages = max(
            1,
            (total_users + per_page - 1) // per_page
        )

        # Keep requested page within valid bounds
        page = min(page, total_pages)

        offset = (page - 1) * per_page

        users = connection.execute(
            f"""
            SELECT id, email, rank, created_at
            FROM users
            {where_clause}
            ORDER BY id DESC
            LIMIT ? OFFSET ?
            """,
            (*params, per_page, offset)
        ).fetchall()

        return users, total_users, total_pages

def delete_user(user_id):
    """
    Delete a user using their database ID.

    Returns:
        bool:
            True  - User successfully deleted.
            False - User does not exist or deletion failed.
    """

    try:
        with get_db_connection() as connection:

            cursor = connection.execute(
                """
                DELETE FROM users
                WHERE id = ?
                """,
                (user_id,)
            )

            connection.commit()

            return cursor.rowcount > 0

    except sqlite3.IntegrityError:
        # The user may be referenced by another table.
        return False

    except sqlite3.Error:
        return False

# ============================================================
# USER CREATION
# ============================================================

def create_user(email, password, rank="Basic"):
    """
    Create a new user account in the database.

    The password is hashed using Werkzeug's scrypt algorithm
    before being stored. Plain-text passwords are never saved.

    Args:
        email (str): Email address of the new user.
        password (str): Plain-text password to hash and store.
        rank (str): Account rank, either 'basic' or 'admin'.

    Returns:
        bool: True if created, False otherwise.
    """

    if rank not in ("Basic", "admin"):
        return False

    password_hash = generate_password_hash(
        password,
        method="scrypt"
    )

    try:
        with get_db_connection() as connection:
            connection.execute(
                """
                INSERT INTO users (email, password_hash, rank)
                VALUES (?, ?, ?)
                """,
                (email, password_hash, rank)
            )

            connection.commit()

        return True

    except sqlite3.IntegrityError:
        return False

    except sqlite3.Error:
        return False

def create_random_users(amount=500):
    """
    Generate random basic users.

    Each account receives:
        - A unique random email address.
        - A randomly generated password.
        - A securely hashed password.

    Returns:
        int: Number of successfully created users.
    """

    import secrets

    try:
        with get_db_connection() as connection:

            users = []

            for _ in range(amount):

                email = (
                    f"user_{secrets.token_hex(12)}"
                    "@example.com"
                )

                password = secrets.token_urlsafe(32)

                password_hash = generate_password_hash(
                    password,
                    method="scrypt"
                )

                users.append((email, password_hash))

            cursor = connection.executemany(
                """
                INSERT INTO users (email, password_hash)
                VALUES (?, ?)
                """,
                users
            )

            connection.commit()

            return cursor.rowcount

    except sqlite3.Error:
        return 0

# ============================================================
# AIRPORTS
# ============================================================
def get_all_airports():
    """
    Retrieve all airports from the database.

    Returns:
        list: A list of dictionaries containing airport information.
    """

    with get_db_connection() as connection:

        airports = connection.execute("""
            SELECT id, city_name, airport_code
            FROM airports
            ORDER BY city_name ASC
        """).fetchall()

        return [dict(airport) for airport in airports]

def get_airport_by_city(city_name):
    """
    Retrieve an airport using its city name.

    The search is case-insensitive.

    Args:
        city_name (str): Name of the city.

    Returns:
        dict | None: Airport information or None if not found.
    """

    with get_db_connection() as connection:

        airport = connection.execute("""
            SELECT id, city_name, airport_code
            FROM airports
            WHERE city_name = ? COLLATE NOCASE
            LIMIT 1
        """, (city_name,)).fetchone()

        return dict(airport) if airport else None

def get_airport_by_code(airport_code):
    """
    Retrieve an airport using its IATA airport code.

    The search is case-insensitive.

    Args:
        airport_code (str): Three-letter airport code.

    Returns:
        dict | None: Airport information or None if not found.
    """

    with get_db_connection() as connection:

        airport = connection.execute("""
            SELECT id, city_name, airport_code
            FROM airports
            WHERE airport_code = ? COLLATE NOCASE
            LIMIT 1
        """, (airport_code,)).fetchone()

        return dict(airport) if airport else None

def get_airport_by_id(airport_id):
    """
    Retrieve an airport using its database ID.

    Args:
        airport_id (int): Unique airport identifier.

    Returns:
        dict | None: Airport information or None if not found.
    """

    with get_db_connection() as connection:

        airport = connection.execute("""
            SELECT id, city_name, airport_code
            FROM airports
            WHERE id = ?
        """, (airport_id,)).fetchone()

        return dict(airport) if airport else None

def get_airport_by_name(name):
    with get_db_connection() as connection:
        airport = connection.execute("""
            SELECT * FROM airports
            WHERE city_name = ? COLLATE NOCASE
        """, (name,)).fetchone()

        return dict(airport) if airport else None

def search_airports(search="", page=1, per_page=50):
    """
    Retrieve airports with pagination and optional search.

    Searches by city name, airport code, or airport ID.

    Returns:
        dict: Airports, total count, and pagination information.
    """

    page = max(1, page)
    per_page = min(50, max(1, per_page))
    offset = (page - 1) * per_page

    search = search.strip()

    with get_db_connection() as connection:

        if search:
            query = """
                SELECT id, city_name, airport_code
                FROM airports
                WHERE city_name LIKE ? COLLATE NOCASE
                   OR airport_code LIKE ? COLLATE NOCASE
            """
            params = [f"%{search}%", f"%{search}%"]

            # Also allow searching by exact airport ID.
            if search.isdigit():
                query += " OR id = ?"
                params.append(int(search))

            count_query = f"""
                SELECT COUNT(*) FROM airports
                WHERE city_name LIKE ? COLLATE NOCASE
                   OR airport_code LIKE ? COLLATE NOCASE
                   {"OR id = ?" if search.isdigit() else ""}
            """

            total = connection.execute(
                count_query, params
            ).fetchone()[0]

            airports = connection.execute(
                query + """
                    ORDER BY city_name ASC
                    LIMIT ? OFFSET ?
                """,
                params + [per_page, offset]
            ).fetchall()

        else:
            total = connection.execute("""
                SELECT COUNT(*) FROM airports
            """).fetchone()[0]

            airports = connection.execute("""
                SELECT id, city_name, airport_code
                FROM airports
                ORDER BY city_name ASC
                LIMIT ? OFFSET ?
            """, (per_page, offset)).fetchall()

        return {
            "airports": [dict(a) for a in airports],
            "total": total,
            "page": page,
            "per_page": per_page,
            "total_pages": (total + per_page - 1) // per_page
        }

def create_airport(city_name, airport_code):
    """
    Create a new airport in the database.

    Returns:
        bool: True if successful, False if the airport already exists.
    """

    try:
        with get_db_connection() as connection:

            connection.execute("""
                INSERT INTO airports (city_name, airport_code)
                VALUES (?, ?)
            """, (city_name.strip(), airport_code.strip().upper()))

            connection.commit()
            return True

    except sqlite3.IntegrityError:
        return False


# ============================================================
# AIRWAYS
# ============================================================

def get_all_airways():
    """
    Retrieve all airways from the database.

    Returns:
        list: List of airway dictionaries.
    """

    with get_db_connection() as connection:

        airways = connection.execute("""
            SELECT id, origin_id, destination_id, airway_id
            FROM airways
            ORDER BY id ASC
        """).fetchall()

        return [dict(airway) for airway in airways]

def get_airway_by_id(airway_id):
    """
    Retrieve an airway using its database ID.

    Args:
        airway_id (int): Unique airway identifier.

    Returns:
        dict | None: airway information or None if not found.
    """

    with get_db_connection() as connection:

        airport = connection.execute("""
            SELECT id, origin_id, destination_id, airway_id
            FROM airways
            WHERE id = ?
        """, (airway_id,)).fetchone()

        return dict(airport) if airport else None

def get_airways_by_destination(destination_id):
    """
    Retrieve all airways leading to a specific airport.

    Args:
        destination_id (int): Destination airport ID.

    Returns:
        list: Matching airways.
    """

    with get_db_connection() as connection:

        airways = connection.execute("""
            SELECT id, origin_id, destination_id, airway_id
            FROM airways
            WHERE destination_id = ?
        """, (destination_id,)).fetchall()

        return [dict(airway) for airway in airways]

def get_airways_by_origin(origin_id):
    """
    Retrieve all airways departing from a specific airport.

    Args:
        origin_id (int): Origin airport ID.

    Returns:
        list: Matching airways.
    """

    with get_db_connection() as connection:

        airways = connection.execute("""
            SELECT id, origin_id, destination_id, airway_id
            FROM airways
            WHERE origin_id = ?
        """, (origin_id,)).fetchall()

        return [dict(airway) for airway in airways]

def get_airway_by_route(origin_id, destination_id):
    """
    Retrieve an airway using both origin and destination IDs.

    Returns:
        dict | None: Airway information or None if not found.
    """

    with get_db_connection() as connection:

        airway = connection.execute("""
            SELECT id, origin_id, destination_id, airway_id
            FROM airways
            WHERE origin_id = ?
            AND destination_id = ?
            LIMIT 1
        """, (origin_id, destination_id)).fetchone()

        return dict(airway) if airway else None

def create_airway(origin_id, destination_id, airway_id):
    """
    Create a new airway between two airports.

    Returns:
        bool: True if successful, False if invalid or duplicate.
    """

    try:
        with get_db_connection() as connection:

            connection.execute("""
                INSERT INTO airways (origin_id, destination_id, airway_id)
                VALUES (?, ?, ?)
            """, (origin_id, destination_id, airway_id))

            connection.commit()
            return True

    except sqlite3.IntegrityError:
        return False

def airway_route_exists(origin_id, destination_id):
    """Check whether an airway already exists between two airports."""

    with get_db_connection() as connection:
        airway = connection.execute("""
            SELECT id
            FROM airways
            WHERE origin_id = ? AND destination_id = ?
        """, (origin_id, destination_id)).fetchone()

        return airway is not None

def get_airways_page(search="", limit=50, offset=0):
    """
    Retrieve a paginated list of airways.

    Search supports:
        - Origin city name
        - Origin airport code
        - Destination city name
        - Destination airport code
        - Airway ID
    """

    search = f"%{search.strip()}%"

    with get_db_connection() as connection:

        airways = connection.execute("""
            SELECT
                a.id,
                a.airway_id,

                origin.city_name AS origin_name,
                origin.airport_code AS origin_code,

                destination.city_name AS destination_name,
                destination.airport_code AS destination_code

            FROM airways a

            JOIN airports origin
                ON a.origin_id = origin.id

            JOIN airports destination
                ON a.destination_id = destination.id

            WHERE
                origin.city_name LIKE ?
                OR origin.airport_code LIKE ?
                OR destination.city_name LIKE ?
                OR destination.airport_code LIKE ?
                OR a.airway_id LIKE ?

            ORDER BY a.id ASC

            LIMIT ? OFFSET ?
        """, (
            search, search, search, search, search,
            limit, offset
        )).fetchall()

        return [dict(airway) for airway in airways]

def count_airways(search=""):
    """Count all airways matching the search."""

    search = f"%{search.strip()}%"

    with get_db_connection() as connection:

        result = connection.execute("""
            SELECT COUNT(*) AS total

            FROM airways a

            JOIN airports origin
                ON a.origin_id = origin.id

            JOIN airports destination
                ON a.destination_id = destination.id

            WHERE
                origin.city_name LIKE ?
                OR origin.airport_code LIKE ?
                OR destination.city_name LIKE ?
                OR destination.airport_code LIKE ?
                OR a.airway_id LIKE ?
        """, (
            search, search, search, search, search
        )).fetchone()

        return result["total"]

def delete_airway(airway_db_id):
    """Delete an airway using its database ID."""

    with get_db_connection() as connection:

        cursor = connection.execute("""
            DELETE FROM airways
            WHERE id = ?
        """, (airway_db_id,))

        connection.commit()

        return cursor.rowcount > 0

# ============================================================
# FLIGHTS
# ============================================================

def get_available_flights(origin_id, destination_id, day):
    """
    Retrieve available flights for a specific route and day.

    Args:
        origin_id (int): Origin airport database ID.
        destination_id (int): Destination airport database ID.
        day (str): Requested date (YYYY-MM-DD).

    Returns:
        list[dict]: Matching available flights.
    """

    with get_db_connection() as connection:

        flights = connection.execute("""
            SELECT
                f.id,
                f.airway_id,
                f.airway_code,
                f.departure_time,
                f.arrival_time,
                f.total_seats,
                f.available_seats,

                a.origin_id,
                a.destination_id

            FROM flights f

            JOIN airways a
                ON f.airway_id = a.id

            WHERE a.origin_id = ?
            AND a.destination_id = ?
            AND DATE(f.departure_time) = ?
            AND f.available_seats > 0

            ORDER BY f.departure_time ASC
        """, (origin_id, destination_id, day)).fetchall()

        return [dict(flight) for flight in flights]

def create_flight(airway_id, departure_time, arrival_time, total_seats):
    """
    Create a new flight.

    airway_id must be the internal airways.id value.

    The airway code is retrieved from the database rather than
    being accepted from the submitted form.

    available_seats is initialized to total_seats.
    """

    from datetime import datetime

    # Validate the airway identifier.
    try:
        airway_id = int(airway_id)
    except (ValueError, TypeError):
        raise ValueError("Invalid airway identifier.")

    # Validate and normalize the departure and arrival datetimes.
    try:
        departure_dt = datetime.fromisoformat(str(departure_time))
        arrival_dt = datetime.fromisoformat(str(arrival_time))
    except (ValueError, TypeError):
        raise ValueError("Invalid departure or arrival date.")

    if arrival_dt <= departure_dt:
        raise ValueError("Arrival must be later than departure.")

    # Validate the total seat count.
    try:
        total_seats = int(total_seats)
    except (ValueError, TypeError):
        raise ValueError("Total seats must be a whole number.")

    if total_seats <= 0:
        raise ValueError("Total seats must be greater than zero.")

    # Normalize values before inserting into SQLite.
    departure_db = departure_dt.strftime("%Y-%m-%d %H:%M:%S")
    arrival_db = arrival_dt.strftime("%Y-%m-%d %H:%M:%S")

    conn = get_db_connection()

    try:
        cursor = conn.cursor()

        # Verify that the airway exists and retrieve its external code.
        cursor.execute("""
            SELECT id, airway_id
            FROM airways
            WHERE id = ?
        """, (airway_id,))

        airway = cursor.fetchone()

        if airway is None:
            raise ValueError("The selected airway does not exist.")

        # Create the flight.
        cursor.execute("""
            INSERT INTO flights (
                airway_id,
                airway_code,
                departure_time,
                arrival_time,
                total_seats,
                available_seats
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            airway["id"],
            airway["airway_id"],
            departure_db,
            arrival_db,
            total_seats,
            total_seats
        ))

        flight_id = cursor.lastrowid

        conn.commit()

        return flight_id

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()

def get_all_flights():
    """
    Retrieve all flights from the database.

    Returns:
        list[dict]: All flights with their route information.
    """

    with get_db_connection() as connection:

        flights = connection.execute("""
            SELECT
                f.id,
                f.airway_id,
                f.airway_code,
                f.departure_time,
                f.arrival_time,
                f.total_seats,
                f.available_seats,

                a.origin_id,
                a.destination_id,

                origin.city_name AS origin_city,
                origin.airport_code AS origin_code,

                destination.city_name AS destination_city,
                destination.airport_code AS destination_code

            FROM flights f

            JOIN airways a
                ON f.airway_id = a.id

            JOIN airports origin
                ON a.origin_id = origin.id

            JOIN airports destination
                ON a.destination_id = destination.id

            ORDER BY f.departure_time ASC
        """).fetchall()

        return [dict(flight) for flight in flights]

def get_admin_airways():
    """Return all airways with their origin/destination labels for admin filters."""
    with get_db_connection() as connection:
        rows = connection.execute("""
            SELECT
                a.id,
                a.airway_id,
                origin.city_name AS origin_city,
                origin.airport_code AS origin_code,
                destination.city_name AS destination_city,
                destination.airport_code AS destination_code
            FROM airways a
            JOIN airports origin ON origin.id = a.origin_id
            JOIN airports destination ON destination.id = a.destination_id
            ORDER BY origin.city_name ASC, destination.city_name ASC, a.airway_id ASC
        """).fetchall()

        return [dict(row) for row in rows]

def get_admin_flights_paginated(
    page=1,
    per_page=50,
    airway_id="",
    airway_code="",
    date_filter="",
    date_value=""
):
    """
    Return filtered admin flight rows and pagination metadata.

    airway_id is the internal airways.id selected by the dropdown.
    airway_code is matched case-insensitively as a partial airway-code search.
    date_filter supports 'after', 'before', and 'on', against departure_time.
    """
    page = max(1, int(page))
    per_page = min(50, max(1, int(per_page)))

    conditions = []
    params = []

    if airway_id not in ("", None):
        try:
            conditions.append("f.airway_id = ?")
            params.append(int(airway_id))
        except (TypeError, ValueError):
            # Invalid dropdown values should not broaden the result set.
            conditions.append("1 = 0")

    airway_code = (airway_code or "").strip().upper()
    if airway_code:
        conditions.append("UPPER(f.airway_code) LIKE ?")
        params.append(f"%{airway_code}%")

    if date_value and date_filter in ("after", "before", "on"):
        if date_filter == "after":
            conditions.append("DATE(f.departure_time) > DATE(?)")
        elif date_filter == "before":
            conditions.append("DATE(f.departure_time) < DATE(?)")
        else:
            conditions.append("DATE(f.departure_time) = DATE(?)")
        params.append(date_value)

    where_clause = "WHERE " + " AND ".join(conditions) if conditions else ""

    with get_db_connection() as connection:
        total = connection.execute(f"""
            SELECT COUNT(*)
            FROM flights f
            JOIN airways a ON a.id = f.airway_id
            JOIN airports origin ON origin.id = a.origin_id
            JOIN airports destination ON destination.id = a.destination_id
            {where_clause}
        """, params).fetchone()[0]

        total_pages = max(1, (total + per_page - 1) // per_page)
        page = min(page, total_pages)
        offset = (page - 1) * per_page

        rows = connection.execute(f"""
            SELECT
                f.id,
                f.airway_id,
                f.airway_code,
                f.departure_time,
                f.arrival_time,
                f.total_seats,
                f.available_seats,
                origin.city_name AS origin_city,
                origin.airport_code AS origin_code,
                destination.city_name AS destination_city,
                destination.airport_code AS destination_code
            FROM flights f
            JOIN airways a ON a.id = f.airway_id
            JOIN airports origin ON origin.id = a.origin_id
            JOIN airports destination ON destination.id = a.destination_id
            {where_clause}
            ORDER BY f.departure_time ASC, f.id ASC
            LIMIT ? OFFSET ?
        """, (*params, per_page, offset)).fetchall()

        return {
            "flights": [dict(row) for row in rows],
            "total": total,
            "page": page,
            "per_page": per_page,
            "total_pages": total_pages
        }

def delete_flight(flight_id):
    """
    Delete a flight by its database ID.

    The passengers.flight_id foreign key is ON DELETE CASCADE, so
    reservations for this flight are deleted automatically as well.
    Returns True if a flight row was deleted, otherwise False.
    """
    try:
        with get_db_connection() as connection:
            cursor = connection.execute(
                "DELETE FROM flights WHERE id = ?",
                (flight_id,)
            )
            connection.commit()
            return cursor.rowcount > 0
    except sqlite3.Error:
        return False

def get_airway_for_scheduling(airway_identifier):
    """
    Retrieve an airway and its origin/destination airport information
    using the external airway code.
    """

    conn = get_db_connection()

    try:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                a.id,
                a.origin_id,
                a.destination_id,
                a.airway_id,

                origin.city_name AS origin_city,
                origin.airport_code AS origin_code,

                destination.city_name AS destination_city,
                destination.airport_code AS destination_code

            FROM airways AS a

            JOIN airports AS origin
                ON a.origin_id = origin.id

            JOIN airports AS destination
                ON a.destination_id = destination.id

            WHERE a.airway_id = ? COLLATE NOCASE
        """, (airway_identifier,))

        return cursor.fetchone()

    finally:
        conn.close()
# ============================================================
# PASSENGER
# ============================================================
def get_reservation_by_code(reservation_code):
    """
    Retrieve a reservation and its flight details using its reservation code.

    Args:
        reservation_code (str): Unique reservation code.

    Returns:
        dict | None: Reservation and flight information, or None if not found.
    """

    with get_db_connection() as connection:

        reservation = connection.execute("""
            SELECT
                p.id AS reservation_id,
                p.passenger_id,
                p.flight_id,
                p.reservation_code,
                p.checked_in,

                f.airway_id,
                f.airway_code,
                f.departure_time,
                f.arrival_time,
                f.total_seats,
                f.available_seats,

                a.origin_id,
                a.destination_id,

                origin.city_name AS origin,
                destination.city_name AS destination

            FROM passengers p

            JOIN flights f
                ON p.flight_id = f.id

            JOIN airways a
                ON f.airway_id = a.id

            JOIN airports origin
                ON a.origin_id = origin.id

            JOIN airports destination
                ON a.destination_id = destination.id

            WHERE p.reservation_code = ?

            LIMIT 1
        """, (reservation_code,)).fetchone()

        return dict(reservation) if reservation else None

def get_flight_passengers(flight_id):
    """
    Retrieve all passengers booked on a specific flight.

    Args:
        flight_id (int): Flight database ID.

    Returns:
        list[dict]: Passenger and reservation information.
    """

    with get_db_connection() as connection:

        passengers = connection.execute("""
            SELECT
                p.id AS reservation_id,
                p.passenger_id,
                p.flight_id,
                p.reservation_code,

                u.*

            FROM passengers p

            JOIN users u
                ON p.passenger_id = u.id

            WHERE p.flight_id = ?

            ORDER BY p.id ASC
        """, (flight_id,)).fetchall()

        return [dict(passenger) for passenger in passengers]

def get_user_reservations(user_id):
    """
    Retrieve all reservations belonging to a user.

    Args:
        user_id (int): User database ID.

    Returns:
        list[dict]: User reservations with flight information.
    """

    with get_db_connection() as connection:

        reservations = connection.execute("""
            SELECT
                p.id AS reservation_id,
                p.passenger_id,
                p.flight_id,
                p.reservation_code,

                f.airway_id,
                f.airway_code,
                f.departure_time,
                f.arrival_time,
                f.total_seats,
                f.available_seats

            FROM passengers p

            JOIN flights f
                ON p.flight_id = f.id

            WHERE p.passenger_id = ?

            ORDER BY f.departure_time ASC
        """, (user_id,)).fetchall()

        return [dict(reservation) for reservation in reservations]

def add_passenger(passenger_id, flight_id):
    """
    Book a flight for a user.

    Returns:
        dict: Booking result containing success, message and reservation.
    """

    try:
        with get_db_connection() as connection:

            # Check if user exists.
            user = connection.execute("""
                SELECT id
                FROM users
                WHERE id = ?
            """, (passenger_id,)).fetchone()

            if not user:
                return {
                    "success": False,
                    "message": "User does not exist",
                    "reservation": None
                }

            # Generate reservation code.
            reservation_code = generate_reservation_code()

            # Atomically reserve one seat.
            cursor = connection.execute("""
                UPDATE flights
                SET available_seats = available_seats - 1
                WHERE id = ?
                AND available_seats > 0
            """, (flight_id,))

            if cursor.rowcount == 0:

                flight = connection.execute("""
                    SELECT id
                    FROM flights
                    WHERE id = ?
                """, (flight_id,)).fetchone()

                message = (
                    "Flight does not exist"
                    if not flight
                    else "No available seats on this flight"
                )

                return {
                    "success": False,
                    "message": message,
                    "reservation": None
                }

            # Insert reservation.
            cursor = connection.execute("""
                INSERT INTO passengers (
                    passenger_id,
                    flight_id,
                    reservation_code
                )
                VALUES (?, ?, ?)
            """, (
                passenger_id,
                flight_id,
                reservation_code
            ))

            connection.commit()

            return {
                "success": True,
                "message": "Flight booked successfully",
                "reservation": {
                    "id": cursor.lastrowid,
                    "passenger_id": passenger_id,
                    "flight_id": flight_id,
                    "reservation_code": reservation_code
                }
            }

    except Exception as e:
        print(f"Error booking flight: {e}")

        return {
            "success": False,
            "message": "An unexpected error occurred while booking the flight",
            "reservation": None
        }

def get_passenger_flights(user_id):
    """
    Retrieve all flights reserved by a specific user.

    Args:
        user_id (int): ID of the user.

    Returns:
        list[dict]: List of reserved flights.
    """

    with get_db_connection() as connection:

        flights = connection.execute("""
            SELECT
                p.id AS reservation_id,
                p.passenger_id,
                p.flight_id,
                p.reservation_code,
                p.checked_in,

                f.airway_id,
                f.airway_code,
                f.departure_time,
                f.arrival_time,
                f.total_seats,
                f.available_seats,

                a.origin_id,
                a.destination_id,

                origin.city_name AS origin,
                destination.city_name AS destination

            FROM passengers p

            JOIN flights f
                ON p.flight_id = f.id

            JOIN airways a
                ON f.airway_id = a.id

            JOIN airports origin
                ON a.origin_id = origin.id

            JOIN airports destination
                ON a.destination_id = destination.id

            WHERE p.passenger_id = ?

            ORDER BY f.departure_time DESC
        """, (user_id,)).fetchall()

        return [dict(flight) for flight in flights]

def check_in_passenger(reservation_code):
    with get_db_connection() as connection:
        result = connection.execute("""
            UPDATE passengers
            SET checked_in = 1
            WHERE reservation_code = ?
        """, (reservation_code,))

        return result.rowcount > 0
