from flask import Flask, render_template, request, redirect, url_for
from database import get_connection

app = Flask(__name__)


@app.route("/")
def welcome():
    return render_template("index.html/index.html")


@app.route("/home")
def home():
    return render_template("index.html")
@app.route("/logout")
def logout():
    return redirect(url_for("welcome"))
@app.route("/available", methods=["POST"])
def available():

    day_order = request.form.get("day_order")
    hour = request.form.get("hour")

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT faculty_id, name, department
        FROM faculty f
        WHERE f.status = 'Active'
        AND NOT EXISTS (
            SELECT 1
            FROM timetable t
            WHERE t.faculty_id = f.faculty_id
            AND t.day = %s
            AND t.hour = %s
        )
        ORDER BY f.name
    """

    cursor.execute(query, (day_order, hour))
    faculty = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "available.html",
        faculty=faculty,
        day_order=day_order,
        hour=hour
    )
@app.route("/substitute")
def substitute():
    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("""
        SELECT faculty_id, name
        FROM faculty
        WHERE status = 'Active'
        ORDER BY name
    """)

    faculty = cursor.fetchall()
    cursor.close()
    connection.close()

    return render_template("substitute.html", faculty=faculty)


@app.route("/find-substitute", methods=["POST"])
def find_substitute():
    absent_faculty = request.form.get("absent_faculty")
    day_order = request.form.get("day_order")
    hour = request.form.get("hour")

    connection = get_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT f.faculty_id, f.name, f.department
        FROM faculty f
        WHERE f.status = 'Active'
        AND f.faculty_id != %s
        AND NOT EXISTS (
            SELECT 1
            FROM timetable t
            WHERE t.faculty_id = f.faculty_id
            AND t.day = %s
            AND t.hour = %s
        )
        ORDER BY f.name
    """

    cursor.execute(query, (absent_faculty, day_order, hour))
    faculty = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        "available.html",
        faculty=faculty,
        day_order=day_order,
        hour=hour
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
