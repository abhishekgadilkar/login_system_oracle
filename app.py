from flask import Flask, render_template, request, redirect, session
from db import get_connection

app = Flask(__name__)
app.secret_key = "secret123"

@app.route("/")
def login():
    if "user" in session:
        return redirect("/dashboard")
    return render_template("login.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/signup", methods=["POST"])
def signup():
    first_name = request.form["first_name"]
    last_name = request.form["last_name"]
    username = request.form["username"]
    password = request.form["password"]
    education = request.form.get("education")
    address = request.form.get("address")
    social_url = request.form.get("social_url")

    con = get_connection()
    cur = con.cursor()

    cur.execute(
        """INSERT INTO users(username,password,first_name,last_name,
           education,address,social_url)
           VALUES(:1,:2,:3,:4,:5,:6,:7)""",
        (username,password,first_name,last_name,education,address,social_url)
    )

    con.commit()
    cur.close()
    con.close()

    return redirect("/")

@app.route("/signin", methods=["POST"])
def signin():
    username = request.form["username"]
    password = request.form["password"]
    remember = request.form.get("remember")

    con = get_connection()
    cur = con.cursor()

    cur.execute(
        """SELECT username, first_name, last_name, education, address, social_url
           FROM users WHERE username=:1 AND password=:2""",
        (username, password)
    )

    user = cur.fetchone()
    cur.close()
    con.close()

    if user:
        session["user"] = {
            "username": user[0],
            "first_name": user[1],
            "last_name": user[2],
            "education": user[3],
            "address": user[4],
            "social_url": user[5]
        }
        if remember:
            session.permanent = True
        return redirect("/dashboard")
    else:
        return "Invalid Login"

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect("/")
    return render_template("dashboard.html", user=session["user"])

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
