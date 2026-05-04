
from pypdf import PdfReader

def check():
    pverif = []
    x = int(input("Enter how many PDFs to check: "))
    for i in range(x):
        enter = input(f"Enter your PDF name {i+1}: ")
        pverif.append(enter)

    for i in pverif:
        reader = PdfReader(i)
        print("Pages in your PDF:", len(reader.pages))

    return pverif


def headings(p):
    for pdf in p:
        reader = PdfReader(pdf)
        page = reader.pages[0]
        text = page.extract_text()
        print(text)


def fullp(p):
    for pdf in p:
        reader = PdfReader(pdf)
        for page in reader.pages:
            text = page.extract_text()
            print(text)


x = input("Enter 0 to verify PDFs, 1 to skip: ")
if x == '0':
    p = check()
else:
    print("Ok")
    p = []   # ✅ IMPORTANT


a = int(input("Enter 1 to see headings, 0 to skip: "))
if a == 1:
    headings(p)
else:
    print("Ok")


full = int(input("Enter 1 to see full PDF, 0 to skip: "))
if full == 1:
    fullp(p)   # ✅ correct function call
else:
    print("Ok")
