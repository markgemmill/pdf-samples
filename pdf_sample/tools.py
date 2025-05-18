from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.units import inch
from reportlab.lib.pagesizes import letter
from contextlib import contextmanager


letter_width, letter_height = letter

letter_landscape = (letter_height, letter_width)


def _in(value: float) -> float:
    return value * inch


@contextmanager
def preserve_state(c: Canvas):
    c.saveState()
    yield c
    c.restoreState()
