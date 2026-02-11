from sqlalchemy import text
from rich.console import Console
from rich.table import Table

console = Console()

def category_report(session):
    sql = """
    SELECT c.name, SUM(e.amount)
    FROM categories c
    JOIN expenses e ON c.id = e.category_id
    GROUP BY c.name;
    """
    rows = session.execute(text(sql)).fetchall()

    if not rows:
        console.print("[italic]No expenses found.[/]")
        return

    table = Table(title="Category Report")
    table.add_column("Category", style="cyan", no_wrap=True)
    table.add_column("Total Amount", justify="right", style="magenta")

    for r in rows:
        table.add_row(r[0], f"{r[1]:.2f}")

    console.print(table)

