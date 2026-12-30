from database.parsing.read_data import ReadData
from models.model_users import Users


class UsersService:
    def __init__(self, file_path):
        self.reader = ReadData(file_path)

    def get_users(self):
        data = self.reader.read_from_xlsx()

        headers = [
            header.strip().lower().replace(" ", "_")
            for header in data[0]
        ]

        users = []

        for row in data[1:]:
            user_data = dict(zip(headers, row))
            users.append(Users(**user_data))

        return users