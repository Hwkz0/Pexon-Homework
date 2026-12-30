from interface.general_components.button.custom_button import CustomButton
from interface.general_components.input.custom_input_box import CustomInputBox
from interface.general_components.label.custom_label import CustomLabel
from interface.general_components.structured_data.table.custom_table_display import CustomTableDisplay

from services.users.users_service import UsersService
from services.certifications.certifications_service import CertificationsService

from utils.consts.FILE_PATH_STORAGE_CONSTS import (
    FILE_PATH_USERS,
    FILE_PATH_CERTIFICATIONS
)

class MainPage:
    def __init__(self):
        self.input = CustomInputBox("Write certification name", "200px", "30px")
        self.button = CustomButton("Save", "Blue", "16px")
        self.label = CustomLabel(
            "Hello Pexonian, enter your certifications here!",
            "Black",
            "14px"
        )

        users_service = UsersService(FILE_PATH_USERS)
        certifications_service = CertificationsService(FILE_PATH_CERTIFICATIONS)

        users = users_service.get_users()
        certifications = certifications_service.get_certifications()

        # Map users by user_id
        users_map = {
            user.user_id: user
            for user in users
        }

        table_data = []

        for certification in certifications:
            user = users_map.get(certification.user_id)

            if user:
                table_data.append([
                    user.user_name,
                    certification.certification_name,
                    certification.created_at,
                    certification.updated_at
                ])

        self.table = CustomTableDisplay(
            table_data,
            ["User Name", "Certification Name", "Created At", "Updated At"]
        )

    def render(self):
        return (
            f"{self.label.render()} </br> "
            f"{self.input.render()} "
            f"{self.button.render()} </br> "
            f"{self.table.render()}"
        )