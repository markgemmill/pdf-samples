"""
This is a more complex example that would be usable for something like a
invoice. We have the following parts:

  * A first page that would have the title banner.
  * Middle pages that do not have the title banner.
  * A final page where the last of the flowing content is written.
  * A final summary page.

"""

from pathlib import Path
from reportlab.platypus import (
    BaseDocTemplate,
    PageTemplate,
    Frame,
    Spacer,
    Flowable,
    NextPageTemplate,
    PageBreak,
    ActionFlowable,
)

from reportlab.pdfgen.canvas import Canvas
from ..tools import _in, letter_landscape, preserve_state, letter_width
from ..common import sample_file

margin = _in(0.5)


class Record(Flowable):
    text: str

    def __init__(self, text):
        self.text = text
        super().__init__()

    def draw(self):
        with preserve_state(self.canv) as c:
            c.setFont("Courier", 10)
            c.drawString(0, 0, self.text)

    def wrap(self, available_width: float, available_height: float):
        self.height = _in(0.2)
        self.width = _in(3)
        return self.width, self.height


class FirstPage(PageTemplate):
    def __init__(self):
        super().__init__()
        self.frames.append(Frame(_in(2), _in(2), _in(8), _in(4), showBoundary=True))

    def beforeDrawPage(self, canv: Canvas, doc: "DocumentTemplate") -> None:
        with preserve_state(canv):
            canv.setFont("Helvetica", 12)
            canv.drawCentredString(letter_width / 2, _in(0.5), "ITS A THING!")
            canv.drawRightString(letter_width - _in(0.5), _in(0.5), f"page {doc.page}")


class SecondPage(PageTemplate):
    """
    Second page draws both the middle range of pages, as well
    as the final page with the last of the flowable content.

    """

    def __init__(self):
        super().__init__(id="remaining_pages")
        self.frames.append(Frame(_in(2), _in(2), _in(8), _in(4), showBoundary=True))

    def draw_page(self, canv: Canvas, doc: BaseDocTemplate):
        with preserve_state(canv):
            canv.setFont("Helvetica", 12)
            canv.drawCentredString(letter_width / 2, _in(7.5), "THAT'S THE THING!")
            canv.drawRightString(letter_width - _in(0.5), _in(7.5), f"page {doc.page}")

    def draw_last_page(self, canv: Canvas, doc: "DocumentTemplate"):
        with preserve_state(canv):
            canv.setFont("Helvetica", 12)
            canv.drawCentredString(
                letter_width / 2, _in(7.5), "THAT'S THE END OF THE THING!"
            )
            canv.drawCentredString(letter_width / 2, _in(7.2), "TA-DA!")
            canv.drawRightString(letter_width - _in(0.5), _in(7.5), f"page {doc.page}")

    def afterDrawPage(self, canv: Canvas, doc: "DocumentTemplate") -> None:
        """
        We rely on our custom action to set the flag on the document
        to alert us whether we are at the end of our flowables or not.

        This is why we draw the template in 'afterDrawPage'.

        """
        if doc.end_of_flow:
            self.draw_last_page(canv, doc)
            doc.handle_set_end_of_flow(False)
        else:
            self.draw_page(canv, doc)


class SummaryPage(PageTemplate):
    def __init__(self):
        super().__init__(id="summary_page")
        self.frames.append(Frame(_in(2), _in(2), _in(8), _in(4), showBoundary=True))

    def beforeDrawPage(self, canv: Canvas, doc: BaseDocTemplate) -> None:
        with preserve_state(canv):
            canv.setFont("Helvetica", 18)
            canv.drawCentredString(letter_width / 2, _in(7.5), "ALL THINGS SUMMARIZED!")
            canv.drawRightString(letter_width - _in(0.5), _in(7.5), "final page")


class FlowEndAction(ActionFlowable):
    """
    Sets flag on the document to alert us that the flowable has completed.

    """

    def __init__(self):
        super().__init__(action=["set_end_of_flow"])


class DocumentTemplate(BaseDocTemplate):
    def __init__(self, filename: Path):
        super().__init__(
            str(filename),
            pagesize=letter_landscape,
            leftMargin=margin,
            rightMargin=margin,
            topMargin=margin,
            bottomMargin=margin,
        )

        self.subject = "TEST DOCUMENT"
        self.title = "Test Document"
        self.author = "Mark Gemmill"
        self.producer = "Mark Gemmill"
        self.creator = "Mark Gemmill"
        self.end_of_flow = False

        super().addPageTemplates(FirstPage())
        super().addPageTemplates(SecondPage())
        super().addPageTemplates(SummaryPage())

    def handle_set_end_of_flow(self, end_of_flow=True):
        self.end_of_flow = end_of_flow

    def handle_pageBegin(self):
        # self._handle_pageBegin()
        super().handle_pageBegin()
        self._handle_nextPageTemplate("remaining_pages")

    def create_pdf(self):
        # doc = DocumentTemplate(Path(f"example_{datetime.now():%Y-%m-%d-%H%M%S}.pdf"))
        story = []
        for i in range(100):
            text = f"A line of randomish test {i}. "
            p = Record(text)
            story.append(p)
            story.append(Spacer(1, _in(0.2)))

        story.append(FlowEndAction())
        story.append(NextPageTemplate("summary_page"))
        story.append(PageBreak())
        story.append(Record("Last page summary info"))

        self.build(story)


def main() -> Path:
    filename = sample_file("full")

    doc = DocumentTemplate(filename)
    doc.create_pdf()

    return filename
