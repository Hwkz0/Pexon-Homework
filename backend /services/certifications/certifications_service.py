from datetime import datetime

from database.parsing.read_data import ReadData
from database.parsing.write_data import WriteData
from models.model_certifications import Certifications


class CertificationsService:
    def __init__(self, file_path):
        self.file_path = file_path
        self.reader = ReadData(file_path)

    def get_certifications(self):
        data = self.reader.read_from_xlsx()

        if not data:
            return []

        headers = [
            str(header).strip().lower().replace(" ", "_")
            for header in data[0]
        ]

        return [
            Certifications(**dict(zip(headers, row)))
            for row in data[1:]
            if any(value is not None for value in row)
        ]

    def create_certification(self, certification_name, user_id):
        now = datetime.now()

        certification = Certifications(
            certification_name=certification_name,
            user_id=int(user_id),
            created_at=now,
            updated_at=now
        )

        certifications = self.get_certifications()
        certifications.append(certification)

        headers = list(vars(certification).keys())

        rows = [headers] + [
            list(vars(item).values())
            for item in certifications
        ]

        writer = WriteData(rows, self.file_path)
        writer.write_to_xlsx()

        return certification