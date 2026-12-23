import sqlite3
import sys
from pathlib import Path

import pandas as pd

HERE = Path(__file__).parent
XLSX = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE / "QDB_SME_Lending_Data.xlsx"
DB = HERE / "sme_lending.db"

SIZES = "('Micro','Small','Medium')"

TABLES = {
    "sme_clients": ("SME_Clients", """
        CREATE TABLE sme_clients (
            year INTEGER PRIMARY KEY,
            clients_thousand REAL NOT NULL CHECK (clients_thousand > 0)
        )"""),
    "client_size_mix": ("Client_Size_Mix", f"""
        CREATE TABLE client_size_mix (
            year INTEGER NOT NULL,
            size TEXT NOT NULL CHECK (size IN {SIZES}),
            share_pct REAL NOT NULL CHECK (share_pct BETWEEN 0 AND 100),
            PRIMARY KEY (year, size)
        )"""),
    "approved_total": ("Approved_Total", """
        CREATE TABLE approved_total (
            year INTEGER PRIMARY KEY,
            approved_qar_bn REAL NOT NULL CHECK (approved_qar_bn > 0)
        )"""),
    "approved_by_size": ("Approved_By_Size", f"""
        CREATE TABLE approved_by_size (
            year INTEGER NOT NULL,
            size TEXT NOT NULL CHECK (size IN {SIZES}),
            approved_qar_bn REAL NOT NULL CHECK (approved_qar_bn >= 0),
            PRIMARY KEY (year, size)
        )"""),
    "approved_share": ("Approved_Share", f"""
        CREATE TABLE approved_share (
            year INTEGER NOT NULL,
            size TEXT NOT NULL CHECK (size IN {SIZES}),
            share_pct REAL NOT NULL CHECK (share_pct BETWEEN 0 AND 100),
            PRIMARY KEY (year, size)
        )"""),
    "purpose": ("Purpose", """
        CREATE TABLE purpose (
            year INTEGER NOT NULL,
            purpose TEXT NOT NULL,
            share_pct REAL NOT NULL CHECK (share_pct BETWEEN 0 AND 100),
            PRIMARY KEY (year, purpose)
        )"""),
    "credit_products": ("Credit_Products", """
        CREATE TABLE credit_products (
            year INTEGER NOT NULL,
            product TEXT NOT NULL,
            share_pct REAL NOT NULL CHECK (share_pct BETWEEN 0 AND 100),
            PRIMARY KEY (year, product)
        )"""),
    "bank_type": ("Bank_Type", """
        CREATE TABLE bank_type (
            year INTEGER NOT NULL,
            bank_type TEXT NOT NULL CHECK (bank_type IN ('Conventional','Islamic')),
            share_pct REAL NOT NULL CHECK (share_pct BETWEEN 0 AND 100),
            PRIMARY KEY (year, bank_type)
        )"""),
    "sme_vs_private": ("SME_vs_Private", """
        CREATE TABLE sme_vs_private (
            year INTEGER PRIMARY KEY,
            private_credit_qar_bn REAL NOT NULL,
            sme_credit_qar_bn REAL NOT NULL,
            sme_share_pct REAL NOT NULL
        )"""),
    "sector_share": ("Sector_2025", """
        CREATE TABLE sector_share (
            year INTEGER NOT NULL,
            sector TEXT NOT NULL,
            share_pct REAL NOT NULL CHECK (share_pct BETWEEN 0 AND 100),
            PRIMARY KEY (year, sector)
        )"""),
    "bank_share": ("Bank_Share_2025", """
        CREATE TABLE bank_share (
            year INTEGER NOT NULL,
            bank TEXT NOT NULL,
            share_pct REAL NOT NULL CHECK (share_pct BETWEEN 0 AND 100),
            PRIMARY KEY (year, bank)
        )"""),
}


def read_sheet(sheet: str) -> pd.DataFrame:
    """Read one sheet and drop the blank and 'Source:' footer rows (Year must be a number)."""
    df = pd.read_excel(XLSX, sheet_name=sheet)
    df = df[pd.to_numeric(df.iloc[:, 0], errors="coerce").notna()].copy()
    df.iloc[:, 0] = df.iloc[:, 0].astype(int)
    return df


def main() -> None:
    if DB.exists():
        DB.unlink()  
    con = sqlite3.connect(DB)
    con.execute("PRAGMA foreign_keys = ON")
    for name, (sheet, ddl) in TABLES.items():
        con.execute(ddl)
        df = read_sheet(sheet)
        df.columns = [c for c in pd.read_sql(f"SELECT * FROM {name} LIMIT 0", con).columns]
        df.to_sql(name, con, if_exists="append", index=False)
        print(f"{name:18s} {len(df):3d} rows")
    con.commit()
    con.close()
    print(f"\nCreated {DB.name}")


if __name__ == "__main__":
    main()
