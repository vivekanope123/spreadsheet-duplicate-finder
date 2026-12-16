"""One formula that flags duplicate payments before they leave the account.

Gate: /output/entry.txt must be UTF-8 text of 1 to 1000 characters.
The judge weighs, in order: the formula truly works exactly as written, then manual work saved, then a clear example table, then an error checklist that catches real traps.

Runner-up candidates were scored 1-5 on each criterion in that order;
only the winning text below is written out.
"""

import os

RUNNERS_UP = {
    'Pivot-table totals by supplier': (3, 3, 4, 2),
    'QUERY group-by of unpaid invoices': (3, 4, 3, 2),
    'XLOOKUP price list with trimmed keys': (4, 2, 4, 3),
}

WINNER = 'Find duplicate payments before you pay them twice. Paste in Sheets or Excel 365:\n=FILTER(A2:C100,(A2:A100<>"")*(COUNTIFS(A2:A100,A2:A100,C2:C100,C2:C100)>1))\nColumns: A invoice, B supplier, C amount. Example:\nINV-1042 | Acme | 480\nINV-1043 | Beta | 120\nINV-1042 | Acme | 480\nINV-1044 | Acme | 480\nReturns both INV-1042 rows; INV-1044 stays hidden, because the same amount on a different invoice is not a duplicate.\nReach for it before a payment run or at month-end: eyeballing 800 rows for repeated invoice-and-amount pairs is the hour this deletes.\nChecklist: grow all three ranges together or rows below 100 escape; amounts typed as text ("$480") never match 480, so clean them to numbers first; blank invoice rows are skipped, so fill them in or duplicates hide there; a genuine split payment with the same invoice and amount will flag too, so check its date before deleting.'


def main():
    assert 1 <= len(WINNER) <= 1000
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(WINNER + "\n")
    print(WINNER)


if __name__ == "__main__":
    main()
