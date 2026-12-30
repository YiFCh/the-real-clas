from io import BytesIO
from docx import Document
from pypdf import PdfReader
from reportlab.pdfgen.canvas import Canvas


def pdf(data):
    rows = []
    for number, page in enumerate(PdfReader(data).pages,1):
        text = page.extract_text().strip()
        rows.append([number,text or "待识别"])
    return rows


def word(data):
    heading = ""
    rows = []
    doc = Document(data)
    for p in doc.paragraphs:
        if p.style.name.startswith("Heading"):
            heading = p.text
        elif p.text.strip():
            rows.append([heading,p.text])
    for table in doc.tables:
        for row in table.rows:
            cells = []
            for cell in row.cells:
                cells.append(cell.text)
            rows.append(["表格待核对",cells])
    return rows


def fixtures():
    a = BytesIO()
    canvas = Canvas(a)
    canvas.drawString(36,700,"N2: 7 days")
    canvas.showPage()
    canvas.showPage()
    canvas.save()
    a.seek(0)
    b = BytesIO()
    doc = Document()
    doc.add_heading("退货",1)
    doc.add_paragraph("未拆封商品签收后7天内可退货。")
    doc.add_table(1,2).cell(0,1).text="7天"
    doc.save(b)
    b.seek(0)
    return [a,b]


if __name__ == "__main__":
    files = fixtures()
    print(pdf(files[0]),word(files[1]))
