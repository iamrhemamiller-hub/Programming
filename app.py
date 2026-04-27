from flask import Flask, request, render_template
import pandas as pd 
import mysql.connector

app = Flask(__name__)

# df = df.read_csv("Apple_data.csv")
# print(df)

#Connect to Database
db = mysql.connector.connect(
    hostname="localhost",
    user="root",
    password="root@Admin1",
    database="users"
)
cursor = db.cursor()

#Login Page
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form["email"]
        password = request.form["password"]

        query = ("SELECT * FROM users WHERE email=? AND password=?")
        value = (email, password)
        user = cursor.execute(query,value)
        df = db.fetchone()

        if user:
            return render_template("home.html")
        else:
            return "Invalid Input"
    return render_template("login.html")

#Signup Page
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]
        phone = request.form["phonenumber"]

        query = ("INSERT INTO users(username, email, password, phonenumber) VALUE (?, ?, ?, ?)")
        value = (username, email, password, phone)
        user = cursor.execute(query,value)
        df = db.commit()

        return render_template("login.html")
    else:
        return render_template("signup.html")

#Home Page
@app.route('/home')
def home():
    return render_template("home.html")

#Data Table
@app.route('/data', methods=['GET', 'POST'])
def data():
    df = df.read_csv("Apple_data.csv")

    data = [Product,Purchase_Year]
    data = df.dict(orient = "records")
    return render_template("data.html", apple=data)    



if __name__ == "__main__":
    app.run(debug=True)