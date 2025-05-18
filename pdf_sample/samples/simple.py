"""
A basic example of using a flowable to write text across
a series of pages.

This follows along the example in the reportlab documentation.

"""

from pathlib import Path
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.units import inch
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import letter
from ..common import sample_file

width, height = letter


def first_page(c: Canvas, doc: SimpleDocTemplate):
    c.saveState()
    c.setFont("Helvetica", 12)
    c.drawCentredString(width / 2, 0.5 * inch, "ITS A THING!")
    c.drawRightString(width - (0.5 * inch), 0.5 * inch, f"page {doc.page}")
    c.restoreState()


def main() -> Path:
    filepath = sample_file("simple")
    doc = SimpleDocTemplate(str(filepath))
    story = []
    for i in range(100):
        text = f"A line of randomish test {i}. " * 20
        p = Paragraph(text)
        story.append(p)
        story.append(Spacer(1, 0.2 * inch))
    doc.build(story, onFirstPage=first_page, onLaterPages=first_page)
    return filepath
