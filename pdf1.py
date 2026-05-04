"""
p=check()
    a=int(input("enter to see sode headings 1-yes||no-0"))
    if a==1:
        headings(p)
        full=int(input("enter to  '1' or '0'see full youy pdf:"))
        if full==1:





full=int(input("enter to  '1' to see full youy pdf:"))
    if full==1:
        full_text=""
        for page in reader.pages:
            full_text+=page.extract_text()
        print(full_text)
    else:
        print("ok")







from pypdf import PdfReader

def check():
    pverif = []
    x = int(input("Enter how many PDFs to check: "))

    for i in range(x):
        name = input(f"Enter PDF name {i+1}: ")
        pverif.append(name)

    for pdf in pverif:
        reader = PdfReader(pdf)
        print(f"{pdf} has {len(reader.pages)} pages")

    return pverif


def headings(pdfs):
    for pdf in pdfs:
        reader = PdfReader(pdf)
        page = reader.pages[0]
        text = page.extract_text()
        print(f"\n--- Headings from {pdf} ---")
        print(text)


def fullp(pdfs):
    for pdf in pdfs:
        reader = PdfReader(pdf)
        print(f"\n--- Full text from {pdf} ---")

        for page in reader.pages:
            text = page.extract_text()
            print(text)


# -------- main --------
p = []

x = input("Verify PDFs? yes=0 | no=1: ")
if x == '0':
    p = check()
else:
    print("Skipped verification")

a = int(input("See headings? yes=1 | no=0: "))
if a == 1 and p:
    headings(p)
else:
    print("Done")
"""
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
