from database.parsing.read_data import ReadData
from models.model_certifications import Certifications

class CertificationsService:
    def __init__(self, file_path):
        self.reader = ReadData(file_path)

    def get_certifications(self):
        data = self.reader.read_from_xlsx()

        headers = [
            header.strip().lower().replace(" ", "_")
            for header in data[0]
        ]

        certifications = []

        for row in data[1:]:
            certification_data = dict(zip(headers, row))
            certifications.append(Certifications(**certification_data))

        return certifications