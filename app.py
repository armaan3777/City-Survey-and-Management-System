# Program Name: City Survey and Management System - Flask Application
# Program Name: City Survey PDF and CSV Report Generation
# Program Name: City Survey - Password Reset Email

import smtplib
import ssl
import secrets
import hashlib

# Program Name: Civic Issue Photo Upload Imports

import os
import uuid
from werkzeug.utils import secure_filename

from email.message import EmailMessage
from datetime import timedelta
import os
import csv
import mysql.connector

from io import BytesIO, StringIO
from datetime import datetime

from flask import send_file

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

import os
import csv
from io import StringIO
import mysql.connector

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash, session, Response
)

from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

import os
import mysql.connector

# Program Name: Flask Application Imports

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash, session, send_file
)
from flask_wtf.csrf import CSRFProtect

import csv
import io

from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash

# Load environment variables
load_dotenv()

app = Flask(__name__)
# Program Name: City Survey and Management System - Flask Application
# Program Name: City Survey PDF and CSV Report Generation
# Program Name: City Survey - Password Reset Email
# Program Name: Civic Issue Photo Upload Configuration

CIVIC_UPLOAD_FOLDER = os.path.join(
    app.root_path,
    "static",
    "uploads",
    "civic_issues"
)

ALLOWED_CIVIC_EXTENSIONS = {
    "jpg",
    "jpeg",
    "png",
    "webp"
}

app.config["CIVIC_UPLOAD_FOLDER"] = CIVIC_UPLOAD_FOLDER

# Maximum uploaded file size: 5 MB
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

# Program Name: Civic Issue Photo Validation

def allowed_civic_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_CIVIC_EXTENSIONS
    )

import smtplib
import ssl
import secrets
import hashlib

# Program Name: Civic Issue Photo Upload Imports

import os
import uuid
from werkzeug.utils import secure_filename

from email.message import EmailMessage
from datetime import timedelta
import os
import csv
import mysql.connector

from io import BytesIO, StringIO
from datetime import datetime

from flask import send_file

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)

import os
import csv
from io import StringIO
import mysql.connector

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash, session, Response
)

from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps

import os
import mysql.connector

# Program Name: Flask Application Imports

from flask import (
    Flask, render_template, request,
    redirect, url_for, flash, session, send_file
)
from flask_wtf.csrf import CSRFProtect

import csv
import io

from dotenv import load_dotenv
from werkzeug.security import generate_password_hash, check_password_hash

# Load environment variables
load_dotenv()

app = Flask(__name__)
# Program Name: Civic Issue Photo Upload Configuration

CIVIC_UPLOAD_FOLDER = os.path.join(
    app.root_path,
    "static",
    "uploads",
    "civic_issues"
)

ALLOWED_CIVIC_EXTENSIONS = {
    "jpg",
    "jpeg",
    "png",
    "webp"
}

app.config["CIVIC_UPLOAD_FOLDER"] = CIVIC_UPLOAD_FOLDER

# Maximum uploaded file size: 5 MB
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

# Program Name: Prevent Browser Cache After Logout

@app.after_request
def prevent_cache(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response

# Flask session security key
app.secret_key = os.getenv("SECRET_KEY")

if not app.secret_key:
    raise RuntimeError("SECRET_KEY is not configured.")

# Enable CSRF protection for all forms
csrf = CSRFProtect(app)


# MySQL database connection function
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        port=int(os.getenv("DB_PORT", 3306))
    )

# Program Name: Reusable City Survey PDF Generator

def generate_pdf_report(report_title, headers, records, filename):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=landscape(A4),
        rightMargin=35,
        leftMargin=35,
        topMargin=35,
        bottomMargin=35
    )

    styles = getSampleStyleSheet()
    elements = []

    elements.append(
        Paragraph(
            "CITY SURVEY AND MANAGEMENT SYSTEM",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 15))

    elements.append(
        Paragraph(report_title, styles["Heading2"])
    )

    elements.append(Spacer(1, 10))

    elements.append(
        Paragraph(
            "Generated on: " + datetime.now().strftime("%d-%m-%Y %I:%M %p"),
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 20))

    table_data = [headers]

    for record in records:
        table_data.append([str(value) if value is not None else "-" for value in record])

    report_table = Table(table_data, repeatRows=1)

    report_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0d6efd")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("ALIGN", (0, 0), (-1, -1), "LEFT"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 7),
    ]))

    elements.append(report_table)
    elements.append(Spacer(1, 15))

    elements.append(
        Paragraph(
            "<i>Note: This report contains demonstration data for Pune. "
            "It is not an official Pune Municipal Corporation report.</i>",
            styles["Normal"]
        )
    )

    document.build(elements)

    buffer.seek(0)

    return send_file(
        buffer,
        as_attachment=True,
        download_name=filename,
        mimetype="application/pdf"
    )

# Program Name: Reusable City Survey CSV Generator

def generate_csv_report(report_title, headers, records, filename):

    output = StringIO()
    writer = csv.writer(output)

    # Add report information
    writer.writerow(["CITY SURVEY AND MANAGEMENT SYSTEM"])
    writer.writerow([report_title])
    writer.writerow(["Generated on:", datetime.now().strftime("%d-%m-%Y %I:%M %p")])
    writer.writerow([])

    # Add column headings
    writer.writerow(headers)

    # Add records
    for record in records:
        writer.writerow([
            value if value is not None else "-"
            for value in record
        ])

    # Convert CSV text into downloadable bytes
    csv_data = BytesIO(output.getvalue().encode("utf-8-sig"))
    csv_data.seek(0)

    return send_file(
        csv_data,
        as_attachment=True,
        download_name=filename,
        mimetype="text/csv"
    )
    
# Program Name: Admin Access Control Decorator

from functools import wraps

def admin_required(function):

    @wraps(function)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:
            flash("Please log in first.", "warning")
            return redirect(url_for("login"))

        if session.get("role") != "admin":
            flash("Access denied. Admin permission required.", "danger")
            return redirect(url_for("dashboard"))

        return function(*args, **kwargs)

    return wrapper



# Homepage route
@app.route("/")
def home():
    return render_template("index.html")


# Program Name: User Registration with Welcome Email Notification

@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        full_name = request.form.get("full_name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not full_name or not email or not password:
            flash("Please fill in all fields.", "danger")
            return redirect(url_for("register"))

        if len(password) < 8:
            flash("Password must contain at least 8 characters.", "danger")
            return redirect(url_for("register"))

        hashed_password = generate_password_hash(password)

        connection = None
        cursor = None

        try:
            connection = get_db_connection()
            cursor = connection.cursor()

            query = """
                INSERT INTO users (full_name, email, password, role)
                VALUES (%s, %s, %s, %s)
            """

            cursor.execute(
                query,
                (full_name, email, hashed_password, "citizen")
            )

            connection.commit()

            # Send welcome email
            try:

                welcome_body = f"""
Hello {full_name},

Welcome to the City Survey and Management System!

Your citizen account has been registered successfully.

You can now log in to the portal and use its services,
including submitting civic issues and tracking complaints.

Thank you for joining us.

Regards,
City Survey and Management System
"""

                send_email(
                    email,
                    "Welcome to City Survey Portal",
                    welcome_body
                )

                print("Welcome email sent successfully to:", email)

                flash(
                    "Registration successful! A welcome email has been sent.",
                    "success"
                )

            except Exception as email_error:

                print("Welcome Email Error:", email_error)

                flash(
                    "Registration successful, but the welcome email could not be sent.",
                    "warning"
                )

            return redirect(url_for("login"))

        except mysql.connector.IntegrityError:

            flash("This email is already registered.", "danger")

        except mysql.connector.Error as error:

            print("Registration error:", error)
            flash("Database error. Please try again.", "danger")

        finally:

            if cursor:
                cursor.close()

            if connection and connection.is_connected():
                connection.close()

    return render_template("register.html")



# Login route
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        connection = None
        cursor = None

        try:
            connection = get_db_connection()
            cursor = connection.cursor(dictionary=True)

            query = """
                SELECT user_id, full_name, email, password, role
                FROM users
                WHERE email = %s
            """

            cursor.execute(query, (email,))
            user = cursor.fetchone()

            if user and check_password_hash(user["password"], password):

                session.clear()
                session["user_id"] = user["user_id"]
                session["full_name"] = user["full_name"]
                session["role"] = user["role"]

                flash("Login successful!", "success")
                return redirect(url_for("dashboard"))

            flash("Invalid email or password.", "danger")

        except mysql.connector.Error as error:
            print("Login error:", error)
            flash("Unable to connect to the database.", "danger")

        finally:
            if cursor:
                cursor.close()
            if connection and connection.is_connected():
                connection.close()

    return render_template("login.html")

# Program Name: City Survey - Forgot Password

@app.route("/forgot-password", methods=["GET", "POST"])
def forgot_password():

    if request.method == "POST":

        email = request.form.get("email", "").strip().lower()

        connection = None
        cursor = None

        try:
            connection = get_db_connection()
            cursor = connection.cursor(dictionary=True)

            cursor.execute(
                "SELECT user_id, email FROM users WHERE email = %s",
                (email,)
            )

            user = cursor.fetchone()

            # Always show the same message to avoid revealing registered emails.
            if user:

                # Generate a secure random token.
                reset_token = secrets.token_urlsafe(32)

                # Store only the SHA-256 hash of the token.
                token_hash = hashlib.sha256(
                    reset_token.encode()
                ).hexdigest()

                expires_at = datetime.now() + timedelta(minutes=15)

                cursor.execute("""
                    UPDATE password_resets
                    SET used_at = NOW()
                    WHERE user_id = %s AND used_at IS NULL
                """, (user["user_id"],))

                cursor.execute("""
                    INSERT INTO password_resets
                    (user_id, token_hash, expires_at)
                    VALUES (%s, %s, %s)
                """, (user["user_id"], token_hash, expires_at))

                connection.commit()

                reset_url = url_for(
                    "reset_password",
                    token=reset_token,
                    _external=True
                )

                send_password_reset_email(user["email"], reset_url)

            flash(
                "If an account exists with that email, a password reset link has been sent.",
                "info"
            )

            return redirect(url_for("login"))

        except Exception as error:
            if connection and connection.is_connected():
                connection.rollback()

            print("Forgot Password Error:", error)

            flash("Unable to process your request. Please try again later.", "danger")

        finally:
            if cursor:
                cursor.close()

            if connection and connection.is_connected():
                connection.close()

    return render_template("forgot_password.html")

# Program Name: City Survey - Reset Password

@app.route("/reset-password/<token>", methods=["GET", "POST"])
def reset_password(token):

    token_hash = hashlib.sha256(token.encode()).hexdigest()

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Validate reset token
        cursor.execute("""
            SELECT reset_id, user_id
            FROM password_resets
            WHERE token_hash = %s
              AND expires_at > NOW()
              AND used_at IS NULL
        """, (token_hash,))

        reset_record = cursor.fetchone()

        if not reset_record:
            flash("This reset link is invalid or has expired.", "danger")
            return redirect(url_for("forgot_password"))

        if request.method == "POST":

            new_password = request.form.get("new_password", "")
            confirm_password = request.form.get("confirm_password", "")

            # Validate password
            if len(new_password) < 8:
                flash("Password must contain at least 8 characters.", "danger")
                return render_template("reset_password.html", token=token)

            if new_password != confirm_password:
                flash("Passwords do not match.", "danger")
                return render_template("reset_password.html", token=token)

            # Securely hash the new password
            password_hash = generate_password_hash(new_password)

            # Update user password
            cursor.execute("""
                UPDATE users
                SET password = %s
                WHERE user_id = %s
            """, (password_hash, reset_record["user_id"]))

            # Mark this token as used
            cursor.execute("""
                UPDATE password_resets
                SET used_at = NOW()
                WHERE reset_id = %s
            """, (reset_record["reset_id"],))

            # Invalidate all other reset tokens for this user
            cursor.execute("""
                UPDATE password_resets
                SET used_at = NOW()
                WHERE user_id = %s
                  AND used_at IS NULL
            """, (reset_record["user_id"],))

            connection.commit()

            flash("Password reset successfully! Please log in.", "success")
            return redirect(url_for("login"))

        return render_template("reset_password.html", token=token)

    except Exception as error:
        if connection and connection.is_connected():
            connection.rollback()

        print("Reset Password Error:", error)
        flash("Unable to reset password. Please try again.", "danger")
        return redirect(url_for("forgot_password"))

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()



# Program Name: Role-Based Dashboard Routes

# Main dashboard - redirects users according to their role
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("login"))

    if session.get("role") == "admin":
        return redirect(url_for("admin_dashboard"))

    return redirect(url_for("citizen_dashboard"))


# Program Name: Admin Profile Management

@app.route("/admin/profile", methods=["GET", "POST"])
@admin_required
def admin_profile():

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT user_id, full_name, email
            FROM users
            WHERE user_id = %s AND role = 'admin'
        """, (session["user_id"],))

        admin = cursor.fetchone()

        if not admin:
            session.clear()
            flash("Admin account not found. Please log in again.", "danger")
            return redirect(url_for("login"))

        if request.method == "POST":

            full_name = request.form.get("full_name", "").strip()
            email = request.form.get("email", "").strip().lower()
            current_password = request.form.get("current_password", "")

            if not full_name or not email or not current_password:
                flash("Please fill in all required fields.", "danger")
                return redirect(url_for("admin_profile"))

            if len(full_name) > 100 or len(email) > 255:
                flash("Name or email exceeds the allowed length.", "danger")
                return redirect(url_for("admin_profile"))

            cursor.execute("""
                SELECT password
                FROM users
                WHERE user_id = %s AND role = 'admin'
            """, (session["user_id"],))

            password_record = cursor.fetchone()

            if not password_record or not check_password_hash(
                password_record["password"], current_password
            ):
                flash("Current password is incorrect.", "danger")
                return redirect(url_for("admin_profile"))

            cursor.execute("""
                SELECT user_id
                FROM users
                WHERE email = %s AND user_id != %s
            """, (email, session["user_id"]))

            if cursor.fetchone():
                flash("This email is already registered.", "danger")
                return redirect(url_for("admin_profile"))

            cursor.execute("""
                UPDATE users
                SET full_name = %s, email = %s
                WHERE user_id = %s AND role = 'admin'
            """, (full_name, email, session["user_id"]))

            connection.commit()

            session["full_name"] = full_name

            flash("Admin profile updated successfully!", "success")
            return redirect(url_for("admin_profile"))

        return render_template("admin_profile.html", admin=admin)

    except Exception as error:
        if connection and connection.is_connected():
            connection.rollback()

        print("Admin Profile Error:", error)
        flash("Unable to update admin profile. Please try again.", "danger")
        return redirect(url_for("admin_dashboard"))

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# Program Name: Admin Password Change

@app.route("/admin/profile/change-password", methods=["POST"])
@admin_required
def admin_change_password():

    connection = None
    cursor = None

    try:
        current_password = request.form.get("current_password", "")
        new_password = request.form.get("new_password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not current_password or not new_password or not confirm_password:
            flash("Please fill in all password fields.", "danger")
            return redirect(url_for("admin_profile"))

        if len(new_password) < 8:
            flash("New password must contain at least 8 characters.", "danger")
            return redirect(url_for("admin_profile"))

        if new_password != confirm_password:
            flash("New passwords do not match.", "danger")
            return redirect(url_for("admin_profile"))

        if current_password == new_password:
            flash("New password must be different from the current password.", "danger")
            return redirect(url_for("admin_profile"))

        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT password
            FROM users
            WHERE user_id = %s AND role = 'admin'
        """, (session["user_id"],))

        admin = cursor.fetchone()

        if not admin or not check_password_hash(
            admin["password"], current_password
        ):
            flash("Current password is incorrect.", "danger")
            return redirect(url_for("admin_profile"))

        new_password_hash = generate_password_hash(new_password)

        cursor.execute("""
            UPDATE users
            SET password = %s
            WHERE user_id = %s AND role = 'admin'
        """, (new_password_hash, session["user_id"]))

        connection.commit()

        flash("Admin password changed successfully!", "success")
        return redirect(url_for("admin_profile"))

    except Exception as error:
        if connection and connection.is_connected():
            connection.rollback()

        print("Admin Password Change Error:", error)
        flash("Unable to change password. Please try again.", "danger")
        return redirect(url_for("admin_profile"))

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# Program Name: Admin Manage Users Module

@app.route("/admin/manage-users")
@admin_required
def manage_users():

    connection = None
    cursor = None

    search_query = request.args.get("search", "").strip()

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT
                user_id,
                full_name,
                email,
                role,
                created_at
            FROM users
            WHERE role = 'citizen'
        """

        params = []

        if search_query:
            query += """
                AND (
                    full_name LIKE %s
                    OR email LIKE %s
                )
            """

            search_value = f"%{search_query}%"
            params.extend([search_value, search_value])

        query += " ORDER BY created_at DESC"

        cursor.execute(query, tuple(params))
        users = cursor.fetchall()

        return render_template(
            "manage_users.html",
            users=users,
            search_query=search_query
        )

    except Exception as error:
        print("Manage Users Error:", error)

        flash("Unable to load registered users.", "danger")
        return redirect(url_for("admin_dashboard"))

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# Program Name: Admin View Citizen Details and User Activity

@app.route("/admin/user/<int:user_id>")
@admin_required
def view_user_details(user_id):

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Fetch Citizen Details

        cursor.execute("""
            SELECT
                user_id,
                full_name,
                email,
                role,
                created_at
            FROM users
            WHERE user_id = %s
              AND role = 'citizen'
        """, (user_id,))

        user = cursor.fetchone()

        if not user:
            flash("Citizen account not found.", "warning")
            return redirect(url_for("manage_users"))

        # Fetch Feedback Statistics

        cursor.execute("""
            SELECT
                COUNT(*) AS total_feedback,

                SUM(CASE
                    WHEN status = 'Pending' THEN 1
                    ELSE 0
                END) AS pending_feedback,

                SUM(CASE
                    WHEN status = 'In Progress' THEN 1
                    ELSE 0
                END) AS in_progress_feedback,

                SUM(CASE
                    WHEN status = 'Resolved' THEN 1
                    ELSE 0
                END) AS resolved_feedback

            FROM citizen_feedback
            WHERE user_id = %s
        """, (user_id,))

        activity = cursor.fetchone()

        # Fetch Recent Feedback History

        cursor.execute("""
            SELECT
                feedback_id,
                subject,
                category,
                status,
                created_at
            FROM citizen_feedback
            WHERE user_id = %s
            ORDER BY created_at DESC
            LIMIT 5
        """, (user_id,))

        recent_feedback = cursor.fetchall()

        return render_template(
            "user_details.html",
            user=user,
            activity=activity,
            recent_feedback=recent_feedback
        )

    except Exception as error:
        print("View User Details Error:", error)
        flash("Unable to load citizen details.", "danger")
        return redirect(url_for("manage_users"))

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# Program Name: Admin Edit Citizen Account

@app.route("/admin/user/<int:user_id>/edit", methods=["GET", "POST"])
@admin_required
def edit_user(user_id):

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Fetch Citizen Account

        cursor.execute("""
            SELECT user_id, full_name, email
            FROM users
            WHERE user_id = %s
              AND role = 'citizen'
        """, (user_id,))

        user = cursor.fetchone()

        if not user:
            flash("Citizen account not found.", "warning")
            return redirect(url_for("manage_users"))

        if request.method == "POST":

            full_name = request.form.get("full_name", "").strip()
            email = request.form.get("email", "").strip().lower()

            if not full_name or not email:
                flash("Name and email address are required.", "warning")
                return render_template("edit_user.html", user=user)

            # Check Duplicate Email

            cursor.execute("""
                SELECT user_id
                FROM users
                WHERE email = %s
                  AND user_id != %s
            """, (email, user_id))

            existing_user = cursor.fetchone()

            if existing_user:
                flash("This email address is already registered.", "danger")
                user["full_name"] = full_name
                user["email"] = email
                return render_template("edit_user.html", user=user)

            # Update Citizen Account

            cursor.execute("""
                UPDATE users
                SET full_name = %s,
                    email = %s
                WHERE user_id = %s
                  AND role = 'citizen'
            """, (full_name, email, user_id))

            connection.commit()

            flash("Citizen details updated successfully.", "success")

            return redirect(
                url_for("view_user_details", user_id=user_id)
            )

        return render_template("edit_user.html", user=user)

    except Exception as error:
        if connection:
            connection.rollback()

        print("Edit User Error:", error)
        flash("Unable to update citizen details.", "danger")
        return redirect(url_for("manage_users"))

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# Program Name: Admin Delete Citizen Account

@app.route("/admin/user/<int:user_id>/delete", methods=["POST"])
@admin_required
def delete_user(user_id):

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Verify Citizen Account

        cursor.execute("""
            SELECT user_id, full_name
            FROM users
            WHERE user_id = %s
              AND role = 'citizen'
        """, (user_id,))

        user = cursor.fetchone()

        if not user:
            flash("Citizen account not found.", "warning")
            return redirect(url_for("manage_users"))

        # Check Existing Feedback Records

        cursor.execute("""
            SELECT COUNT(*) AS total_feedback
            FROM citizen_feedback
            WHERE user_id = %s
        """, (user_id,))

        feedback_count = cursor.fetchone()["total_feedback"]

        if feedback_count > 0:
            flash(
                "Cannot delete this citizen because feedback records are linked to this account.",
                "warning"
            )
            return redirect(
                url_for("view_user_details", user_id=user_id)
            )

        # Delete Citizen Account

        cursor.execute("""
            DELETE FROM users
            WHERE user_id = %s
              AND role = 'citizen'
        """, (user_id,))

        connection.commit()

        flash(
            "Citizen account deleted successfully.",
            "success"
        )

        return redirect(url_for("manage_users"))

    except Exception as error:

        if connection:
            connection.rollback()

        print("Delete User Error:", error)

        flash(
            "Unable to delete citizen account.",
            "danger"
        )

        return redirect(url_for("manage_users"))

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# Program Name: City Survey - Admin Dashboard Statistics

@app.route("/admin/dashboard")
@admin_required
def admin_dashboard():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        # Count total registered users
        cursor.execute("SELECT COUNT(*) AS total FROM users")
        total_users = cursor.fetchone()["total"]

        # Count total wards
        cursor.execute("SELECT COUNT(*) AS total FROM wards")
        total_wards = cursor.fetchone()["total"]

        # Count total localities
        cursor.execute("SELECT COUNT(*) AS total FROM localities")
        total_localities = cursor.fetchone()["total"]

        # Count population survey records
        cursor.execute("SELECT COUNT(*) AS total FROM population_surveys")
        total_surveys = cursor.fetchone()["total"]

        # Count public facilities
        cursor.execute("SELECT COUNT(*) AS total FROM public_facilities")
        total_facilities = cursor.fetchone()["total"]

        # Count infrastructure survey records
        cursor.execute("SELECT COUNT(*) AS total FROM infrastructure_surveys")
        total_infrastructure_surveys = cursor.fetchone()["total"]

        # Count total citizen feedback
        cursor.execute("SELECT COUNT(*) AS total FROM citizen_feedback")
        total_feedback = cursor.fetchone()["total"]

        # Count pending complaints
        cursor.execute("""
            SELECT COUNT(*) AS total
            FROM citizen_feedback
            WHERE status = 'Pending'
        """)
        pending_feedback = cursor.fetchone()["total"]

        # Program Name: Additional Admin Dashboard Statistics

        # Count resolved complaints
        cursor.execute("""
            SELECT COUNT(*) AS total
            FROM citizen_feedback
            WHERE status = 'Resolved'
        """)
        resolved_feedback = cursor.fetchone()["total"]

        # Count in-progress complaints
        cursor.execute("""
            SELECT COUNT(*) AS total
            FROM citizen_feedback
            WHERE status = 'In Progress'
        """)
        in_progress_feedback = cursor.fetchone()["total"]

        # Count infrastructure categories
        cursor.execute("""
            SELECT COUNT(DISTINCT category) AS total
            FROM infrastructure_surveys
        """)
        total_infrastructure_categories = cursor.fetchone()["total"]

        # Calculate average infrastructure condition rating
        cursor.execute("""
            SELECT ROUND(AVG(condition_rating), 2) AS average
            FROM infrastructure_surveys
        """)
        average_infrastructure_rating = cursor.fetchone()["average"] or 0

                # Program Name: Fetch Population Surveys by Locality
        cursor.execute("""
            SELECT
                l.locality_name,
                COUNT(p.survey_id) AS total
            FROM localities l
            LEFT JOIN population_surveys p
                ON l.locality_id = p.locality_id
            GROUP BY l.locality_id, l.locality_name
            ORDER BY l.locality_name
        """)

        population_by_locality = cursor.fetchall()
        
        # Program Name: Fetch Infrastructure Condition Analytics

        cursor.execute("""
        SELECT
        category,
        ROUND(AVG(condition_rating), 2) AS average_rating
        FROM infrastructure_surveys
        GROUP BY category
        ORDER BY category
        """)

        infrastructure_by_category = cursor.fetchall()

        # Program Name: Fetch Citizen Feedback Status Analytics

        cursor.execute("""
        SELECT 'Pending' AS status, COUNT(*) AS total
        FROM citizen_feedback
        WHERE status = 'Pending'

        UNION ALL

        SELECT 'In Progress' AS status, COUNT(*) AS total
        FROM citizen_feedback
        WHERE status = 'In Progress'

        UNION ALL

        SELECT 'Resolved' AS status, COUNT(*) AS total
        FROM citizen_feedback
        WHERE status = 'Resolved'
        """)

        feedback_by_status = cursor.fetchall()

        return render_template(
            "admin_dashboard.html",
            full_name=session["full_name"],
            role=session["role"],
            total_users=total_users,
            total_wards=total_wards,
            total_localities=total_localities,
            total_surveys=total_surveys,
            total_facilities=total_facilities,
            total_infrastructure_surveys=total_infrastructure_surveys,
            total_feedback=total_feedback,
            pending_feedback=pending_feedback,
            population_by_locality=population_by_locality,
            infrastructure_by_category=infrastructure_by_category,
            feedback_by_status=feedback_by_status,
            resolved_feedback=resolved_feedback,
            in_progress_feedback=in_progress_feedback,
            total_infrastructure_categories=total_infrastructure_categories,
            average_infrastructure_rating=average_infrastructure_rating,
        )

    finally:
        cursor.close()
        connection.close()


# Program Name: City Survey - Add and View Ward Management

@app.route("/admin/wards", methods=["GET", "POST"])
@admin_required
def manage_wards():

    connection = None
    cursor = None

    # Handle Add Ward form submission
    if request.method == "POST":

        ward_number = request.form.get("ward_number", "").strip()
        ward_name = request.form.get("ward_name", "").strip()

        if not ward_number or not ward_name:
            flash("Please enter both ward number and ward name.", "danger")
            return redirect(url_for("manage_wards"))

        try:
            connection = get_db_connection()
            cursor = connection.cursor()

            query = """
                INSERT INTO wards (ward_number, ward_name)
                VALUES (%s, %s)
            """

            cursor.execute(query, (ward_number, ward_name))
            connection.commit()

            flash("Ward added successfully!", "success")

        except mysql.connector.IntegrityError:
            flash("This ward number already exists.", "danger")

        except mysql.connector.Error as error:
            print("Ward Management Error:", error)
            flash("Unable to add ward. Please try again.", "danger")

        finally:
            if cursor:
                cursor.close()

            if connection and connection.is_connected():
                connection.close()

        return redirect(url_for("manage_wards"))

    # Display existing wards
    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        query = """
            SELECT ward_id, ward_number, ward_name
            FROM wards
            ORDER BY ward_id
        """

        cursor.execute(query)
        wards = cursor.fetchall()

        return render_template("wards.html", wards=wards)

    except mysql.connector.Error as error:
        print("Ward Management Error:", error)
        flash("Unable to load ward records.", "danger")
        return redirect(url_for("admin_dashboard"))

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

# Program Name: City Survey - Edit Ward
@app.route("/admin/wards/edit/<int:ward_id>", methods=["POST"])
@admin_required
def edit_ward(ward_id):

    connection = None
    cursor = None

    ward_number = request.form.get("ward_number", "").strip()
    ward_name = request.form.get("ward_name", "").strip()

    if not ward_number or not ward_name:
        flash("Ward number and ward name are required.", "danger")
        return redirect(url_for("manage_wards"))

    if len(ward_number) > 20 or len(ward_name) > 100:
        flash("Ward number or ward name exceeds the allowed length.", "danger")
        return redirect(url_for("manage_wards"))

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        # Verify that the ward exists
        cursor.execute(
            "SELECT ward_id FROM wards WHERE ward_id = %s",
            (ward_id,)
        )

        if not cursor.fetchone():
            flash("Ward record not found.", "danger")
            return redirect(url_for("manage_wards"))

        # Update ward details
        query = """
            UPDATE wards
            SET ward_number = %s, ward_name = %s
            WHERE ward_id = %s
        """

        cursor.execute(query, (ward_number, ward_name, ward_id))
        connection.commit()

        flash("Ward updated successfully!", "success")

    except mysql.connector.IntegrityError:
        if connection and connection.is_connected():
            connection.rollback()

        flash("This ward number already exists.", "danger")

    except mysql.connector.Error as error:
        if connection and connection.is_connected():
            connection.rollback()

        print("Ward Edit Error:", error)
        flash("Unable to update ward. Please try again.", "danger")

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

    return redirect(url_for("manage_wards"))

# Program Name: City Survey - Delete Ward
@app.route("/admin/wards/delete/<int:ward_id>", methods=["POST"])
@admin_required
def delete_ward(ward_id):

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = """
            DELETE FROM wards
            WHERE ward_id = %s
        """

        cursor.execute(query, (ward_id,))
        connection.commit()

        if cursor.rowcount == 0:
            flash("Ward record not found.", "warning")
        else:
            flash("Ward deleted successfully.", "success")

    except mysql.connector.IntegrityError:
        if connection and connection.is_connected():
            connection.rollback()

        flash(
            "Cannot delete this ward because localities are linked to it. "
            "Remove or reassign those localities first.",
            "danger"
        )

    except mysql.connector.Error as error:
        if connection and connection.is_connected():
            connection.rollback()

        print("Ward Delete Error:", error)
        flash("Unable to delete ward. Please try again.", "danger")

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

    return redirect(url_for("manage_wards"))

# Program Name: Download Ward Management PDF Report

@app.route("/admin/reports/wards")
@admin_required
def download_wards_pdf():

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT ward_id, ward_number, ward_name
            FROM wards
            ORDER BY ward_number
        """)
        records = cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

    return generate_pdf_report(
        "Ward Management Report - Pune (Demo Data)",
        ["Ward ID", "Ward Number", "Ward Name"],
        records,
        "Ward_Management_Report.pdf"
    )

# Program Name: Download Ward Management CSV Report

@app.route("/admin/reports/wards/csv")
@admin_required
def download_wards_csv():

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                ward_id,
                ward_number,
                ward_name
            FROM wards
            ORDER BY ward_number
        """)

        records = cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

    return generate_csv_report(
        "Ward Management Report - Pune (Demo Data)",
        ["Ward ID", "Ward Number", "Ward Name"],
        records,
        "Ward_Management_Report.csv"
    )

# Program Name: City Survey - Locality Management

@app.route("/admin/localities", methods=["GET", "POST"])
@admin_required
def manage_localities():

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Add a new locality
        if request.method == "POST":

            locality_name = request.form.get("locality_name", "").strip()
            ward_id = request.form.get("ward_id", "").strip()

            if not locality_name or not ward_id:
                flash("Please fill in all fields.", "danger")
                return redirect(url_for("manage_localities"))

            query = """
                INSERT INTO localities (locality_name, ward_id)
                VALUES (%s, %s)
            """

            cursor.execute(query, (locality_name, ward_id))
            connection.commit()

            flash("Locality added successfully!", "success")
            return redirect(url_for("manage_localities"))

        # Fetch all wards for dropdown
        cursor.execute("""
            SELECT ward_id, ward_number, ward_name
            FROM wards
            ORDER BY ward_number
        """)

        wards = cursor.fetchall()

        # Fetch registered localities with ward details
        cursor.execute("""
            SELECT
                l.locality_id,
                l.locality_name,
                w.ward_number,
                w.ward_name
            FROM localities l
            JOIN wards w ON l.ward_id = w.ward_id
            ORDER BY l.locality_id
        """)

        localities = cursor.fetchall()

        return render_template(
            "localities.html",
            wards=wards,
            localities=localities
        )

    except mysql.connector.Error as error:
        print("Locality Management Error:", error)
        flash("Unable to process locality records.", "danger")
        return redirect(url_for("admin_dashboard"))

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# Program Name: City Survey - Edit Locality
@app.route("/admin/localities/edit/<int:locality_id>", methods=["POST"])
@admin_required
def edit_locality(locality_id):

    connection = None
    cursor = None

    locality_name = request.form.get("locality_name", "").strip()
    ward_id = request.form.get("ward_id", "").strip()

    if not locality_name or not ward_id:
        flash("Locality name and ward are required.", "danger")
        return redirect(url_for("manage_localities"))

    if len(locality_name) > 100:
        flash("Locality name must not exceed 100 characters.", "danger")
        return redirect(url_for("manage_localities"))

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        # Verify locality exists
        cursor.execute(
            "SELECT locality_id FROM localities WHERE locality_id = %s",
            (locality_id,)
        )

        if not cursor.fetchone():
            flash("Locality record not found.", "warning")
            return redirect(url_for("manage_localities"))

        # Verify selected ward exists
        cursor.execute(
            "SELECT ward_id FROM wards WHERE ward_id = %s",
            (ward_id,)
        )

        if not cursor.fetchone():
            flash("Selected ward does not exist.", "danger")
            return redirect(url_for("manage_localities"))

        # Update locality
        cursor.execute("""
            UPDATE localities
            SET locality_name = %s, ward_id = %s
            WHERE locality_id = %s
        """, (locality_name, ward_id, locality_id))

        connection.commit()

        flash("Locality updated successfully!", "success")

    except mysql.connector.Error as error:
        if connection and connection.is_connected():
            connection.rollback()

        print("Locality Edit Error:", error)
        flash("Unable to update locality. Please try again.", "danger")

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

    return redirect(url_for("manage_localities"))


# Program Name: City Survey - Delete Locality
@app.route("/admin/localities/delete/<int:locality_id>", methods=["POST"])
@admin_required
def delete_locality(locality_id):

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM localities WHERE locality_id = %s",
            (locality_id,)
        )

        connection.commit()

        if cursor.rowcount == 0:
            flash("Locality record not found.", "warning")
        else:
            flash("Locality deleted successfully!", "success")

    except mysql.connector.IntegrityError:
        if connection and connection.is_connected():
            connection.rollback()

        flash(
            "Cannot delete this locality because survey, facility, "
            "or feedback records are linked to it.",
            "danger"
        )

    except mysql.connector.Error as error:
        if connection and connection.is_connected():
            connection.rollback()

        print("Locality Delete Error:", error)
        flash("Unable to delete locality. Please try again.", "danger")

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

    return redirect(url_for("manage_localities"))



# Program Name: Download Locality Management CSV Report

@app.route("/admin/reports/localities/csv")
@admin_required
def download_localities_csv():

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                l.locality_id,
                l.locality_name,
                w.ward_number,
                w.ward_name
            FROM localities l
            JOIN wards w ON l.ward_id = w.ward_id
            ORDER BY l.locality_id
        """)

        records = cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

    return generate_csv_report(
        "Locality Management Report - Pune (Demo Data)",
        ["Locality ID", "Locality Name", "Ward Number", "Ward Name"],
        records,
        "Locality_Management_Report.csv"
    )


# Program Name: City Survey Reusable Email Notification System

def send_email(recipient, subject, body):

    message = EmailMessage()

    message["Subject"] = subject
    message["From"] = (
        os.getenv("MAIL_DEFAULT_SENDER")
        or os.getenv("MAIL_USERNAME")
    )
    message["To"] = recipient

    message.set_content(body)

    smtp_server = os.getenv("MAIL_SERVER")
    smtp_port = int(os.getenv("MAIL_PORT", 587))
    email_user = os.getenv("MAIL_USERNAME")
    email_password = os.getenv("MAIL_PASSWORD")

    if not all([smtp_server, email_user, email_password]):
        raise ValueError("SMTP configuration is incomplete.")

    with smtplib.SMTP(smtp_server, smtp_port) as server:

        server.starttls(
            context=ssl.create_default_context()
        )

        server.login(email_user, email_password)

        server.send_message(message)


# Program Name: Send Password Reset Email

def send_password_reset_email(recipient, reset_url):

    body = f"""
Hello,

We received a request to reset your City Survey account password.

Click the link below to create a new password:

{reset_url}

This link will expire in 15 minutes and can only be used once.

If you did not request this password reset, please ignore this email.

Regards,
City Survey and Management System
"""

    send_email(
        recipient,
        "City Survey - Password Reset",
        body
    )


# Program Name: Download Locality Management PDF Report

@app.route("/admin/reports/localities/pdf")
@admin_required
def download_localities_pdf():

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                l.locality_id,
                l.locality_name,
                w.ward_number,
                w.ward_name
            FROM localities l
            JOIN wards w ON l.ward_id = w.ward_id
            ORDER BY l.locality_id
        """)

        records = cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

    return generate_pdf_report(
        "Locality Management Report - Pune (Demo Data)",
        ["Locality ID", "Locality Name", "Ward Number", "Ward Name"],
        records,
        "Locality_Management_Report.pdf"
    )

# Program Name: City Survey - Population Survey Management

@app.route("/admin/population-surveys", methods=["GET", "POST"])
@admin_required
def population_surveys():

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        # Fetch localities with their ward details
        cursor.execute("""
            SELECT locality_id, locality_name
            FROM localities
            ORDER BY locality_name
        """)
        localities = cursor.fetchall()

        # Save a new population survey
        if request.method == "POST":

            locality_id = request.form.get("locality_id")
            age_group = request.form.get("age_group")
            family_size = request.form.get("family_size")
            education = request.form.get("education")
            occupation = request.form.get("occupation")

            if not all([
                locality_id, age_group, family_size,
                education, occupation
            ]):
                flash("Please fill in all fields.", "danger")

            elif not family_size.isdigit() or int(family_size) < 1:
                flash("Family size must be a positive number.", "danger")

            else:
                cursor.execute("""
                    INSERT INTO population_surveys
                    (locality_id, age_group, family_size, education, occupation)
                    VALUES (%s, %s, %s, %s, %s)
                """, (
                    locality_id,
                    age_group,
                    int(family_size),
                    education,
                    occupation
                ))

                connection.commit()

                flash("Population survey added successfully!", "success")

            return redirect(url_for("population_surveys"))

        # Fetch registered survey records
        cursor.execute("""
            SELECT
                ps.survey_id,
                ps.locality_id,
                l.locality_name,
                ps.age_group,
                ps.family_size,
                ps.education,
                ps.occupation
            FROM population_surveys ps
            JOIN localities l
                ON ps.locality_id = l.locality_id
            ORDER BY ps.survey_id DESC
        """)

        surveys = cursor.fetchall()

        return render_template(
            "population_surveys.html",
            localities=localities,
            surveys=surveys
        )

    except mysql.connector.Error as error:
        print("Population Survey Error:", error)
        flash("Unable to process population survey records.", "danger")
        return redirect(url_for("admin_dashboard"))

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# Program Name: City Survey - Edit Population Survey
@app.route("/admin/population-surveys/edit/<int:survey_id>", methods=["POST"])
@admin_required
def edit_population_survey(survey_id):

    connection = None
    cursor = None

    locality_id = request.form.get("locality_id", "").strip()
    age_group = request.form.get("age_group", "").strip()
    family_size = request.form.get("family_size", "").strip()
    education = request.form.get("education", "").strip()
    occupation = request.form.get("occupation", "").strip()

    if not all([locality_id, age_group, family_size, education, occupation]):
        flash("Please fill in all fields.", "danger")
        return redirect(url_for("population_surveys"))

    if not family_size.isdigit() or int(family_size) < 1:
        flash("Family size must be a positive number.", "danger")
        return redirect(url_for("population_surveys"))

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        # Verify survey record exists
        cursor.execute(
            "SELECT survey_id FROM population_surveys WHERE survey_id = %s",
            (survey_id,)
        )

        if not cursor.fetchone():
            flash("Population survey record not found.", "warning")
            return redirect(url_for("population_surveys"))

        # Verify locality exists
        cursor.execute(
            "SELECT locality_id FROM localities WHERE locality_id = %s",
            (locality_id,)
        )

        if not cursor.fetchone():
            flash("Selected locality does not exist.", "danger")
            return redirect(url_for("population_surveys"))

        # Update population survey
        cursor.execute("""
            UPDATE population_surveys
            SET locality_id = %s,
                age_group = %s,
                family_size = %s,
                education = %s,
                occupation = %s
            WHERE survey_id = %s
        """, (
            locality_id,
            age_group,
            int(family_size),
            education,
            occupation,
            survey_id
        ))

        connection.commit()

        flash("Population survey updated successfully!", "success")

    except mysql.connector.Error as error:
        if connection and connection.is_connected():
            connection.rollback()

        print("Population Survey Edit Error:", error)
        flash("Unable to update population survey.", "danger")

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

    return redirect(url_for("population_surveys"))


# Program Name: City Survey - Delete Population Survey
@app.route("/admin/population-surveys/delete/<int:survey_id>", methods=["POST"])
@admin_required
def delete_population_survey(survey_id):

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM population_surveys
            WHERE survey_id = %s
        """, (survey_id,))

        connection.commit()

        if cursor.rowcount == 0:
            flash("Population survey record not found.", "warning")
        else:
            flash("Population survey deleted successfully!", "success")

    except mysql.connector.Error as error:
        if connection and connection.is_connected():
            connection.rollback()

        print("Population Survey Delete Error:", error)
        flash("Unable to delete population survey.", "danger")

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

    return redirect(url_for("population_surveys"))


# Program Name: Download Population Survey PDF Report

@app.route("/admin/reports/population")
@admin_required
def download_population_pdf():

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                p.survey_id,
                l.locality_name,
                p.age_group,
                p.family_size,
                p.education,
                p.occupation
            FROM population_surveys p
            INNER JOIN localities l
                ON p.locality_id = l.locality_id
            ORDER BY p.survey_id
        """)

        records = cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

    return generate_pdf_report(
        "Population Survey Report - Pune (Demo Data)",
        [
            "Survey ID",
            "Locality",
            "Age Group",
            "Family Size",
            "Education",
            "Occupation"
        ],
        records,
        "Population_Survey_Report.pdf"
    )

# Program Name: City Survey - Infrastructure Survey Management

@app.route("/admin/infrastructure-surveys", methods=["GET", "POST"])
@admin_required
def infrastructure_surveys():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        if request.method == "POST":

            locality_id = request.form.get("locality_id")
            category = request.form.get("category")
            condition_rating = request.form.get("condition_rating")
            remarks = request.form.get("remarks")

            if not locality_id or not category or not condition_rating:
                flash("Please fill in all required fields.", "danger")

            else:
                try:
                    cursor.execute("""
                        INSERT INTO infrastructure_surveys
                        (locality_id, category, condition_rating, remarks)
                        VALUES (%s, %s, %s, %s)
                    """, (
                        locality_id,
                        category,
                        condition_rating,
                        remarks
                    ))

                    connection.commit()
                    flash("Infrastructure survey added successfully!", "success")

                except mysql.connector.Error as error:
                    connection.rollback()
                    print("Infrastructure Survey Error:", error)
                    flash("Unable to save infrastructure survey.", "danger")

        # Fetch localities for dropdown
        cursor.execute("""
            SELECT locality_id, locality_name
            FROM localities
            ORDER BY locality_name
        """)
        localities = cursor.fetchall()

        # Fetch infrastructure survey records
        cursor.execute("""
            SELECT
                i.infrastructure_id,
                i.locality_id,
                l.locality_name,
                i.category,
                i.condition_rating,
                i.remarks,
                i.created_at
            FROM infrastructure_surveys i
            JOIN localities l
                ON i.locality_id = l.locality_id
            ORDER BY i.infrastructure_id DESC
        """)
        surveys = cursor.fetchall()

        return render_template(
            "infrastructure_surveys.html",
            localities=localities,
            surveys=surveys
        )

    finally:
        cursor.close()
        connection.close()

# Program Name: Edit Infrastructure Survey

@app.route("/admin/infrastructure-surveys/edit/<int:infrastructure_id>", methods=["POST"])
@admin_required
def edit_infrastructure_survey(infrastructure_id):

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        locality_id = request.form.get("locality_id", "").strip()
        category = request.form.get("category", "").strip()
        condition_rating = request.form.get("condition_rating", "").strip()
        remarks = request.form.get("remarks", "").strip()

        if not locality_id or not category or not condition_rating:
            flash("Please fill in all required fields.", "danger")
            return redirect(url_for("infrastructure_surveys"))

        if not condition_rating.isdigit() or not 1 <= int(condition_rating) <= 5:
            flash("Condition rating must be between 1 and 5.", "danger")
            return redirect(url_for("infrastructure_surveys"))

        cursor.execute("""
            SELECT infrastructure_id
            FROM infrastructure_surveys
            WHERE infrastructure_id = %s
        """, (infrastructure_id,))

        if not cursor.fetchone():
            flash("Infrastructure survey not found.", "danger")
            return redirect(url_for("infrastructure_surveys"))

        cursor.execute("""
            SELECT locality_id
            FROM localities
            WHERE locality_id = %s
        """, (locality_id,))

        if not cursor.fetchone():
            flash("Please select a valid locality.", "danger")
            return redirect(url_for("infrastructure_surveys"))

        cursor.execute("""
            UPDATE infrastructure_surveys
            SET locality_id = %s,
                category = %s,
                condition_rating = %s,
                remarks = %s
            WHERE infrastructure_id = %s
        """, (
            locality_id,
            category,
            condition_rating,
            remarks,
            infrastructure_id
        ))

        connection.commit()
        flash("Infrastructure survey updated successfully!", "success")

    except mysql.connector.Error as error:
        if connection:
            connection.rollback()
        print("Edit Infrastructure Survey Error:", error)
        flash("Unable to update infrastructure survey.", "danger")

    finally:
        if cursor:
            cursor.close()
        if connection and connection.is_connected():
            connection.close()

    return redirect(url_for("infrastructure_surveys"))

# Program Name: Delete Infrastructure Survey

@app.route("/admin/infrastructure-surveys/delete/<int:infrastructure_id>", methods=["POST"])
@admin_required
def delete_infrastructure_survey(infrastructure_id):

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM infrastructure_surveys
            WHERE infrastructure_id = %s
        """, (infrastructure_id,))

        if cursor.rowcount == 0:
            flash("Infrastructure survey not found.", "warning")
        else:
            connection.commit()
            flash("Infrastructure survey deleted successfully!", "success")

    except mysql.connector.Error as error:
        if connection:
            connection.rollback()

        print("Delete Infrastructure Survey Error:", error)
        flash("Unable to delete infrastructure survey.", "danger")

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

    return redirect(url_for("infrastructure_surveys"))

# Program Name: Download Infrastructure Survey PDF Report

@app.route("/admin/reports/infrastructure")
@admin_required
def download_infrastructure_pdf():

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                i.infrastructure_id,
                l.locality_name,
                i.category,
                CONCAT(i.condition_rating, '/5'),
                i.remarks,
                i.created_at
            FROM infrastructure_surveys i
            JOIN localities l
                ON i.locality_id = l.locality_id
            ORDER BY i.infrastructure_id DESC
        """)

        records = cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

    return generate_pdf_report(
        "Infrastructure Survey Report - Pune (Demo Data)",
        [
            "Survey ID",
            "Locality",
            "Category",
            "Condition Rating",
            "Remarks",
            "Date"
        ],
        records,
        "Infrastructure_Survey_Report.pdf"
    )

# Program Name: Admin Feedback Management

# Admin Feedback Management Route
@app.route("/admin/feedback")
@admin_required
def admin_feedback():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                f.feedback_id,
                u.full_name,
                u.role,
                l.locality_name,
                f.subject,
                f.category,
                f.message,
                f.status,
                f.created_at
            FROM citizen_feedback f
            JOIN users u ON f.user_id = u.user_id
            JOIN localities l ON f.locality_id = l.locality_id
            ORDER BY f.feedback_id DESC
        """)

        feedback_records = cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

    return render_template(
        "admin_feedback.html",
        feedback_records=feedback_records
    )


# Program Name: Update Citizen Feedback Status

@app.route(
    "/admin/feedback/update/<int:feedback_id>",
    methods=["POST"]
)
@admin_required
def update_feedback_status(feedback_id):

    status = request.form.get("status")

    allowed_statuses = [
        "Pending",
        "In Progress",
        "Resolved"
    ]

    if status not in allowed_statuses:
        flash("Invalid feedback status.", "danger")
        return redirect(url_for("admin_feedback"))

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            UPDATE citizen_feedback
            SET status = %s
            WHERE feedback_id = %s
        """, (status, feedback_id))

        connection.commit()

        if cursor.rowcount > 0:
            flash("Feedback status updated successfully!", "success")
        else:
            flash("Feedback record not found.", "warning")

    except Exception:
        connection.rollback()
        flash("Unable to update feedback status.", "danger")

    finally:
        cursor.close()
        connection.close()

    return redirect(url_for("admin_feedback"))

# Citizen Dashboard
@app.route("/citizen/dashboard")
def citizen_dashboard():

    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("login"))

    if session.get("role") != "citizen":
        flash("Access denied.", "danger")
        return redirect(url_for("dashboard"))

    return render_template(
        "citizen_dashboard.html",
        full_name=session["full_name"],
        role=session["role"]
    )



# Logout route
@app.route("/logout")
def logout():

    session.clear()
    flash("You have been logged out.", "success")

    return redirect(url_for("login"))


# Program Name: Citizen Feedback and Complaint Management

@app.route("/citizen/feedback", methods=["GET", "POST"])
def citizen_feedback():

    # Check whether the user is logged in
    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("login"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:

        # Handle feedback form submission
        if request.method == "POST":

            locality_id = request.form.get("locality_id")
            subject = request.form.get("subject")
            category = request.form.get("category")
            message = request.form.get("message")

            cursor.execute("""
                INSERT INTO citizen_feedback
                (user_id, locality_id, subject, category, message)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                session["user_id"],
                locality_id,
                subject,
                category,
                message
            ))

            connection.commit()

            flash("Feedback submitted successfully!", "success")

            return redirect(url_for("citizen_feedback"))

        # Fetch available localities for the feedback form
        cursor.execute("""
            SELECT locality_id, locality_name
            FROM localities
            ORDER BY locality_name
        """)

        localities = cursor.fetchall()

    except Exception:
        connection.rollback()
        flash("Unable to process your feedback request.", "danger")
        return redirect(url_for("citizen_feedback"))

    finally:
        cursor.close()
        connection.close()

    # Display the feedback form
    return render_template(
        "citizen_feedback.html",
        localities=localities
    )

# Program Name: Download Citizen Feedback PDF Report

@app.route("/admin/reports/feedback")
@admin_required
def download_feedback_pdf():

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                f.feedback_id,
                u.full_name,
                l.locality_name,
                f.subject,
                f.category,
                f.message,
                f.status,
                f.created_at
            FROM citizen_feedback f
            LEFT JOIN users u ON f.user_id = u.user_id
            LEFT JOIN localities l ON f.locality_id = l.locality_id
            ORDER BY f.feedback_id DESC
        """)

        records = cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

    return generate_pdf_report(
        "Citizen Feedback Report - Pune (Demo Data)",
        [
            "Feedback ID",
            "Citizen Name",
            "Locality",
            "Subject",
            "Category",
            "Message",
            "Status",
            "Date"
        ],
        records,
        "Citizen_Feedback_Report.pdf"
    )
    

# Program Name: Citizen My Complaints and Statistics

@app.route("/citizen/my-complaints")
def my_complaints():

    # Check whether the user is logged in
    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("login"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        # Fetch complaints submitted by the logged-in citizen
        cursor.execute("""
            SELECT
                f.feedback_id,
                f.subject,
                f.category,
                f.message,
                f.status,
                f.created_at,
                l.locality_name
            FROM citizen_feedback f
            JOIN localities l
                ON f.locality_id = l.locality_id
            WHERE f.user_id = %s
            ORDER BY f.feedback_id DESC
        """, (session["user_id"],))

        complaints = cursor.fetchall()

        # Calculate complaint statistics
        cursor.execute("""
            SELECT
                COUNT(*) AS total_complaints,
                COALESCE(SUM(status = 'Pending'), 0) AS pending_complaints,
                COALESCE(SUM(status = 'Resolved'), 0) AS resolved_complaints
            FROM citizen_feedback
            WHERE user_id = %s
        """, (session["user_id"],))

        statistics = cursor.fetchone()

    finally:
        cursor.close()
        connection.close()

    return render_template(
        "my_complaints.html",
        complaints=complaints,
        statistics=statistics
    )



# Program Name: Citizen View Public Facilities

@app.route("/citizen/public-facilities")
def citizen_public_facilities():

    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("login"))

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT
                pf.facility_id,
                pf.facility_name,
                pf.facility_type,
                pf.description,
                l.locality_name
            FROM public_facilities pf
            JOIN localities l
                ON pf.locality_id = l.locality_id
            ORDER BY pf.facility_type, pf.facility_name
        """)

        facilities = cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

    return render_template(
        "citizen_public_facilities.html",
        facilities=facilities
    )


    # Fetch available localities
    cursor.execute("""
        SELECT locality_id, locality_name
        FROM localities
        ORDER BY locality_name
    """)

    localities = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "citizen_feedback.html",
        localities=localities
    )

# Program Name: Download Public Facilities PDF Report

@app.route("/admin/reports/facilities")
@admin_required
def download_facilities_pdf():

    connection = get_db_connection()
    cursor = connection.cursor()

    try:
        cursor.execute("""
            SELECT
                f.facility_id,
                l.locality_name,
                f.facility_name,
                f.facility_type,
                f.description
            FROM public_facilities f
            JOIN localities l
                ON f.locality_id = l.locality_id
            ORDER BY f.facility_id DESC
        """)

        records = cursor.fetchall()

    finally:
        cursor.close()
        connection.close()

    return generate_pdf_report(
        "Public Facilities Report - Pune (Demo Data)",
        ["Facility ID", "Locality", "Facility Name", "Facility Type", "Description"],
        records,
        "Public_Facilities_Report.pdf"
    )

# Program Name: City Survey Analytics and Reports

@app.route("/admin/analytics")
@admin_required
def admin_analytics():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    # Total number of wards
    cursor.execute("SELECT COUNT(*) AS total FROM wards")
    total_wards = cursor.fetchone()["total"]

    # Total number of localities
    cursor.execute("SELECT COUNT(*) AS total FROM localities")
    total_localities = cursor.fetchone()["total"]

    # Total population survey records
    cursor.execute("SELECT COUNT(*) AS total FROM population_surveys")
    total_population_surveys = cursor.fetchone()["total"]

    # Total infrastructure survey records
    cursor.execute("SELECT COUNT(*) AS total FROM infrastructure_surveys")
    total_infrastructure_surveys = cursor.fetchone()["total"]

    # Total public facilities
    cursor.execute("SELECT COUNT(*) AS total FROM public_facilities")
    total_facilities = cursor.fetchone()["total"]

    # Total citizen feedback records
    cursor.execute("SELECT COUNT(*) AS total FROM citizen_feedback")
    total_feedback = cursor.fetchone()["total"]

    # Feedback grouped by status
    cursor.execute("""
        SELECT status, COUNT(*) AS total
        FROM citizen_feedback
        GROUP BY status
    """)
    feedback_summary = cursor.fetchall()

    # Public facilities grouped by type
    cursor.execute("""
        SELECT facility_type, COUNT(*) AS total
        FROM public_facilities
        GROUP BY facility_type
    """)
    facility_summary = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "analytics.html",
        total_wards=total_wards,
        total_localities=total_localities,
        total_population_surveys=total_population_surveys,
        total_infrastructure_surveys=total_infrastructure_surveys,
        total_facilities=total_facilities,
        total_feedback=total_feedback,
        feedback_summary=feedback_summary,
        facility_summary=facility_summary
    )

# Program Name: Generate Complete City Survey PDF Report

@app.route("/admin/generate-report")
@admin_required
def generate_city_report():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    try:
        # Fetch overall statistics
        report_data = []

        queries = [
            ("Total Wards", "SELECT COUNT(*) AS total FROM wards"),
            ("Total Localities", "SELECT COUNT(*) AS total FROM localities"),
            ("Population Surveys", "SELECT COUNT(*) AS total FROM population_surveys"),
            ("Infrastructure Surveys", "SELECT COUNT(*) AS total FROM infrastructure_surveys"),
            ("Public Facilities", "SELECT COUNT(*) AS total FROM public_facilities"),
            ("Citizen Feedback", "SELECT COUNT(*) AS total FROM citizen_feedback")
        ]

        for label, query in queries:
            cursor.execute(query)
            total = cursor.fetchone()["total"]
            report_data.append([label, total])

        # Create PDF in memory
        buffer = BytesIO()

        document = SimpleDocTemplate(
            buffer,
            pagesize=A4,
            rightMargin=40,
            leftMargin=40,
            topMargin=40,
            bottomMargin=40
        )

        styles = getSampleStyleSheet()
        elements = []

        elements.append(Paragraph(
            "CITY SURVEY AND MANAGEMENT SYSTEM",
            styles["Title"]
        ))

        elements.append(Spacer(1, 10))

        elements.append(Paragraph(
            "Complete City Survey Report - Pune (Demo Data)",
            styles["Heading2"]
        ))

        elements.append(Spacer(1, 10))

        elements.append(Paragraph(
            "Generated on: " + datetime.now().strftime("%d-%m-%Y %I:%M %p"),
            styles["Normal"]
        ))

        elements.append(Spacer(1, 20))

        # Statistics table
        table_data = [["Survey Category", "Total Records"]]
        table_data.extend(report_data)

        report_table = Table(
            table_data,
            colWidths=[300, 150]
        )

        report_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0d6efd")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("ALIGN", (1, 1), (1, -1), "CENTER"),
            ("PADDING", (0, 0), (-1, -1), 8)
        ]))

        elements.append(report_table)

        elements.append(Spacer(1, 25))

        elements.append(Paragraph(
            "Note: This report contains sample/demo records for the City Survey and Management System. "
            "It is not an official Pune Municipal Corporation report.",
            styles["Italic"]
        ))

        document.build(elements)

        buffer.seek(0)

        return send_file(
            buffer,
            as_attachment=True,
            download_name="City_Survey_Report.pdf",
            mimetype="application/pdf"
        )

    finally:
        cursor.close()
        connection.close()


# Program Name: Export Population Surveys to CSV

@app.route("/admin/export/population-surveys")
@admin_required
def export_population_surveys():

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            p.survey_id,
            l.locality_name,
            p.age_group,
            p.family_size,
            p.education,
            p.occupation,
            p.created_at
        FROM population_surveys p
        JOIN localities l
            ON p.locality_id = l.locality_id
        ORDER BY p.survey_id
    """)

    records = cursor.fetchall()

    # Create CSV content in memory
    output = StringIO()
    output.write("\ufeff")

    writer = csv.writer(output)

    # CSV column headings
    writer.writerow([
        "Survey ID",
        "Locality",
        "Age Group",
        "Family Size",
        "Education",
        "Occupation",
        "Date"
    ])

    # Add database records
    writer.writerows(records)

    cursor.close()
    connection.close()

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=population_surveys.csv"
        }
    )


# Program Name: Export Infrastructure Surveys to CSV

@app.route("/admin/export/infrastructure-surveys")
@admin_required
def export_infrastructure_surveys():

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            i.infrastructure_id,
            l.locality_name,
            i.category,
            i.condition_rating,
            i.remarks,
            i.created_at
        FROM infrastructure_surveys i
        JOIN localities l
            ON i.locality_id = l.locality_id
        ORDER BY i.infrastructure_id
    """)

    records = cursor.fetchall()

    # Create CSV content
    output = StringIO()
    output.write("\ufeff")

    writer = csv.writer(output)

    # CSV headings
    writer.writerow([
        "Survey ID",
        "Locality",
        "Infrastructure Category",
        "Condition Rating",
        "Remarks",
        "Date"
    ])

    # Write database records
    writer.writerows(records)

    cursor.close()
    connection.close()

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=infrastructure_surveys.csv"
        }
    )

# Program Name: Public Facilities Management

@app.route("/admin/public-facilities", methods=["GET", "POST"])
@admin_required
def manage_public_facilities():

    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    if request.method == "POST":

        locality_id = request.form.get("locality_id")
        facility_name = request.form.get("facility_name")
        facility_type = request.form.get("facility_type")
        description = request.form.get("description")

        if locality_id and facility_name and facility_type:

            cursor.execute(
                """
                INSERT INTO public_facilities
                (locality_id, facility_name, facility_type, description)
                VALUES (%s, %s, %s, %s)
                """,
                (locality_id, facility_name, facility_type, description)
            )

            connection.commit()
            flash("Public facility added successfully!", "success")

        else:
            flash("Please fill in all required fields.", "danger")

    cursor.execute(
        "SELECT locality_id, locality_name FROM localities ORDER BY locality_name"
    )
    localities = cursor.fetchall()

    # Fetch public facility records
    cursor.execute("""
        SELECT
            p.facility_id,
            p.locality_id,
            p.facility_name,
            p.facility_type,
            p.description,
            l.locality_name
        FROM public_facilities p
        JOIN localities l
            ON p.locality_id = l.locality_id
        ORDER BY p.facility_id DESC
    """)

    facilities = cursor.fetchall()
    cursor.close()
    connection.close()

    return render_template(
        "public_facilities.html",
        localities=localities,
        facilities=facilities
    )

# Program Name: Edit Public Facility

@app.route("/admin/public-facilities/edit/<int:facility_id>", methods=["POST"])
@admin_required
def edit_public_facility(facility_id):

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        locality_id = request.form.get("locality_id", "").strip()
        facility_name = request.form.get("facility_name", "").strip()
        facility_type = request.form.get("facility_type", "").strip()
        description = request.form.get("description", "").strip()

        if not locality_id or not facility_name or not facility_type:
            flash("Please fill in all required fields.", "danger")
            return redirect(url_for("manage_public_facilities"))

        cursor.execute("""
            SELECT facility_id
            FROM public_facilities
            WHERE facility_id = %s
        """, (facility_id,))

        if not cursor.fetchone():
            flash("Public facility not found.", "danger")
            return redirect(url_for("manage_public_facilities"))

        cursor.execute("""
            SELECT locality_id
            FROM localities
            WHERE locality_id = %s
        """, (locality_id,))

        if not cursor.fetchone():
            flash("Please select a valid locality.", "danger")
            return redirect(url_for("manage_public_facilities"))

        cursor.execute("""
            UPDATE public_facilities
            SET locality_id = %s,
                facility_name = %s,
                facility_type = %s,
                description = %s
            WHERE facility_id = %s
        """, (
            locality_id,
            facility_name,
            facility_type,
            description,
            facility_id
        ))

        connection.commit()
        flash("Public facility updated successfully!", "success")

    except mysql.connector.Error as error:
        if connection:
            connection.rollback()

        print("Edit Public Facility Error:", error)
        flash("Unable to update public facility.", "danger")

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

    return redirect(url_for("manage_public_facilities"))

# Program Name: Delete Public Facility

@app.route("/admin/public-facilities/delete/<int:facility_id>", methods=["POST"])
@admin_required
def delete_public_facility(facility_id):

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("""
            DELETE FROM public_facilities
            WHERE facility_id = %s
        """, (facility_id,))

        if cursor.rowcount == 0:
            flash("Public facility not found.", "warning")
        else:
            connection.commit()
            flash("Public facility deleted successfully!", "success")

    except mysql.connector.Error as error:
        if connection:
            connection.rollback()

        print("Delete Public Facility Error:", error)
        flash("Unable to delete public facility.", "danger")

    finally:
        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()

    return redirect(url_for("manage_public_facilities"))

# Program Name: Export Public Facilities to CSV

@app.route("/admin/export/public-facilities")
@admin_required
def export_public_facilities():

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            p.facility_id,
            p.facility_name,
            l.locality_name,
            p.facility_type,
            p.description
        FROM public_facilities p
        JOIN localities l
            ON p.locality_id = l.locality_id
        ORDER BY p.facility_id
    """)

    records = cursor.fetchall()

    # Create CSV content
    output = StringIO()
    output.write("\ufeff")

    writer = csv.writer(output)

    # CSV headings
    writer.writerow([
        "Facility ID",
        "Facility Name",
        "Locality",
        "Facility Type",
        "Description"
    ])

    writer.writerows(records)

    cursor.close()
    connection.close()

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=public_facilities.csv"
        }
    )


# Program Name: Export Citizen Feedback to CSV

@app.route("/admin/export/feedback")
@admin_required
def export_feedback():

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            f.feedback_id,
            u.full_name,
            u.role,
            l.locality_name,
            f.subject,
            f.category,
            f.message,
            f.status,
            f.created_at
        FROM citizen_feedback f
        JOIN users u
            ON f.user_id = u.user_id
        JOIN localities l
            ON f.locality_id = l.locality_id
        ORDER BY f.feedback_id
    """)

    records = cursor.fetchall()

    # Create CSV content
    output = StringIO()
    output.write("\ufeff")

    writer = csv.writer(output)

    # CSV headings
    writer.writerow([
        "Feedback ID",
        "Submitted By",
        "User Role",
        "Locality",
        "Subject",
        "Category",
        "Description",
        "Status",
        "Date"
    ])

    writer.writerows(records)

    cursor.close()
    connection.close()

    return Response(
        output.getvalue(),
        mimetype="text/csv",
        headers={
            "Content-Disposition":
                "attachment; filename=citizen_feedback.csv"
        }
    )

# Program Name: Export Citizen Feedback Records to CSV

@app.route("/admin/export/citizen-feedback")
@admin_required
def export_citizen_feedback():

    connection = get_db_connection()
    cursor = connection.cursor()

    query = """
        SELECT
            f.feedback_id,
            u.full_name,
            l.locality_name,
            f.subject,
            f.category,
            f.message,
            f.status,
            f.created_at
        FROM citizen_feedback f
        JOIN users u
            ON f.user_id = u.user_id
        JOIN localities l
            ON f.locality_id = l.locality_id
        ORDER BY f.feedback_id DESC
    """

    cursor.execute(query)
    records = cursor.fetchall()

    cursor.close()
    connection.close()

    output = io.StringIO()
    writer = csv.writer(output)

    writer.writerow([
        "Feedback ID",
        "Citizen Name",
        "Locality",
        "Subject",
        "Category",
        "Message",
        "Status",
        "Date"
    ])

    writer.writerows(records)

    csv_data = io.BytesIO(
        output.getvalue().encode("utf-8-sig")
    )

    return send_file(
        csv_data,
        mimetype="text/csv",
        as_attachment=True,
        download_name="citizen_feedback.csv"
    )

# Program Name: Civic Issue Photo Validation

def allowed_civic_file(filename):
    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_CIVIC_EXTENSIONS
    )



# Program Name: Citizen Civic Issue Submission with Citizen and Admin Email Notifications

@app.route("/citizen/submit-civic-issue", methods=["GET", "POST"])
def submit_civic_issue():

    # Check citizen login
    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("login"))

    connection = None
    cursor = None
    saved_photo_path = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        if request.method == "POST":

            category = request.form.get("category", "").strip()
            title = request.form.get("title", "").strip()
            description = request.form.get("description", "").strip()
            ward_id = request.form.get("ward_id", "").strip()
            locality_id = request.form.get("locality_id", "").strip()

            photo = request.files.get("photo")

            allowed_categories = [
                "Road / Pothole",
                "Garbage",
                "Water Leakage",
                "Drainage",
                "Streetlight",
                "Public Sanitation",
                "Other"
            ]

            # Validate required fields
            if not all([
                category, title, description,
                ward_id, locality_id
            ]):
                flash("Please fill in all required fields.", "danger")
                return redirect(url_for("submit_civic_issue"))

            if category not in allowed_categories:
                flash("Invalid issue category.", "danger")
                return redirect(url_for("submit_civic_issue"))

            if not ward_id.isdigit() or not locality_id.isdigit():
                flash("Invalid ward or locality selection.", "danger")
                return redirect(url_for("submit_civic_issue"))

            if len(title) > 200:
                flash("Complaint title is too long.", "danger")
                return redirect(url_for("submit_civic_issue"))

            # Verify locality and retrieve location details
            cursor.execute("""
                SELECT
                    l.locality_id,
                    l.locality_name,
                    w.ward_number,
                    w.ward_name
                FROM localities l
                INNER JOIN wards w
                    ON l.ward_id = w.ward_id
                WHERE l.locality_id = %s
                  AND l.ward_id = %s
            """, (int(locality_id), int(ward_id)))

            locality_details = cursor.fetchone()

            if not locality_details:
                flash(
                    "Selected locality does not belong to this ward.",
                    "danger"
                )
                return redirect(url_for("submit_civic_issue"))

            # Retrieve citizen email details
            cursor.execute("""
                SELECT full_name, email
                FROM users
                WHERE user_id = %s
            """, (session["user_id"],))

            citizen = cursor.fetchone()

            if not citizen:
                flash("Citizen account not found.", "danger")
                return redirect(url_for("login"))

            photo_filename = None

            # Validate and save uploaded photo
            if photo and photo.filename:

                if not allowed_civic_file(photo.filename):
                    flash("Invalid photo format.", "danger")
                    return redirect(url_for("submit_civic_issue"))

                safe_filename = secure_filename(photo.filename)

                if not safe_filename:
                    flash("Invalid photo filename.", "danger")
                    return redirect(url_for("submit_civic_issue"))

                extension = safe_filename.rsplit(".", 1)[1].lower()

                photo_filename = (
                    uuid.uuid4().hex + "." + extension
                )

                os.makedirs(
                    app.config["CIVIC_UPLOAD_FOLDER"],
                    exist_ok=True
                )

                saved_photo_path = os.path.join(
                    app.config["CIVIC_UPLOAD_FOLDER"],
                    photo_filename
                )

                photo.save(saved_photo_path)

            # Generate unique complaint number
            complaint_number = (
                "CIV-" +
                datetime.now().strftime("%Y%m%d") +
                "-" +
                secrets.token_hex(3).upper()
            )

            submission_date = datetime.now().strftime(
                "%d-%m-%Y %I:%M %p"
            )

            # Insert complaint into MySQL
            cursor.execute("""
                INSERT INTO civic_issues (
                    complaint_number,
                    user_id,
                    ward_id,
                    locality_id,
                    category,
                    title,
                    description,
                    photo
                )
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """, (
                complaint_number,
                session["user_id"],
                int(ward_id),
                int(locality_id),
                category,
                title,
                description,
                photo_filename
            ))

            connection.commit()

            # Send complaint confirmation email to citizen
            citizen_email_sent = False

            try:

                complaint_body = f"""
Hello {citizen["full_name"]},

Your civic issue has been submitted successfully.

COMPLAINT DETAILS
------------------------------

Complaint ID: {complaint_number}

Category: {category}

Title: {title}

Ward: {locality_details["ward_number"]} - {locality_details["ward_name"]}

Locality: {locality_details["locality_name"]}

Submission Date: {submission_date}

Current Status: Pending

------------------------------

Our administration team will review your complaint.

You can log in to the City Survey Portal to track
your complaint status.

Thank you for helping improve our city.

Regards,
City Survey and Management System
"""

                send_email(
                    citizen["email"],
                    "City Survey - Complaint Submission Confirmation",
                    complaint_body
                )

                citizen_email_sent = True

                print(
                    "Complaint confirmation email sent to:",
                    citizen["email"]
                )

            except Exception as email_error:

                print(
                    "Complaint Confirmation Email Error:",
                    email_error
                )

            # Send new complaint notification to administrators
            try:

                cursor.execute("""
                    SELECT email
                    FROM users
                    WHERE role = 'admin'
                      AND email IS NOT NULL
                      AND email != ''
                """)

                admin_accounts = cursor.fetchall()

                admin_body = f"""
Hello Administrator,

A new civic issue has been submitted through
the City Survey and Management System.

NEW COMPLAINT DETAILS
------------------------------

Complaint ID: {complaint_number}

Citizen Name: {citizen["full_name"]}

Citizen Email: {citizen["email"]}

Category: {category}

Title: {title}

Description:
{description}

Ward: {locality_details["ward_number"]} - {locality_details["ward_name"]}

Locality: {locality_details["locality_name"]}

Submission Date: {submission_date}

Current Status: Pending

------------------------------

Please log in to the Admin Portal to review
and manage this complaint.

Regards,
City Survey and Management System
"""

                if not admin_accounts:
                    print("No administrator email addresses found.")

                for admin in admin_accounts:

                    try:

                        send_email(
                            admin["email"],
                            "City Survey - New Civic Complaint Received",
                            admin_body
                        )

                        print(
                            "New complaint notification sent to admin:",
                            admin["email"]
                        )

                    except Exception as admin_email_error:

                        print(
                            "Admin Notification Email Error:",
                            admin_email_error
                        )

            except Exception as admin_error:

                print(
                    "Admin Email Retrieval Error:",
                    admin_error
                )

            # Show submission result to citizen
            if citizen_email_sent:

                flash(
                    "Civic issue submitted successfully! "
                    "Your Complaint ID is " + complaint_number +
                    ". Confirmation email sent.",
                    "success"
                )

            else:

                flash(
                    "Civic issue submitted successfully! "
                    "Your Complaint ID is " + complaint_number +
                    ". However, confirmation email could not be sent.",
                    "warning"
                )

            return redirect(url_for("my_civic_issues"))

        # Load wards for the form
        cursor.execute("""
            SELECT ward_id, ward_number, ward_name
            FROM wards
            ORDER BY ward_number
        """)

        wards = cursor.fetchall()

        # Load localities with their ward IDs
        cursor.execute("""
            SELECT locality_id, locality_name, ward_id
            FROM localities
            ORDER BY locality_name
        """)

        localities = cursor.fetchall()

        return render_template(
            "submit_civic_issue.html",
            wards=wards,
            localities=localities
        )

    except mysql.connector.Error as error:

        if connection and connection.is_connected():
            connection.rollback()

        # Remove uploaded photo if database insertion fails
        if saved_photo_path and os.path.exists(saved_photo_path):
            os.remove(saved_photo_path)

        print("Civic Issue Submission Error:", error)

        flash(
            "Unable to submit your civic issue. Please try again.",
            "danger"
        )

        return redirect(url_for("submit_civic_issue"))

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# Program Name: Citizen Civic Issue Tracking Route


# Program Name: Citizen Civic Issue Tracking Route

@app.route("/citizen/my-civic-issues")
def my_civic_issues():

    if "user_id" not in session:
        flash("Please log in first.", "warning")
        return redirect(url_for("login"))

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT
                ci.issue_id,
                ci.complaint_number,
                ci.category,
                ci.title,
                ci.description,
                ci.photo,
                ci.status,
                ci.admin_remarks,
                ci.created_at,
                ci.updated_at,
                w.ward_number,
                w.ward_name,
                l.locality_name
            FROM civic_issues ci
            INNER JOIN wards w
                ON ci.ward_id = w.ward_id
            INNER JOIN localities l
                ON ci.locality_id = l.locality_id
            WHERE ci.user_id = %s
            ORDER BY ci.created_at DESC
        """, (session["user_id"],))

        issues = cursor.fetchall()

        return render_template(
            "my_civic_issues.html",
            issues=issues
        )

    except mysql.connector.Error as error:

        print("My Civic Issues Error:", error)

        flash(
            "Unable to load your civic issues. Please try again.",
            "danger"
        )

        return redirect(url_for("dashboard"))

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# Program Name: Admin Civic Issue Management with Status Update Email Notification

@app.route("/admin/manage-civic-issues", methods=["GET", "POST"])
@admin_required
def manage_civic_issues():

    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        if request.method == "POST":

            issue_id = request.form.get("issue_id", "").strip()
            status = request.form.get("status", "").strip()
            admin_remarks = request.form.get(
                "admin_remarks", ""
            ).strip()

            allowed_statuses = [
                "Pending",
                "In Progress",
                "Resolved",
                "Rejected"
            ]

            if (
                not issue_id.isdigit()
                or status not in allowed_statuses
            ):
                flash("Invalid complaint update.", "danger")
                return redirect(url_for("manage_civic_issues"))

            # Retrieve complaint and citizen details before updating
            cursor.execute("""
                SELECT
                    ci.complaint_number,
                    ci.status,
                    ci.admin_remarks,
                    u.full_name,
                    u.email
                FROM civic_issues ci
                INNER JOIN users u
                    ON ci.user_id = u.user_id
                WHERE ci.issue_id = %s
            """, (int(issue_id),))

            complaint = cursor.fetchone()

            if not complaint:
                flash("Complaint not found.", "danger")
                return redirect(url_for("manage_civic_issues"))

            previous_status = complaint["status"]
            previous_remarks = complaint["admin_remarks"] or ""

            # Update complaint status and admin remarks
            cursor.execute("""
                UPDATE civic_issues
                SET status = %s,
                    admin_remarks = %s
                WHERE issue_id = %s
            """, (
                status,
                admin_remarks,
                int(issue_id)
            ))

            connection.commit()

            # Send email if status or remarks have changed
            if (
                previous_status != status
                or previous_remarks != admin_remarks
            ):

                try:

                    update_date = datetime.now().strftime(
                        "%d-%m-%Y %I:%M %p"
                    )

                    remarks_text = (
                        admin_remarks
                        if admin_remarks
                        else "No additional remarks provided."
                    )

                    email_body = f"""
Hello {complaint["full_name"]},

There has been an update to your civic complaint.

Complaint Details:

Complaint Number: {complaint["complaint_number"]}

Previous Status: {previous_status}

Current Status: {status}

Admin Remarks: {remarks_text}

Updated On: {update_date}

You can log in to the City Survey Portal to view
your complaint details and track its progress.

Thank you.

Regards,
City Survey and Management System
"""

                    send_email(
                        complaint["email"],
                        "City Survey - Complaint Status Update",
                        email_body
                    )

                    print(
                        "Complaint status update email sent to:",
                        complaint["email"]
                    )

                    flash(
                        "Complaint updated successfully! "
                        "Email notification sent to the citizen.",
                        "success"
                    )

                except Exception as email_error:

                    print(
                        "Complaint Status Email Error:",
                        email_error
                    )

                    flash(
                        "Complaint updated successfully, "
                        "but the email notification could not be sent.",
                        "warning"
                    )

            else:

                flash(
                    "No changes were made to the complaint.",
                    "info"
                )

            return redirect(url_for("manage_civic_issues"))

        # Retrieve all civic issues for admin management
        cursor.execute("""
            SELECT
                ci.issue_id,
                ci.complaint_number,
                ci.category,
                ci.title,
                ci.description,
                ci.photo,
                ci.status,
                ci.admin_remarks,
                ci.created_at,
                ci.updated_at,
                w.ward_number,
                w.ward_name,
                l.locality_name,
                u.full_name
            FROM civic_issues ci
            INNER JOIN wards w
                ON ci.ward_id = w.ward_id
            INNER JOIN localities l
                ON ci.locality_id = l.locality_id
            INNER JOIN users u
                ON ci.user_id = u.user_id
            ORDER BY ci.created_at DESC
        """)

        issues = cursor.fetchall()

        return render_template(
            "admin_manage_civic_issues.html",
            issues=issues
        )

    except mysql.connector.Error as error:

        if connection and connection.is_connected():
            connection.rollback()

        print("Admin Civic Issue Management Error:", error)

        flash(
            "Unable to manage civic issues. Please try again.",
            "danger"
        )

        return redirect(url_for("admin_dashboard"))

    finally:

        if cursor:
            cursor.close()

        if connection and connection.is_connected():
            connection.close()


# Program Name: Run City Survey Flask Application

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
