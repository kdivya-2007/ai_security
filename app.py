from flask import Flask ,redirect,url_for ,render_template
from testmodel import recognize_user
app=Flask(__name__)
@app.route("/")
def home():
    return render_template("login.html")
@app.route("/scan")
def run_scan():
    if  recognize_user():
        return  redirect(url_for("dashboard"))
    else:
        return "access denied" 
@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")
if __name__=="__main__":
    app.run()