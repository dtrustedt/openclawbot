from __future__ import annotations

import sqlite3
from pathlib import Path
import pandas as pd


DDL = {
    "fills": "create table if not exists fills(ts text,symbol text,side int,price real,qty real,fee real,pnl real)",
    "orders": "create table if not exists orders(ts text,symbol text,status text,side int,ord_type int,qty real,price real,oid text)",
    "positions": "create table if not exists positions(ts text,symbol text,qty real,entry real,mark real,upnl real)",
    "equity": "create table if not exists equity(ts text,equity real)",
    "decisions": "create table if not exists decisions(ts text,symbol text,strategy text,decision text,reason text)",
    "risk_events": "create table if not exists risk_events(ts text,event text,detail text)",
}


class Storage:
    def __init__(self, db_path: str):
        self.db_path = db_path
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(db_path)
        for ddl in DDL.values():
            self.conn.execute(ddl)
        self.conn.commit()

    def append(self, table: str, row: dict) -> None:
        cols = ",".join(row.keys())
        placeholders = ",".join(["?"] * len(row))
        self.conn.execute(f"insert into {table} ({cols}) values ({placeholders})", tuple(row.values()))
        self.conn.commit()

    def export_csv(self, out_dir: str) -> None:
        out = Path(out_dir)
        out.mkdir(parents=True, exist_ok=True)
        for table in DDL:
            pd.read_sql_query(f"select * from {table}", self.conn).to_csv(out / f"{table}.csv", index=False)
