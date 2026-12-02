from flask import Flask, render_template, request, url_for, redirect
from flask_login import login_required, logout_user, current_user
from database import init_db, try_load_table, try_insert_into_table, try_update_table
from auth import init_login_manager, validate_staff
import operator as op
import json

##########
"""
Global variables, configurations and init functions
"""
##########

app = Flask(__name__, instance_relative_config=True)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///main.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config["SECRET_KEY"] = "testkey"

init_db(app)
init_login_manager(app)

user = current_user

##########
"""
app-routes - these handle page-specific logic and redirecting
"""
##########

@app.route("/", methods=["GET","POST"])
def index():

    if request.method == "POST":

        priorityDict = {
            "High" : ["Technical issue"],
            "Medium": ["Login issue"],
            "Low": ["Other"]
        }

        firstName = request.form.get("first_name")
        lastName = request.form.get("last_name")
        email = request.form.get("email")
        problemType = request.form.get("problem")
        problemDesc = request.form.get("description")
        problem = request.form.get("problem")

        ticketEmail = request.form.get("ticket_email")

        if None not in {firstName,lastName,email,problemType,problemDesc,problem}:
            
            priority = [key for key,value in priorityDict.items() if problem in value][0]

            try_insert_into_table("tickets",
                                {
                                    "first_name" : firstName,
                                    "last_name" : lastName,
                                    "email" : email,
                                    "problem_type" : problemType,
                                    "problem_desc" : problemDesc,
                                    "priority" : priority,
                                    "status" : "Open"
                                    })

        if ticketEmail != None:

            ticketData = try_load_table("tickets", { "email" : ticketEmail})
            return render_template("index.html", user=user, tickets=ticketData)

    return render_template("index.html", user=user, tickets=None)

@app.route("/login", methods=["GET","POST"])
def login():

    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        staffData = try_load_table("staff", { "email" : email })
        staffValid = validate_staff(staffData[0], password) if staffData != [] else False

        if staffValid:
            return redirect(url_for("tickets"))

        return render_template("login.html", user=user, error="Invalid email or password")

    return render_template("login.html", user=user)

@app.route("/help")
def help():
    return render_template("help.html", user=user)

##########
"""
login-required app-routes - these are pages that are accessed by ticket staff
"""
##########

@app.route("/tickets", methods=["GET","POST"])
@login_required
def tickets():

    ## have to convert the request forms into json, since jinja returns everything as a string by default when using .get()
    condition = None
    operator = op.eq
    if request.method == "POST":
        if request.form.get("open_ticket") != None:
            condition=json.loads(request.form.get("open_ticket"))
        if request.form.get("assigned_self") != None:
            condition=json.loads(request.form.get("assigned_self"))
        if request.form.get("assigned_other") != None:
            condition=json.loads(request.form.get("assigned_other"))
            operator = op.ne

    ticketsData = try_load_table("tickets", condition, operator)

    if ticketsData != None:
        return render_template("tickets.html", user=user, tickets=ticketsData)
    
@app.route("/reply", methods=["GET","POST"])
@login_required
def reply():

    ticketID = request.args.get("ticketID")

    if request.method == "POST":
        if request.form.get("new_comment") != None:
            commentContent = request.form.get("new_comment")

            try_insert_into_table("comments", 
                                {
                                    "ticketID" : ticketID,
                                    "staffEmail" : user.email,
                                    "content" : commentContent
                                })

        if request.form.get("status") != None:
            newStatus = request.form.get("status")

            try_update_table("tickets", 
                             {"id" : ticketID},
                             {"status" : newStatus})

        if request.form.get("priority") != None:
            newPriority = request.form.get("priority")
        
            try_update_table("tickets", 
                             {"id" : ticketID},
                             {"priority" : newPriority})

        if request.form.get("assigned") != None:
            assignedForm = request.form.get("assigned")
            newAssigned = assignedForm if assignedForm != "None" else None ## have to do it this way, since its retrieved as a str
        
            try_update_table("tickets", 
                             {"id" : ticketID},
                             {"assigned_staff" : newAssigned})

    ticketData = try_load_table("tickets", {"id" : ticketID})
    commentsData = try_load_table("comments", {"ticketID" : ticketID})
    staffData = try_load_table("staff")

    return render_template("reply.html", user=user, ticket=ticketData[0], comments=commentsData, staffList=staffData)

@app.route("/logout")
@login_required
def logout():
    
    logout_user()
    return redirect(url_for("login"))

if __name__ == '__main__':
    app.run()