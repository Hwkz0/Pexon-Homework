from interface.general_components.button.custom_button import CustomButton
from interface.general_components.dropdown.custom_dropdown import CustomDropdown
from interface.general_components.input.custom_input_box import CustomInputBox
from interface.general_components.label.custom_label import CustomLabel
from interface.general_components.structured_data.table.custom_table_display import (
    CustomTableDisplay,
)
from interface.pages.main_page.handlers.certifications_table_display_handler import (
    CertificationsTableDisplayHandler,
)
from interface.pages.main_page.handlers.users_dropdown_selector_handler import (
    UsersDropdownSelectorHandler,
)


class MainPage:
    def __init__(self):
        self.label = CustomLabel(
            "Hello Pexonian, enter your certifications here!",
            "Black",
            "14px"
        )

        self.input = CustomInputBox(
            "Write certification name",
            "200px",
            "30px",
            "certification_name"
        )

        self.button = CustomButton("Save", "Blue", "16px")

        table_handler = CertificationsTableDisplayHandler()
        dropdown_handler = UsersDropdownSelectorHandler()

        self.dropdown = CustomDropdown(
            name="user_id",
            options=dropdown_handler.get_user_options()
        )

        self.table = CustomTableDisplay(
            table_handler.get_table_data(),
            ["User Name", "Certification Name", "Created At", "Updated At"]
        )

    def render(self):
        return (
            f"{self.label.render()} </br>"
            f'<form method="POST" action="/certifications">'
            f"{self.input.render()}"
            f"{self.dropdown.render()}"
            f"{self.button.render()}"
            f"</form>"
            f"</br>{self.table.render()}"
        )