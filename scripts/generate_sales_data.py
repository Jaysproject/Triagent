#!/usr/bin/env python3
"""Build two versions of the same surf-apparel sales dataset:
   - Surf Sales Clean.xlsx  -> for Fabric (valid keys, consistent types, for the ontology)
   - Surf Sales Raw.xlsx     -> for Teams data agent (same data + planted quality issues)
"""
import openpyxl
from openpyxl import Workbook

# ---------------- CLEAN SOURCE DATA ----------------
regions = [
    ("R1", "ANZ"),
    ("R2", "North America"),
    ("R3", "Europe"),
    ("R4", "South America"),
    ("R5", "Asia"),
]

products = [
    ("P001", "Steamer Wetsuit 3-2",       "Wetsuits",    229.99),
    ("P002", "Spring Suit 2mm",           "Wetsuits",    149.99),
    ("P003", "Boardshorts Classic",       "Boardshorts",  59.99),
    ("P004", "Boardshorts Pro",           "Boardshorts",  79.99),
    ("P005", "Rash Guard Long Sleeve",    "Rashguards",   44.99),
    ("P006", "Rash Guard Short Sleeve",   "Rashguards",   34.99),
    ("P007", "Surf Hoodie",               "Apparel",      69.99),
    ("P008", "Board Bag 6ft",             "Accessories",  89.99),
    ("P009", "Surf Wax Pack",             "Accessories",  12.99),
    ("P010", "Leash 6ft",                 "Accessories",  29.99),
    ("P011", "Beach Towel",               "Apparel",      39.99),
    ("P012", "Trucker Cap",               "Apparel",      24.99),
]
price = {p[0]: p[3] for p in products}

customers = [
    ("C001", "Ava Thompson",   "R1", "ava.thompson@example.com",   "2024-06-12"),
    ("C002", "Liam Carter",    "R2", "liam.carter@example.com",    "2024-07-03"),
    ("C003", "Noah Williams",  "R3", "noah.williams@example.com",  "2024-09-21"),
    ("C004", "Mia Rodriguez",  "R4", "mia.rodriguez@example.com",  "2024-11-08"),
    ("C005", "Ethan Chen",     "R5", "ethan.chen@example.com",     "2025-01-15"),
    ("C006", "Sophia Patel",   "R1", "sophia.patel@example.com",   "2025-02-02"),
    ("C007", "Lucas Martin",   "R2", "lucas.martin@example.com",   "2025-03-19"),
    ("C008", "Isabella Nguyen","R3", "isabella.nguyen@example.com","2025-04-27"),
    ("C009", "Mason Garcia",   "R4", "mason.garcia@example.com",   "2025-05-30"),
    ("C010", "Charlotte Kim",  "R5", "charlotte.kim@example.com",  "2025-06-11"),
    ("C011", "Oliver Brown",   "R1", "oliver.brown@example.com",   "2025-07-22"),
    ("C012", "Amelia Davis",   "R2", "amelia.davis@example.com",   "2025-08-14"),
    ("C013", "Elijah Wilson",  "R3", "elijah.wilson@example.com",  "2025-09-05"),
    ("C014", "Harper Lee",     "R4", "harper.lee@example.com",     "2025-10-17"),
    ("C015", "James Moore",    "R5", "james.moore@example.com",    "2025-11-29"),
]

# Deterministic orders (40). Columns: OrderID, CustomerID, ProductID, Quantity, UnitPrice, Discount, OrderDate, LineTotal
raw_orders = [
    ("C001","P001",1,0.00,"2026-01-05"),("C002","P003",2,0.00,"2026-01-09"),
    ("C003","P005",3,0.10,"2026-01-14"),("C004","P007",1,0.00,"2026-01-20"),
    ("C005","P009",4,0.00,"2026-01-26"),("C006","P002",1,0.15,"2026-02-02"),
    ("C007","P004",2,0.00,"2026-02-08"),("C008","P006",2,0.00,"2026-02-13"),
    ("C009","P010",1,0.00,"2026-02-19"),("C010","P012",3,0.10,"2026-02-25"),
    ("C011","P001",1,0.00,"2026-03-03"),("C012","P008",1,0.00,"2026-03-10"),
    ("C013","P011",2,0.00,"2026-03-16"),("C014","P003",4,0.20,"2026-03-22"),
    ("C015","P005",1,0.00,"2026-03-28"),("C001","P007",2,0.00,"2026-04-04"),
    ("C002","P002",1,0.00,"2026-04-11"),("C003","P009",5,0.00,"2026-04-17"),
    ("C004","P004",1,0.10,"2026-04-23"),("C005","P006",3,0.00,"2026-04-29"),
    ("C006","P010",2,0.00,"2026-05-06"),("C007","P012",1,0.00,"2026-05-12"),
    ("C008","P001",1,0.15,"2026-05-18"),("C009","P003",2,0.00,"2026-05-24"),
    ("C010","P008",1,0.00,"2026-05-30"),("C011","P005",2,0.00,"2026-06-06"),
    ("C012","P007",1,0.00,"2026-06-12"),("C013","P002",1,0.20,"2026-06-18"),
    ("C014","P011",3,0.00,"2026-06-24"),("C015","P004",2,0.00,"2026-06-30"),
    ("C001","P009",4,0.00,"2026-07-07"),("C002","P006",1,0.00,"2026-07-13"),
    ("C003","P010",2,0.10,"2026-07-19"),("C004","P012",2,0.00,"2026-07-25"),
    ("C005","P001",1,0.00,"2026-08-01"),("C006","P003",3,0.00,"2026-08-07"),
    ("C007","P005",1,0.00,"2026-08-13"),("C008","P007",2,0.15,"2026-08-19"),
    ("C009","P002",1,0.00,"2026-08-25"),("C010","P004",1,0.00,"2026-08-31"),
]
orders = []
for i, (cid, pid, qty, disc, date) in enumerate(raw_orders, start=1):
    oid = f"O{1000+i}"
    up = price[pid]
    lt = round(qty * up * (1 - disc), 2)
    orders.append([oid, cid, pid, qty, up, disc, date, lt])

# Returns (10): ReturnID, OrderID, ReturnDate, QtyReturned, Reason
returns = [
    ["RET001", "O1003", "2026-01-28", 1, "Size too small"],
    ["RET002", "O1006", "2026-02-18", 1, "Changed mind"],
    ["RET003", "O1010", "2026-03-10", 1, "Colour not as pictured"],
    ["RET004", "O1014", "2026-04-05", 2, "Defective seam"],
    ["RET005", "O1018", "2026-05-01", 2, "Changed mind"],
    ["RET006", "O1023", "2026-06-02", 1, "Size too large"],
    ["RET007", "O1029", "2026-07-08", 1, "Arrived late"],
    ["RET008", "O1033", "2026-08-02", 1, "Defective zip"],
    ["RET009", "O1036", "2026-08-20", 2, "Size too small"],
    ["RET010", "O1039", "2026-09-05", 1, "Changed mind"],
]

# ---------------- WRITE CLEAN WORKBOOK ----------------
def write_clean(path):
    wb = Workbook()
    ws = wb.active; ws.title = "Regions"
    ws.append(["RegionID", "RegionName"])
    for r in regions: ws.append(list(r))

    ws = wb.create_sheet("Customers")
    ws.append(["CustomerID", "CustomerName", "RegionID", "Email", "SignupDate"])
    for c in customers: ws.append(list(c))

    ws = wb.create_sheet("Products")
    ws.append(["ProductID", "ProductName", "Category", "UnitPrice"])
    for p in products: ws.append(list(p))

    ws = wb.create_sheet("Orders")
    ws.append(["OrderID", "CustomerID", "ProductID", "Quantity", "UnitPrice", "Discount", "OrderDate", "LineTotal"])
    for o in orders: ws.append(o)

    ws = wb.create_sheet("Returns")
    ws.append(["ReturnID", "OrderID", "ReturnDate", "QtyReturned", "Reason"])
    for r in returns: ws.append(r)

    wb.save(path)

# ---------------- WRITE RAW (MESSY) WORKBOOK ----------------
def write_raw(path):
    issues = []
    wb = Workbook()

    # Regions (clean)
    ws = wb.active; ws.title = "Regions"
    ws.append(["RegionID", "RegionName"])
    for r in regions: ws.append(list(r))

    # Customers: duplicate, blank email, blank region, trailing spaces
    ws = wb.create_sheet("Customers")
    ws.append(["CustomerID", "CustomerName", "RegionID", "Email", "SignupDate"])
    cust = [list(c) for c in customers]
    cust[2][3] = ""                       # C003 blank email
    issues.append("Customers: C003 has a blank email")
    cust[7][2] = ""                       # C008 blank region
    issues.append("Customers: C008 has a blank RegionID")
    cust[4][1] = "  Ethan Chen  "         # trailing/leading spaces
    issues.append("Customers: C005 name has leading/trailing spaces")
    for c in cust: ws.append(c)
    ws.append(list(customers[2]))         # duplicate C003 row
    issues.append("Customers: duplicate row for C003")

    # Products: price as text, missing category
    ws = wb.create_sheet("Products")
    ws.append(["ProductID", "ProductName", "Category", "UnitPrice"])
    prod = [list(p) for p in products]
    prod[3][3] = "$79.99"                 # text in numeric price
    issues.append("Products: P004 UnitPrice stored as text '$79.99'")
    prod[8][2] = ""                       # missing category
    issues.append("Products: P009 has a blank Category")
    for p in prod: ws.append(p)

    # Orders: inject many issues
    ws = wb.create_sheet("Orders")
    ws.append(["OrderID", "CustomerID", "ProductID", "Quantity", "UnitPrice", "Discount", "OrderDate", "LineTotal"])
    o = [list(x) for x in orders]
    o[0][6]  = "05/01/2026"               # mixed date format (DD/MM/YYYY)
    issues.append("Orders: O1001 OrderDate in DD/MM/YYYY format")
    o[1][6]  = "Jan 9 2026"               # mixed date format (text)
    issues.append("Orders: O1002 OrderDate as free text 'Jan 9 2026'")
    o[4][3]  = 99999                      # outlier quantity
    issues.append("Orders: O1005 Quantity is 99999 (outlier)")
    o[6][3]  = -2                         # negative quantity
    issues.append("Orders: O1007 Quantity is negative (-2)")
    o[9][3]  = ""                         # blank quantity
    issues.append("Orders: O1010 Quantity is blank")
    o[11][4] = "N/A"                      # text in numeric price
    issues.append("Orders: O1012 UnitPrice is text 'N/A'")
    o[13][5] = 1.5                        # 150% discount
    issues.append("Orders: O1014 Discount is 1.5 (150%)")
    o[15][1] = "C999"                     # unknown customer FK
    issues.append("Orders: O1016 references unknown CustomerID C999")
    o[17][2] = "P999"                     # unknown product FK
    issues.append("Orders: O1018 references unknown ProductID P999")
    o[19][7] = 999.00                     # LineTotal mismatch
    issues.append("Orders: O1020 LineTotal does not match Quantity x UnitPrice")
    o[22][6] = "2027-05-18"               # future date
    issues.append("Orders: O1023 OrderDate is in the future (2027)")
    for row in o: ws.append(row)
    ws.append(list(orders[24]))           # duplicate order row
    issues.append("Orders: duplicate row for O1025")

    # Returns: qty > ordered, unknown order, return before order
    ws = wb.create_sheet("Returns")
    ws.append(["ReturnID", "OrderID", "ReturnDate", "QtyReturned", "Reason"])
    rr = [list(r) for r in returns]
    rr[3][3] = 9                          # QtyReturned > ordered (O1014 had qty 4)
    issues.append("Returns: RET004 QtyReturned (9) exceeds order quantity")
    rr[6][1] = "O9999"                    # unknown order FK
    issues.append("Returns: RET007 references unknown OrderID O9999")
    rr[9][2] = "2026-01-01"               # return date before order date
    issues.append("Returns: RET010 ReturnDate precedes its OrderDate")
    for r in rr: ws.append(r)

    wb.save(path)
    return issues

write_clean("/home/claude/ba_agent/Surf Sales Clean.xlsx")
iss = write_raw("/home/claude/ba_agent/Surf Sales Raw.xlsx")
print("Clean file: 5 sheets (Regions, Customers, Products, Orders, Returns)")
print(f"Raw file: same data + {len(iss)} planted issues:")
for i in iss:
    print(" -", i)
