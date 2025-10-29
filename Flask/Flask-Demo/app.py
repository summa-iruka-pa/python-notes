from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return "Hello vishwa roy !!!"
@app.route('/summa')
def summa():
    return "summa !"
@app.route("/<string>")
def show(string):
    return f"{string}"
@app.route("/<int:id>")
def showId(id):
    return f"{id}"
@app.errorhandler(404)
def page_not_found(e):
    return f"page not found : {e}"
if __name__ == "__main__":
    app.run(debug=True ,port = 9999 )