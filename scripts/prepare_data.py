import csv
from pathlib import Path

orders_path = Path(__file__).parent / "raw" / "SalesOrderHeader.csv"
details_path = orders_path.parent / "SalesOrderDetail.csv"
products_path = details_path.parent / "Product.csv"
categories_path = products_path.parent / "ProductCategory.csv"
subcategories_path = categories_path.parent / "ProductSubcategory.csv"
product_photos_path = products_path.parent / "ProductProductPhoto.csv"
photos_path = products_path.parent / "ProductPhoto.csv"
online_orders = {}

with orders_path.open(encoding="utf-8") as file:
    for line in file:
        fields = line.split("\t")
        online_order_flag = fields[6]
        if online_order_flag == "1":
            order_id = fields[0]
            order_date = fields[2]
            customer_id = fields[10]
            online_orders[order_id] = {
                "order_date": order_date,
                "customer_id": customer_id,
            }

print(len(online_orders))
transactions = []

with details_path.open(encoding="utf-8") as file:
    for line in file:
        fields = line.split("\t")
        order_id = fields[0]
        if order_id in online_orders:
            product_id = fields[4]
            customer_id = online_orders[order_id]["customer_id"]
            line_amount = fields[8]
            order_date = online_orders[order_id]["order_date"]
            transactions.append(
                {
                    "order_id": order_id,
                    "order_date": order_date,
                    "product_id": product_id,
                    "customer_id": customer_id,
                    "line_amount": float(line_amount),
                    "quantity": int(fields[3]),
                    "unit_price": float(fields[6]),
                    "discount_rate": float(fields[7]),
                }
            )

print(len(transactions))

product_names = {}
subcategory_by_product = {}

with products_path.open(encoding="utf-8") as file:
    for line in file:
        fields = line.split("\t")
        product_names[fields[0]] = fields[1]
        subcategory_by_product[fields[0]] = fields[18]

for transaction in transactions:
    product_id = transaction["product_id"]
    transaction["product_name"] = product_names[product_id]

print(transactions[0])

category_names = {}

with categories_path.open(encoding="utf-8") as file:
    for line in file:
        fields = line.split("\t")
        category_names[fields[0]] = fields[1]

print(category_names["1"])


category_by_subcategory = {}

with subcategories_path.open(encoding="utf-8") as file:
    for line in file:
        fields = line.split("\t")
        category_by_subcategory[fields[0]] = fields[1]

for transaction in transactions:
    product_id = transaction["product_id"]
    subcategory_id = subcategory_by_product[product_id]
    category_id = category_by_subcategory[subcategory_id]
    transaction["product_category"] = category_names[category_id]

print(transactions[0]["product_category"])

photo_id_by_product = {}
with product_photos_path.open(encoding="utf-8") as file:
    for line in file:
        fields = line.split("\t")
        photo_id_by_product[fields[0]] = fields[1]

first_product_id = transactions[0]["product_id"]
print(first_product_id, photo_id_by_product[first_product_id])

needed_photo_ids = {photo_id_by_product[row["product_id"]] for row in transactions}
images_dir = Path(__file__).parent / "data" / "images"
images_dir.mkdir(parents=True, exist_ok=True)
path_by_photo_id = {}

with photos_path.open(encoding="utf-8") as file:
    for line in file:
        fields = line.split("+|")
        photo_id, filename = fields[0], fields[4]
        if (
            photo_id not in needed_photo_ids
            or filename == "no_image_available_large.gif"
        ):
            continue
        image_path = images_dir / f"{photo_id}_{filename}"
        image_path.write_bytes(bytes.fromhex(fields[3]))
        path_by_photo_id[photo_id] = image_path.relative_to(
            images_dir.parent
        ).as_posix()

for transaction in transactions:
    photo_id = photo_id_by_product[transaction["product_id"]]
    transaction["image_path"] = path_by_photo_id.get(photo_id, "")

print(transactions[0]["image_path"])

columns = [
    "customer_id",
    "order_id",
    "order_date",
    "product_id",
    "product_name",
    "product_category",
    "quantity",
    "unit_price",
    "discount_rate",
    "line_amount",
    "image_path",
]
csv_path = Path(__file__).parent / "data" / "transactions.csv"
with csv_path.open("w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(transactions)
