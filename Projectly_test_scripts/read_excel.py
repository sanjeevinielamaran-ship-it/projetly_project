import openpyxl
def read_data(path,sheetname,row_no,col_no):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook[sheetname]
    return sheet.cell(row_no,col_no).value