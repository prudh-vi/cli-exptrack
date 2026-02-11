from db.database import Base, engine, SessionLocal
from modules.expenses import add_expense, update_expense, delete_expense
from modules.reports import category_report
from modules.budgets import set_budget, check_budget
from modules.search import search_by_date
from datetime import datetime

Base.metadata.create_all(bind=engine)


from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt

console = Console()

def main():
    session = SessionLocal()

    while True:
        menu_text = (
            "[bold cyan]1.[/] ➕ Add Expense\n"
            "[bold cyan]2.[/] ✏️  Update Expense\n"
            "[bold cyan]3.[/] ❌ Delete Expense\n"
            "[bold cyan]4.[/] 📊 Category Report\n"
            "[bold cyan]5.[/] 💰 Set Budget\n"
            "[bold cyan]6.[/] 📉 Check Budget\n"
            "[bold cyan]7.[/] 🔍 Search by Date\n"
            "[bold cyan]0.[/] 🚪 Exit"
        )
        
        console.print(Panel(menu_text, title="[bold green]FinTrack Pro[/]", expand=False))

        ch = Prompt.ask("Enter choice", choices=["1", "2", "3", "4", "5", "6", "7", "0"])

        if ch == "1":
            title = Prompt.ask("Title")
            amount = float(Prompt.ask("Amount"))
            date_str = Prompt.ask("Date (YYYY-MM-DD)")
            date = datetime.strptime(date_str, "%Y-%m-%d")
            category = Prompt.ask("Category")
            add_expense(session, title, amount, date, category)

        elif ch == "2":
            eid = int(Prompt.ask("Expense ID"))
            title = Prompt.ask("New Title (blank=skip)", default="")
            amount = Prompt.ask("New Amount (blank=skip)", default="")
            update_expense(session, eid,
                           title if title else None,
                           float(amount) if amount else None)

        elif ch == "3":
            eid = int(Prompt.ask("Expense ID"))
            delete_expense(session, eid)

        elif ch == "4":
            category_report(session)

        elif ch == "5":
            month = Prompt.ask("Month (1-12)")
            limit = float(Prompt.ask("Limit"))
            set_budget(session, month, limit)

        elif ch == "6":
            month = Prompt.ask("Month (1-12)")
            check_budget(session, month)

        elif ch == "7":
            date = Prompt.ask("Date (YYYY-MM-DD)")
            search_by_date(session, date)

        elif ch == "0":
            console.print("[bold yellow]Goodbye![/]")
            break


    session.close()


if __name__ == "__main__":
    main()
