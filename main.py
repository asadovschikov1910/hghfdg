from flask import Flask, render_template, request,redirect
import sqlite3


con = sqlite3.connect("dataBase.db", check_same_thread=False)
cursor = con.cursor()

# cursor.execute("""
# create table phone_book
# (
#     id integer primary key autoincrement,
#     user_name Text,
#     number Text
# )
# """)

app = Flask(__name__)

@app.route("/")
def main():
    return render_template("home.html")

@app.route("/find/name")
def find_name_form():
    return render_template("find_name.html")

@app.route("/find/name",methods=['post'])
def find_name_valid():
    search_name = request.form.get("name_input")
    query = cursor.execute(f"""
        select * from phone_book
        where user_name = '{search_name}'
    """)
    human = query.fetchall()
    if len(human) == 0:
        return render_template("error.html")
    else:
        return render_template("find_result.html",humans=human)

@app.route("/all")
def all():
    p = cursor.execute("select * from phone_book").fetchall()
    return render_template("all.html",phones=p)

@app.route("/add")
def add_form():
    return render_template("add.html")


@app.route("/add/valid")
def add_valid():
    name = request.args.get("name_input")
    number = request.args.get("number_input")
    cursor.execute(f"""
        insert into phone_book
        (user_name,number)
        values
        ('{name}','{number}')
    """)
    return redirect("/")


app.run(debug=True)