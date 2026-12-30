from flask import render_template_string


class CustomDropdown:
    def __init__(self, name, options, placeholder="Select user", width="200px"):
        self.name = name
        self.options = options
        self.placeholder = placeholder
        self.width = width

    def render(self):
        dropdown_template = '''
        <select name="{{ name }}" style="width: {{ width }};">
            <option value="" disabled selected>{{ placeholder }}</option>

            {% for option in options %}
                <option value="{{ option['value'] }}">
                    {{ option['label'] }}
                </option>
            {% endfor %}
        </select>
        '''

        return render_template_string(
            dropdown_template,
            name=self.name,
            options=self.options,
            placeholder=self.placeholder,
            width=self.width
        )
        