from flask import render_template_string


class CustomButton:
    def __init__(self, label, color, size):
        self.label = label
        self.color = color
        self.size = size

    def render(self):
        button_template = '''
        <button type="submit"
                style="background-color: {{ color }}; font-size: {{ size }};">
            {{ label }}
        </button>
        '''
        return render_template_string(
            button_template,
            label=self.label,
            color=self.color,
            size=self.size
        )