#!/usr/bin/env python3
"""Track cumulative water-meter readings locally."""
import argparse,csv,sqlite3,sys
from datetime import date

def init_db(db):
    db.execute("CREATE TABLE IF NOT EXISTS readings(day TEXT PRIMARY KEY,total REAL NOT NULL CHECK(total>=0),note TEXT NOT NULL DEFAULT '')")
    db.commit()

def add_reading(db,total,day,note=""):
    d=date.fromisoformat(day)
    if total<0: raise ValueError("reading must be non-negative")
    last=db.execute("SELECT day,total FROM readings ORDER BY day DESC LIMIT 1").fetchone()
    if last and d.isoformat()<=last[0]: raise ValueError("reading date must be later than the latest stored date")
    if last and total<last[1]: raise ValueError("cumulative meter reading cannot decrease")
    db.execute("INSERT INTO readings(day,total,note) VALUES(?,?,?)",(d.isoformat(),float(total),note)); db.commit()

def usage_rows(db):
    rows=db.execute("SELECT day,total FROM readings ORDER BY day").fetchall()
    return [{"from":rows[i-1][0],"to":rows[i][0],"usage":round(rows[i][1]-rows[i-1][1],3)} for i in range(1,len(rows))]

def export_csv(db,path):
    with open(path,"w",newline="",encoding="utf-8") as f:
        w=csv.writer(f); w.writerow(["from","to","usage"])
        for row in usage_rows(db): w.writerow([row["from"],row["to"],row["usage"]])

def main():
    p=argparse.ArgumentParser(description="Record cumulative water meter readings.")
    p.add_argument("--db",default="watermeter.db")
    sub=p.add_subparsers(dest="cmd",required=True)
    a=sub.add_parser("add"); a.add_argument("total",type=float); a.add_argument("--date",default=date.today().isoformat()); a.add_argument("--note",default="")
    sub.add_parser("report")
    e=sub.add_parser("export"); e.add_argument("file")
    args=p.parse_args()
    with sqlite3.connect(args.db) as db:
        init_db(db)
        try:
            if args.cmd=="add": add_reading(db,args.total,args.date,args.note); print("Reading saved")
            elif args.cmd=="report":
                for r in usage_rows(db): print(f"{r['from']} -> {r['to']}: {r['usage']:.3f}")
            else: export_csv(db,args.file); print(f"Exported {args.file}")
        except (ValueError,sqlite3.Error) as exc: p.error(str(exc))
if __name__=="__main__": main()
