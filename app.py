from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route("/", methods=["GET","POST"])
def index():

    if request.method == "POST":
        firstName = request.form["first_name"]
        lastName = request.form["last_name"]
        email = request.form["email"]
        problemType = request.form["problem"]
        problemDesc = request.form["description"]
        priority = "High" # PLACEHOLDER
        status = "In Progress"

        with sqlite3.connect("main.db") as tickets:
            cursor = tickets.cursor()
            cursor.execute("INSERT INTO tickets \
            (first_name,last_name,email,problem_type,problem_desc,priority,status) VALUES (?,?,?,?,?,?,?)", 
            (firstName,lastName,email,problemType,problemDesc,priority,status))
            tickets.commit()

    return render_template("index.html")

@app.route("/tickets")
def tickets():

    with sqlite3.connect("main.db") as search:
        cursor = search.cursor()
        cursor.execute("SELECT * FROM tickets")

        results = cursor.fetchall()
    search.close()

    return render_template("tickets.html", tickets=results)

@app.route("/help")
def help():
    return render_template("help.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/reply")
def reply():
    return render_template("reply.html")

if __name__ == '__main__':
    app.run(debug=True)