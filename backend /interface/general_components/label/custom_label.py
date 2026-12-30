from flask import render_template_string


class CustomLabel:
    def __init__(self, text, color, font_size):
        self.text = text
        self.color = color
        self.font_size = font_size

    def render(self):
        label_template = '''
        <label style="color: {{ color }}; font-size: {{ font_size }};">
            {{ text }}
        </label>
        '''
        return render_template_string(label_template, text=self.text, color=self.color, font_size=self.font_size)