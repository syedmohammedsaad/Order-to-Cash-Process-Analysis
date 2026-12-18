from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data" / "o2c_transactions.csv"

def analyze(path=DATA):
    df = pd.read_csv(path, parse_dates=["order_date", "invoice_date", "due_date", "payment_date"])
    paid = df[df.payment_date.notna()].copy()
    paid["order_to_invoice_days"] = (paid.invoice_date - paid.order_date).dt.days
    paid["invoice_to_payment_days"] = (paid.payment_date - paid.invoice_date).dt.days
    paid["paid_late"] = paid.payment_date > paid.due_date
    return {
        "orders": len(df),
        "paid_orders": len(paid),
        "unpaid_orders": int(df.payment_date.isna().sum()),
        "order_value_total": round(df.order_value.sum(), 2),
        "open_order_value_proxy": round(df.loc[df.payment_date.isna(), "order_value"].sum(), 2),
        "dispute_rate_pct": round(df.disputed.eq("Yes").mean() * 100, 1),
        "paid_late_rate_pct": round(paid.paid_late.mean() * 100, 1),
        "avg_order_to_invoice_days_paid_only": round(paid.order_to_invoice_days.mean(), 2),
        "avg_invoice_to_payment_days_paid_only": round(paid.invoice_to_payment_days.mean(), 2),
    }

if __name__ == "__main__":
    for metric, value in analyze().items():
        print(f"{metric}: {value}")
