import openpyxl
book = openpyxl.load_workbook("/Users/vrushabpatil/Downloads/testing.xlsx")
sheet = book.active
cell = sheet.cell(row=1, column=2)
#print(cell.value)
sheet.cell(row=2, column=2).value = "Vrushab"
sheet.cell(row=2,column=3).value ="patil"

'''print(sheet.cell(row=2, column=2).value)
print(sheet.cell(row=2, column=3).value)
print(sheet.max_row)
print(sheet.max_column) '''

dict = {}
for i in range(1, sheet.max_row+1):
    if sheet.cell(row=i, column=1).value == "testcase2":
        for j in range(1, sheet.max_column+1):
            dict[sheet.cell(row=1, column=j).value]=sheet.cell(row=i,column =j).value
        print()
print(dict)