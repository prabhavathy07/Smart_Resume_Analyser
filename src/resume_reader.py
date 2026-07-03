from PyPDF2 import PdfReader

def read_resume(file):

    if file.filename.endswith(".txt"):

        resume = file.read().decode("utf-8")

        return resume

    elif file.filename.endswith(".pdf"):

        reader = PdfReader(file)

        resume = ""

        for page in reader.pages:

            resume += page.extract_text()

        return resume

    else:

        return ""