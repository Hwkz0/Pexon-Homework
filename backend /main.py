from flask import Flask

from interface.pages.main_page.main_page import MainPage

app = Flask(__name__)

@app.route("/")
def hello_world():
    main_page = MainPage()
    return main_page.render()

app.run(debug=True)