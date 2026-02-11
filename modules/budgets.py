from db.models import Budget, Expense
from sqlalchemy import extract, func
from rich.console import Console
from rich.panel import Panel

console = Console()

def set_budget(session, month, limit):
    b = Budget(month=month, limit=limit)
    session.add(b)
    session.commit()
    console.print(f"[bold green]💰 Budget for month {month} set to {limit:.2f}[/]")


def check_budget(session, month):
    budget = session.query(Budget).filter_by(month=month).first()
    if not budget:
        console.print("[yellow]⚠️  No budget set for this month.[/]")
        return

    spent = (
        session.query(func.sum(Expense.amount))
        .filter(extract('month', Expense.date) == int(month))
        .scalar()
    ) or 0

    status_color = "green" if spent <= budget.limit else "red"
    status_msg = "✅ Within Budget" if spent <= budget.limit else "❌ Budget Exceeded!"

    content = (
        f"Month: {month}\n"
        f"Limit: {budget.limit:.2f}\n"
        f"Spent: {spent:.2f}\n"
        f"Status: [{status_color}]{status_msg}[/{status_color}]"
    )
    
    console.print(Panel(content, title="Budget Status"))

    if spent > budget.limit:
        console.print("[bold red]⚠️  ALERT: You have exceeded your budget![/]")

