import openpyxl


# xlsx read data
class ReadData:
    def __init__(self, file_path):
        self.file_path = file_path

    def read_from_xlsx(self):
        workbook = openpyxl.load_workbook(self.file_path)
        sheet = workbook.active

        data = []
        for row in sheet.iter_rows(values_only=True):
            data.append(row)

        return data