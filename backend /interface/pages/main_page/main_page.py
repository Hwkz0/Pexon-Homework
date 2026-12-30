from interface.general_components.button.custom_button import CustomButton
from interface.general_components.input.custom_input_box import CustomInputBox
from interface.general_components.label.custom_label import CustomLabel
from interface.general_components.structured_data.table.custom_table_display import CustomTableDisplay


class MainPage:
    def __init__(self):
        self.input = CustomInputBox("Write certification name", "200px", "30px")
        self.button = CustomButton("Save", "Blue", "16px")
        self.label = CustomLabel("Hello Pexonian, enter your certifications here!", "Black", "14px")
        self.table = CustomTableDisplay([["John", "Doe"], ["Jane", "Smith"]], ["First Name", "Last Name"])

    def render(self):
        return f"{self.label.render()} </br> {self.input.render()} {self.button.render()} </br> {self.table.render()}"