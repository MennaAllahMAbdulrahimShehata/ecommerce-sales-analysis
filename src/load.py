"""Download the Olist data, clean it and load it into SQLite.

Run from the project root:  python -m src.load
"""
import sqlite3
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA, DB = ROOT / "data", ROOT / "data" / "store.db"
BASE = "https://raw.githubusercontent.com/olist/work-at-olist-data/master/datasets/"


def fetch(name: str) -> pd.DataFrame:
    path = DATA / f"{name}.csv"
    if not path.exists():
        DATA.mkdir(exist_ok=True)
        pd.read_csv(BASE + f"{name}.csv", encoding="utf-8-sig", dtype=str).to_csv(path, index=False)
    return pd.read_csv(path)


def tables() -> dict:
    customers = fetch("olist_customers_dataset").rename(
        columns={"customer_city": "city", "customer_state": "state"})
    products = fetch("olist_products_dataset").merge(
        fetch("product_category_name_translation"), on="product_category_name", how="left")
    # Keep the original name when there is no translation.
    products["category"] = (products["product_category_name_english"]
                            .fillna(products["product_category_name"]).fillna("unknown"))
    orders = fetch("olist_orders_dataset").rename(columns={
        "order_status": "status", "order_purchase_timestamp": "purchased_at",
        "order_delivered_customer_date": "delivered_at",
        "order_estimated_delivery_date": "estimated_at"})
    reviews = fetch("olist_order_reviews_dataset").rename(columns={"review_score": "score"})
    return {
        "customers": customers[["customer_id", "customer_unique_id", "city", "state"]],
        "products": products[["product_id", "category"]],
        "orders": orders[["order_id", "customer_id", "status", "purchased_at",
                          "delivered_at", "estimated_at"]],
        "order_items": fetch("olist_order_items_dataset")[
            ["order_id", "order_item_id", "product_id", "seller_id", "price", "freight_value"]],
        "payments": fetch("olist_order_payments_dataset").rename(
            columns={"payment_installments": "installments"}),
        "reviews": reviews[["review_id", "order_id", "score"]].drop_duplicates(["review_id", "order_id"]),
    }


def build_db() -> None:
    data = tables()
    DB.unlink(missing_ok=True)
    with sqlite3.connect(DB) as con:
        con.executescript((ROOT / "sql" / "schema.sql").read_text())
        for name, frame in data.items():  # parents are loaded before children
            frame.to_sql(name, con, if_exists="append", index=False)
            print(f"{name}: {len(frame):,} rows")
        broken = con.execute("PRAGMA foreign_key_check").fetchall()
        assert not broken, f"{len(broken)} broken relationships"


if __name__ == "__main__":
    build_db()
