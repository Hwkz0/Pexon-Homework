from services.certifications.certifications_service import CertificationsService
from services.users.users_service import UsersService
from utils.consts.FILE_PATH_STORAGE_CONSTS import (
    FILE_PATH_CERTIFICATIONS,
    FILE_PATH_USERS,
)


class CertificationsTableDisplayHandler:
    def __init__(self):
        self.users_service = UsersService(FILE_PATH_USERS)
        self.certifications_service = CertificationsService(FILE_PATH_CERTIFICATIONS)

    def get_table_data(self):
        users = self.users_service.get_users()
        certifications = self.certifications_service.get_certifications()

        users_map = {
            user.user_id: user.user_name
            for user in users
        }

        return [
            [
                users_map[certification.user_id],
                certification.certification_name,
                certification.created_at,
                certification.updated_at
            ]
            for certification in certifications
            if certification.user_id in users_map
        ]