import openpyxl


# xlsx write data 
class WriteData:
    def __init__(self, data, file_path):
        self.data = data
        self.file_path = file_path

    def write_to_xlsx(self):

        workbook = openpyxl.Workbook()
        sheet = workbook.active

        for row in self.data:
            sheet.append(row)

        workbook.save(self.file_path)