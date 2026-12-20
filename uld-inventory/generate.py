import json
# ---- data (edit here) ----
D = {
 "PMC1": [], "PMC2": [],
 "PAG1": sorted(["82454","81139","82714","83507","83024","82728"]),
 "PAG2": [],
 "AKE": ["71088"], "PLA": ["11063","11093"], "PKC": sorted(["20151","20121","20014","9081"]),
 "PYB": [], "QKE": sorted(["11700","12227","12974","10966","12651","10400","10666","10323","10809","12088","13515","13441","11691"]), "ALF": ["76037","76042"], "PGA": ["92061","92071","92072"],
 "AAP": [], "AMP": [],
}
NEW = """13066? 12264 13039 13630 43260 41999 43531 12836 40558 14900 45062 14629 12140 13947 15286 14444 12676 13813
12729 12990
13372 13742 12786 12483 14662 12661 13389 1290? 43526 146?0 43282 43889 12210 14162 41332 13185 1307? 12690 13985 13829
12452 15232 15344 15088 1254? ??452 12375 14214 42319 45054 15234 12593 14051 42552 41952 45072 15211 45026 13656 13698
15438 14809 14097 43766 12938 42068 14591 14763 43626 13324 14880 13655 14288 42335 41238 13562 12058 45008 14830 12531
15109 13809 15455 43608 14949 12080 12402 12449 14960 43667 12584 12499 15208 13580 14901 14062 15157 40689 13294""".split()
NEW = [x.rstrip("?") if x.endswith("?") and x.count("?")==1 and len(x)==6 else x for x in NEW]
PMC = sorted(set(NEW + ["15084","12649","14626","14386","13475","14563","14882","13926","12806","13075","14139","45050","13516","12560","14407",
 "15461","13394","15178","43223","43159","15066","43706","15144","14447","15262","41662","14494","15338","14609","45080","15020","13478","14445","14481","13969","14995"]))
UNREAD = [p for p in PMC if "?" in p] + ["12?5?"] + ["x"]*5   # partial labels + fully unreadable pallets
PMC = [p for p in PMC if "?" not in p]
NBLANK = len(UNREAD)
PMC = PMC + [""]*NBLANK
print(len(PMC)-NBLANK, "readable PMC +", NBLANK, "blank")
TOP = 15          # data rows under the top header
SUB = TOP + 1     # row index of second header (PYB/QKE/ALF/PGA)
TOTAL = 31        # total body rows after the top header
AAP_ROW = SUB + 4
AMP_ROW = SUB + 7
def page(pmc, D):
    grid = [["" for _ in range(7)] for _ in range(TOTAL)]
    hdr = set()
    def put(col, start, end, vals):
        for i, v in enumerate(vals):
            assert start + i < end, (col, vals)
            grid[start + i][col] = v
    # cols 0-2 run the full height (skip nothing)
    put(0, 0, TOTAL, pmc[:TOTAL]); put(1, 0, TOTAL, pmc[TOTAL:]); put(2, 0, TOTAL, D["PAG1"])
    put(3, 0, SUB-1, D["PAG2"]); put(4, 0, SUB-1, D["AKE"]); put(5, 0, SUB-1, D["PLA"]); put(6, 0, SUB-1, D["PKC"])
    for c, n in zip(range(3, 7), ["PYB", "QKE", "ALF", "PGA"]):
        grid[SUB-1][c] = n; hdr.add((SUB-1, c))
    put(3, SUB, AAP_ROW-1, D["PYB"]); grid[AAP_ROW-1][3] = "AAP"; hdr.add((AAP_ROW-1, 3)); put(3, AAP_ROW, TOTAL, D["AAP"])
    put(4, SUB, TOTAL, D["QKE"])
    put(5, SUB, AMP_ROW-1, D["ALF"]); grid[AMP_ROW-1][5] = "AMP"; hdr.add((AMP_ROW-1, 5)); put(5, AMP_ROW, TOTAL, D["AMP"])
    put(6, SUB, TOTAL, D["PGA"])
    rows = []
    for r, row in enumerate(grid):
        cells = "".join(f'<td class="{"h" if (r,c) in hdr else ""}">{v}</td>' for c, v in enumerate(row))
        rows.append(f"<tr>{cells}</tr>")
    return ''.join(rows)
EMPTY = {k: [] for k in D}
PER = 2*TOTAL
chunks = [PMC[i:i+PER] for i in range(0, len(PMC), PER)]
N = len(chunks)
pages = []
for i, ch in enumerate(chunks):
    rows = page(ch, D if i == 0 else EMPTY)
    note = f'<div class="pg">Page {i+1} of {N}' + (f' &middot; PMC total: {len(PMC)} ({NBLANK} blank rows on page {N} to write in)' if i == 0 else ' &middot; PMC continued') + '</div>'
    pages.append(f'''<div class="sheet"><h1><u>QF ULD INVENTORY</u>&nbsp;&nbsp;&nbsp;TIME / DATE: <span class="line">10:25 CST &nbsp;20 DEC 2026</span><span class="nm">NAME: <span class="line">RICHARD JACKSON</span></span></h1>
<table><tr><th>PMC</th><th>PMC</th><th>PAG</th><th>PAG</th><th>AKE</th><th>PLA</th><th>PKC</th></tr>{rows}</table>{note}</div>''')
html = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>QF ULD Inventory</title>
<style>
@page {{ size: letter portrait; margin: 0.5in; }}
* {{ box-sizing: border-box; }}
body {{ font-family: Arial, Helvetica, sans-serif; margin: 0; color: #000; }}
.sheet {{ width: 7.5in; margin: 0 auto; }}
h1 {{ font-size: 16pt; font-weight: bold; margin: 0.15in 0 0.12in 0; font-size: 12pt; white-space: nowrap; }}
h1 .nm {{ margin-left: 10px; }}
h1 u {{ text-underline-offset: 3px; }}
h1 .line {{ display: inline-block; padding: 0 6px; font-family: "Courier New", monospace; font-size: 11pt; border-bottom: 1.5px solid #000; }}
table {{ width: 100%; border-collapse: collapse; table-layout: fixed; }}
th, td {{ border: 1.5px solid #000; height: 0.285in; text-align: center; font-size: 11pt; padding: 0; }}
th, td.h {{ font-weight: bold; font-size: 12pt; }}
td {{ font-family: "Courier New", monospace; font-size: 12pt; }}
td.h {{ font-family: Arial, Helvetica, sans-serif; }}
@media screen {{ body {{ background: #ddd; }} .sheet {{ background: #fff; padding: 0.5in; width: 8.5in; margin: 20px auto; box-shadow: 0 2px 8px rgba(0,0,0,.3); }} }}
.pg {{ font-size: 9pt; text-align: right; margin-top: 4px; }}
.sheet + .sheet {{ break-before: page; }}
</style></head><body>{''.join(pages)}</body></html>"""
open("/home/user/hifi/uld-inventory/qf-uld-inventory.html", "w").write(html)
