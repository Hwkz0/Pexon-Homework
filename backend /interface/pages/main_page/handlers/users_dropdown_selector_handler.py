from services.users.users_service import UsersService
from utils.consts.FILE_PATH_STORAGE_CONSTS import FILE_PATH_USERS


class UsersDropdownSelectorHandler:
    def __init__(self):
        self.users_service = UsersService(FILE_PATH_USERS)

    def get_user_options(self):
        users = self.users_service.get_users()

        return [
            {
                "value": user.user_id,
                "label": user.user_name
            }
            for user in users
        ]