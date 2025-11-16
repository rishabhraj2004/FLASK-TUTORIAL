from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/submit", methods=["POST"])
def subit():
    username = request.form.get("username")
    password = request.form.get("password")

    """if username == "rishu" and password == "pass":
        return render_template("welcome.html", name = username)"""
    

    valid_users = {
        'rishu': 'pass',
        'admin' : '123',
        'nik' : 'raj'

    }

    if username in valid_users and password == valid_users[username]:
        return render_template("welcome.html", name=username)

     




    else:
        return "Invalid Credentials! Please try again." 


if __name__ == "__main__":
    app.run(debug=True)