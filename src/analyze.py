"""Answer the business questions and build the dashboard.

Run after src.load:  python -m src.analyze
"""
import json
import sqlite3

import pandas as pd

from .load import DB, ROOT


def queries(text: str) -> list:
    return [q.strip() for q in text.split(";") if q.strip()]


def main() -> None:
    with sqlite3.connect(DB) as con:
        con.executescript((ROOT / "sql" / "views.sql").read_text())
        for query in queries((ROOT / "sql" / "questions.sql").read_text()):
            print(query.splitlines()[0])
            print(pd.read_sql(query, con).to_string(index=False), "\n")
        # Small summary tables that the dashboard can filter in the browser.
        sales = pd.read_sql("""
            SELECT d.month, d.state, p.category, ROUND(SUM(i.price), 2) AS revenue
            FROM delivered d JOIN order_items i USING (order_id) JOIN products p USING (product_id)
            GROUP BY 1, 2, 3""", con)
        orders = pd.read_sql("""
            SELECT month, state, COUNT(*) AS n,
                   SUM(late = 1) AS late, SUM(late IS NOT NULL) AS timed,
                   SUM(CASE WHEN late = 1 THEN score END) AS late_sum,
                   COUNT(CASE WHEN late = 1 THEN score END) AS late_n,
                   SUM(CASE WHEN late = 0 THEN score END) AS ok_sum,
                   COUNT(CASE WHEN late = 0 THEN score END) AS ok_n
            FROM delivered GROUP BY 1, 2""", con).fillna(0)
    data = {"sales": sales.values.tolist(), "orders": orders.values.tolist()}
    template = (ROOT / "dashboard" / "template.html").read_text(encoding="utf-8")
    page = template.replace("__DATA__", json.dumps(data, separators=(",", ":")))
    (ROOT / "dashboard" / "index.html").write_text(page, encoding="utf-8")
    print("Dashboard written to dashboard/index.html")


if __name__ == "__main__":
    main()
