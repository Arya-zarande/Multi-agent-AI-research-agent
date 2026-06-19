from fpdf import FPDF


def generate_pdf(title, content):

    # Remove problematic Unicode characters
    content = content.replace("—", "-")
    content = content.replace("–", "-")
    content = content.replace("•", "*")
    content = content.replace(""", '"')
    content = content.replace(""", '"')
    content = content.replace("'", "'")
    content = content.replace("'", "'")

    pdf = FPDF()

    pdf.add_page()

    pdf.set_font("Arial", "B", 16)
    pdf.cell(0, 10, title, ln=True)

    pdf.ln(10)

    pdf.set_font("Arial", size=12)
    pdf.multi_cell(0, 8, content)

    filename = f"{title.replace(' ', '_')}.pdf"

    pdf.output(filename)

    return filename