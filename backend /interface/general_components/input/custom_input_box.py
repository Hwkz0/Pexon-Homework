from flask import render_template_string

class CustomInputBox:
    def __init__(self, placeholder, width, height):
        self.placeholder = placeholder
        self.width = width
        self.height = height

    def render(self):
        input_box_template = '''
        <input type="text" placeholder="{{ placeholder }}" style="width: {{ width }}; height: {{ height }};">
        '''
        return render_template_string(input_box_template, placeholder=self.placeholder, width=self.width, height=self.height)