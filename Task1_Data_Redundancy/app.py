from flask import Flask, render_template, request
from supabase import create_client
from dotenv import load_dotenv
import os

load_dotenv()

app = Flask(__name__)

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

supabase = create_client(SUPABASE_URL, SUPABASE_KEY)


@app.route("/", methods=["GET", "POST"])
@app.route("/", methods=["GET", "POST"])
def home():
    message = ""

    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        phone = request.form["phone"].strip()

        if not name or not email or not phone:
            message = "Please fill all fields."
        else:
            try:
                supabase.table("students").insert({
                    "name": name,
                    "email": email,
                    "phone": phone
                }).execute()

                message = "Student added successfully!"

            except Exception as e:
                print("INSERT ERROR:", repr(e))

                if "23505" in str(e) or "duplicate" in str(e).lower():
                    message = "Duplicate data found! Email already exists."
                else:
                    message = "Error adding student. Please try again."

    try:
        response = supabase.table("students").select("*").execute()
        students = [
            (s["id"], s["name"], s["email"], s["phone"])
            for s in response.data
        ]
    except Exception as e:
        print("SUPABASE ERROR:", repr(e))
        students = []
        message = message or "Unable to load cloud data."

    return render_template(
        "index.html",
        message=message,
        students=students
    )
if __name__ == "__main__":
    app.run(debug=True)
