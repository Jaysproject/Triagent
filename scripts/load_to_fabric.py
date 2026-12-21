# Paste this whole cell into your Fabric notebook (attached to SurfSalesLH), then Run all.
# It writes the clean surf-sales data as 5 Delta tables the ontology can bind to.

price = {"P001":229.99,"P002":149.99,"P003":59.99,"P004":79.99,"P005":44.99,
         "P006":34.99,"P007":69.99,"P008":89.99,"P009":12.99,"P010":29.99,
         "P011":39.99,"P012":24.99}

regions = [("R1","ANZ"),("R2","North America"),("R3","Europe"),
           ("R4","South America"),("R5","Asia")]

products = [("P001","Steamer Wetsuit 3-2","Wetsuits",229.99),
            ("P002","Spring Suit 2mm","Wetsuits",149.99),
            ("P003","Boardshorts Classic","Boardshorts",59.99),
            ("P004","Boardshorts Pro","Boardshorts",79.99),
            ("P005","Rash Guard Long Sleeve","Rashguards",44.99),
            ("P006","Rash Guard Short Sleeve","Rashguards",34.99),
            ("P007","Surf Hoodie","Apparel",69.99),
            ("P008","Board Bag 6ft","Accessories",89.99),
            ("P009","Surf Wax Pack","Accessories",12.99),
            ("P010","Leash 6ft","Accessories",29.99),
            ("P011","Beach Towel","Apparel",39.99),
            ("P012","Trucker Cap","Apparel",24.99)]

customers = [("C001","Ava Thompson","R1","ava.thompson@example.com","2024-06-12"),
             ("C002","Liam Carter","R2","liam.carter@example.com","2024-07-03"),
             ("C003","Noah Williams","R3","noah.williams@example.com","2024-09-21"),
             ("C004","Mia Rodriguez","R4","mia.rodriguez@example.com","2024-11-08"),
             ("C005","Ethan Chen","R5","ethan.chen@example.com","2025-01-15"),
             ("C006","Sophia Patel","R1","sophia.patel@example.com","2025-02-02"),
             ("C007","Lucas Martin","R2","lucas.martin@example.com","2025-03-19"),
             ("C008","Isabella Nguyen","R3","isabella.nguyen@example.com","2025-04-27"),
             ("C009","Mason Garcia","R4","mason.garcia@example.com","2025-05-30"),
             ("C010","Charlotte Kim","R5","charlotte.kim@example.com","2025-06-11"),
             ("C011","Oliver Brown","R1","oliver.brown@example.com","2025-07-22"),
             ("C012","Amelia Davis","R2","amelia.davis@example.com","2025-08-14"),
             ("C013","Elijah Wilson","R3","elijah.wilson@example.com","2025-09-05"),
             ("C014","Harper Lee","R4","harper.lee@example.com","2025-10-17"),
             ("C015","James Moore","R5","james.moore@example.com","2025-11-29")]

ro = [("C001","P001",1,0.0,"2026-01-05"),("C002","P003",2,0.0,"2026-01-09"),
      ("C003","P005",3,0.1,"2026-01-14"),("C004","P007",1,0.0,"2026-01-20"),
      ("C005","P009",4,0.0,"2026-01-26"),("C006","P002",1,0.15,"2026-02-02"),
      ("C007","P004",2,0.0,"2026-02-08"),("C008","P006",2,0.0,"2026-02-13"),
      ("C009","P010",1,0.0,"2026-02-19"),("C010","P012",3,0.1,"2026-02-25"),
      ("C011","P001",1,0.0,"2026-03-03"),("C012","P008",1,0.0,"2026-03-10"),
      ("C013","P011",2,0.0,"2026-03-16"),("C014","P003",4,0.2,"2026-03-22"),
      ("C015","P005",1,0.0,"2026-03-28"),("C001","P007",2,0.0,"2026-04-04"),
      ("C002","P002",1,0.0,"2026-04-11"),("C003","P009",5,0.0,"2026-04-17"),
      ("C004","P004",1,0.1,"2026-04-23"),("C005","P006",3,0.0,"2026-04-29"),
      ("C006","P010",2,0.0,"2026-05-06"),("C007","P012",1,0.0,"2026-05-12"),
      ("C008","P001",1,0.15,"2026-05-18"),("C009","P003",2,0.0,"2026-05-24"),
      ("C010","P008",1,0.0,"2026-05-30"),("C011","P005",2,0.0,"2026-06-06"),
      ("C012","P007",1,0.0,"2026-06-12"),("C013","P002",1,0.2,"2026-06-18"),
      ("C014","P011",3,0.0,"2026-06-24"),("C015","P004",2,0.0,"2026-06-30"),
      ("C001","P009",4,0.0,"2026-07-07"),("C002","P006",1,0.0,"2026-07-13"),
      ("C003","P010",2,0.1,"2026-07-19"),("C004","P012",2,0.0,"2026-07-25"),
      ("C005","P001",1,0.0,"2026-08-01"),("C006","P003",3,0.0,"2026-08-07"),
      ("C007","P005",1,0.0,"2026-08-13"),("C008","P007",2,0.15,"2026-08-19"),
      ("C009","P002",1,0.0,"2026-08-25"),("C010","P004",1,0.0,"2026-08-31")]
orders = [(f"O{1001+i}", c, p, q, price[p], d, dt, round(q*price[p]*(1-d), 2))
          for i, (c, p, q, d, dt) in enumerate(ro)]

returns = [("RET001","O1003","2026-01-28",1,"Size too small"),
           ("RET002","O1006","2026-02-18",1,"Changed mind"),
           ("RET003","O1010","2026-03-10",1,"Colour not as pictured"),
           ("RET004","O1014","2026-04-05",2,"Defective seam"),
           ("RET005","O1018","2026-05-01",2,"Changed mind"),
           ("RET006","O1023","2026-06-02",1,"Size too large"),
           ("RET007","O1029","2026-07-08",1,"Arrived late"),
           ("RET008","O1033","2026-08-02",1,"Defective zip"),
           ("RET009","O1036","2026-08-20",2,"Size too small"),
           ("RET010","O1039","2026-09-05",1,"Changed mind")]

spark.createDataFrame(regions, ["RegionID","RegionName"]).write.mode("overwrite").format("delta").saveAsTable("Regions")
spark.createDataFrame(customers, ["CustomerID","CustomerName","RegionID","Email","SignupDate"]).write.mode("overwrite").format("delta").saveAsTable("Customers")
spark.createDataFrame(products, ["ProductID","ProductName","Category","UnitPrice"]).write.mode("overwrite").format("delta").saveAsTable("Products")
spark.createDataFrame(orders, ["OrderID","CustomerID","ProductID","Quantity","UnitPrice","Discount","OrderDate","LineTotal"]).write.mode("overwrite").format("delta").saveAsTable("Orders")
spark.createDataFrame(returns, ["ReturnID","OrderID","ReturnDate","QtyReturned","Reason"]).write.mode("overwrite").format("delta").saveAsTable("Returns")

print("Tables created:", [t.name for t in spark.catalog.listTables()])
