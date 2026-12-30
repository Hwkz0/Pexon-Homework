from flask import Flask

from interface.general_components.button.custom_button import CustomButton
from interface.general_components.input.custom_input_box import CustomInputBox
from interface.general_components.label.custom_label import CustomLabel
from interface.general_components.structured_data.table.custom_table_display import CustomTableDisplay

app = Flask(__name__)

@app.route("/")
def hello_world():
    input = CustomInputBox("Enter text here", "200px", "30px")
    button = CustomButton("Submit", "Green", "16px")
    label = CustomLabel("This is a custom label", "Blue", "14px")
    table = CustomTableDisplay([["John", "Doe"], ["Jane", "Smith"]], ["First Name", "Last Name"])
    return f"{input.render()} {button.render()} {label.render()} {table.render()}"

app.run(debug=True)