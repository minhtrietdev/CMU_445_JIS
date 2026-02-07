from flask import Flask, render_template
from lazada import get_lazada_data
from tiki import get_tiki_data

app = Flask(__name__)

@app.route("/")
def home():
   
    lazada_data = get_lazada_data()
    tiki_data = get_tiki_data()
    total_products = lazada_data + tiki_data

   
    return render_template("hoc.html", products=total_products)


if __name__ == "__main__":
    app.run(debug=True)