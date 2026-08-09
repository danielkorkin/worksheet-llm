from datetime import datetime

from fpdf import FPDF

from objects_ws import Question


class PDF(FPDF):
    def __init__(self, worksheet_title):
        super().__init__()

        self.worksheet_title = worksheet_title

    def header(self):
        self.set_font("helvetica", style="B", size=12)
        self.cell(text=self.worksheet_title)
        self.ln(5)
        self.cell(text=datetime.now().strftime("%B %d, %Y"))
        self.ln(5)


def create_pdf(worksheet_title: str, questions: list[Question]) -> None:
    pdf = PDF(worksheet_title=worksheet_title)
    pdf.add_font("Helvetica", fname="Helvetica.ttf")
    pdf.add_page()
    pdf.set_font("Helvetica", size=12)

    for question in questions:
        pdf.cell(text=question.question, markdown=question.markdown)
        pdf.ln(question.space_needed_mm)
        print("Added another")
        print(question)

    pdf.output("out.pdf")
