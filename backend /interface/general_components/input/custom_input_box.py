from flask import render_template_string


class CustomInputBox:
    def __init__(self, placeholder, width, height, name):
        self.placeholder = placeholder
        self.width = width
        self.height = height
        self.name = name

    def render(self):
        input_box_template = '''
        <input
            type="text"
            name="{{ name }}"
            placeholder="{{ placeholder }}"
            style="width: {{ width }}; height: {{ height }};"
        >
        '''

        return render_template_string(
            input_box_template,
            name=self.name,
            placeholder=self.placeholder,
            width=self.width,
            height=self.height
        )