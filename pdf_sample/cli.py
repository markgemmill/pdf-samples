"""
pdf_sample
----------

Usage:
  pdf_sample run TEMPLATE
  pdf_sample list

Options:
  --help -h   Show this help.
  --version   Display version.

"""

from docopt import docopt
from rich.console import Console
from .samples import templates

console = Console()


def main():
    args = docopt(__doc__, version="v1.0")

    if args["list"]:
        console.print("PDF example options:")
        for name in templates.keys():
            console.print(f"  > [yellow]{name}[/yellow]")
        return

    if args["run"]:
        template_name = args["TEMPLATE"]
        if template_name.lower() in templates:
            filename = templates[template_name]()
            console.print(f"PDF generated: [yellow]{filename}[/yellow]")

        else:
            console.print(
                f"[magenta]No such pdf example as `{template_name}`[/magenta]"
            )
