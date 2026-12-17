"""Create the fictional report used by the extraction example (requires reportlab)."""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib import colors

output = Path(__file__).with_name("sample.pdf")
pdf = canvas.Canvas(str(output), pagesize=(612, 792), invariant=1)
pdf.setTitle("Northstar Components quarterly financial report - fictional sample")
pdf.setAuthor("IvyTools")
for page in range(1, 5):
    pdf.setFont("Helvetica", 10)
    pdf.drawString(48, 755, "Northstar Components | Quarterly financial report | Fictional sample")
    pdf.setFont("Helvetica-Bold", 21)
    pdf.drawString(48, 699, ["Business performance", "Regional performance", "Cash flow summary", "Management outlook"][page-1])
    pdf.setFont("Helvetica", 11)
    pdf.drawString(48, 673, f"Reporting quarter {page} - amounts in USD")
    xs = [48, 240, 408, 564]
    top, height = 630, 34
    rows = [
        ["Business line", "Revenue", "Operating margin"],
        ["Cloud services", "12,450,000.00 USD", "18.4%"],
        ["Support services", "3,150,000.00 USD", "12.1%"],
        ["Hardware sales", "1,800,000.00 USD", "9.6%"],
        ["Total", "17,400,000.00 USD", "16.35%"],
    ]
    pdf.setFillColor(colors.HexColor("#e8eff3"))
    pdf.rect(xs[0], top-height, xs[-1]-xs[0], height, fill=1, stroke=0)
    pdf.setFillColor(colors.black)
    for row, cells in enumerate(rows):
        pdf.setFont("Helvetica-Bold" if row == 0 or row == len(rows)-1 else "Helvetica", 10)
        for col, text in enumerate(cells):
            pdf.drawString(xs[col]+8, top-row*height-22, text)
    pdf.setStrokeColor(colors.HexColor("#97a6af"))
    pdf.setLineWidth(0.6)
    for x in xs:
        pdf.line(x, top, x, top-len(rows)*height)
    for row in range(len(rows)+1):
        y = top-row*height
        pdf.line(xs[0], y, xs[-1], y)
    if page == 3:
        pdf.setFont("Helvetica", 11)
        pdf.drawString(48, 430, "Operating cash flow")
        pdf.drawString(300, 430, "2,180,000.00 USD")
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(48, 400, "Review summary")
    pdf.setFont("Helvetica", 11)
    pdf.drawString(48, 375, "Cloud services remain the largest source of revenue.")
    pdf.drawString(48, 357, "Management is monitoring costs and customer retention.")
    pdf.setFont("Helvetica-Bold", 15)
    pdf.drawString(48, 304, f"Quarter {page} outlook")
    pdf.setFont("Helvetica", 11)
    pdf.drawString(48, 279, f"The operations team has completed planning for quarter {page % 4 + 1}.")
    pdf.drawString(48, 261, "This report and all company figures are invented for this example.")
    pdf.setFont("Helvetica", 9)
    pdf.drawString(48, 35, f"Northstar Components - fictional report | Page {page}")
    pdf.showPage()
pdf.save()
print(output)
