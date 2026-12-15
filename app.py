from flask import Flask, render_template, request, redirect, url_for, flash
from database import initialize_database, get_connection, get_all_records, get_total_records
from deduplication import validate_record, check_duplicate, check_similar_record

app = Flask(__name__)
app.secret_key = "data_redundancy_demo_key"

initialize_database()


@app.route("/")
def home():
    records = get_all_records()
    total_records = get_total_records()

    return render_template(
        "index.html",
        records=records,
        total_records=total_records
    )

@app.route("/add", methods=["GET", "POST"])
def add_data():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        phone = request.form.get("phone", "").strip()

        valid, message = validate_record(name, email, phone)

        if not valid:
            flash(message, "error")
            return redirect(url_for("add_data"))

        if check_duplicate(email):
            flash("Duplicate detected! This email already exists.", "error")
            return redirect(url_for("add_data"))

        if check_similar_record(name, phone):
            flash("Possible duplicate detected. Please review existing records.", "error")
            return redirect(url_for("add_data"))

        conn = get_connection()
        conn.execute(
            "INSERT INTO records (name, email, phone) VALUES (?, ?, ?)",
            (name, email, phone)
        )
        conn.commit()
        conn.close()

        flash("Unique and verified data added successfully!", "success")
        return redirect(url_for("home"))

    return render_template("add_data.html")


@app.route("/records")
def records():
    all_records = get_all_records()
    return render_template("records.html", records=all_records)


if __name__ == "__main__":
    app.run(debug=True)