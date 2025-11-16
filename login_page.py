from flask import Flask, request, redirect, url_for, session, Response


app = Flask(__name__)
app.secret_key="supersecret" #needed for flask so that secuely session ko use kar paee 

#homepage login page
@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if username == "admin" and password == "123":
            session["user"] = username #store in session
            return redirect(url_for("welcome"))
        
        else:
            return Response("invalid credentials. Try again", mimetype="text/plain")
            #text/html mai by default bhejta hai browser ko isko html mai nhi bhejna hai isliye mimetype use kiya hai

    return '''
        <h2>Login Page</h2>
        <form method="POST">
            Username: <input type="text" name="username"><br>
            Password: <input type="password" name="password"><br>
            <input type="submit" value="Login">
            </form>
        '''










# welcome page(after login)
@app.route("/welcome")
def welcome():
    if "user" in session:
        username = session["user"]
        return f'''
        <h2>Welcome, {session["user"]}!</h2><br>
        <a href={url_for('logou')}>logout</a>"
    '''
    return redirect(url_for("login"))





#logout page
@app.route("/logout")
def logou():
    session.pop("user", None) #remove user from session
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)