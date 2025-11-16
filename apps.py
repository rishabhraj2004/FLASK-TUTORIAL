from flask import Flask, request

app = Flask(__name__)  

@app.route('/')
def home():
    return "Hello,  This is my first flask app!"          

@app.route('/about')
def about():   
   return "all about our app and its features."

@app.route('/contact')
def contact():
    return "contact us 24/7, we available for you."



@ app.route("/submit", methods=["GET", "POST"])
def submit():
  if request.method == "POSt":
     return " you send data"
  else:
     return "you are only viewing this form"
  


if __name__ == "__main__":
    app.run(debug=True)