def clean_sales_data(raw_rows):
    total_records = len(raw_rows)
    invalid_count = 0
    cleaned_data = []

    for row in raw_rows:
        parts = row.split("|")

        if len(parts) != 8:
            invalid_count += 1
            continue

        transaction_id, date, product_id, product_name, quantity, unit_price, customer_id, region = parts

        if not transaction_id.startswith("T"):
            invalid_count += 1
            continue

        if customer_id.strip() == "" or region.strip() == "":
            invalid_count += 1
            continue

        quantity = quantity.replace(",", "")
        if not quantity.isdigit():
            invalid_count += 1
            continue
        quantity = int(quantity)
        if quantity <= 0:
            invalid_count += 1
            continue

        unit_price = unit_price.replace(",", "")
        try:
            unit_price = float(unit_price)
        except:
            invalid_count += 1
            continue
        if unit_price <= 0:
            invalid_count += 1
            continue

        product_name = product_name.replace(",", " ")

        cleaned_data.append({
            "TransactionID": transaction_id,
            "Date": date,
            "ProductID": product_id,
            "ProductName": product_name,
            "Quantity": quantity,
            "UnitPrice": unit_price,
            "CustomerID": customer_id,
            "Region": region
        })

    valid_count = len(cleaned_data)
    return total_records, invalid_count, valid_count, cleaned_data


def calculate_total_revenue(cleaned_data):
    total_revenue = 0
    for item in cleaned_data:
        total_revenue += item["Quantity"] * item["UnitPrice"]
    return total_revenue


def get_top_selling_product(cleaned_data):
    product_sales = {}
    for item in cleaned_data:
        name = item["ProductName"]
        qty = item["Quantity"]
        product_sales[name] = product_sales.get(name, 0) + qty
    top_product = max(product_sales, key=product_sales.get)
    return top_product, product_sales[top_product]


def sales_by_region(cleaned_data):
    region_sales = {}
    for item in cleaned_data:
        region = item["Region"]
        revenue = item["Quantity"] * item["UnitPrice"]
        region_sales[region] = region_sales.get(region, 0) + revenue
    return region_sales


def most_frequent_customer(cleaned_data):
    customer_count = {}
    for item in cleaned_data:
        cust = item["CustomerID"]
        customer_count[cust] = customer_count.get(cust, 0) + 1
    top_customer = max(customer_count, key=customer_count.get)
    return top_customer, customer_count[top_customer]


def product_category_trends(cleaned_data):
    category_sales = {}
    for item in cleaned_data:
        name = item["ProductName"]
        qty = item["Quantity"]
        if "Laptop" in name:
            cat = "Laptop"
        elif "Mouse" in name:
            cat = "Mouse"
        elif "Keyboard" in name:
            cat = "Keyboard"
        elif "Monitor" in name:
            cat = "Monitor"
        elif "Headphones" in name:
            cat = "Headphones"
        elif "USB Cable" in name:
            cat = "USB Cable"
        elif "Webcam" in name:
            cat = "Webcam"
        else:
            cat = "Other"
        category_sales[cat] = category_sales.get(cat, 0) + qty
    return category_sales


def region_wise_sales(transactions):
    region_data = {}
    total_revenue = 0

    for t in transactions:
        region = t["Region"]
        revenue = t["Quantity"] * t["UnitPrice"]
        total_revenue += revenue

        if region not in region_data:
            region_data[region] = {"total_sales": 0, "transaction_count": 0}

        region_data[region]["total_sales"] += revenue
        region_data[region]["transaction_count"] += 1

    for region in region_data:
        region_data[region]["percentage"] = round(
            (region_data[region]["total_sales"] / total_revenue) * 100, 2
        )

    sorted_region_data = dict(
        sorted(region_data.items(), key=lambda x: x[1]["total_sales"], reverse=True)
    )

    return sorted_region_data


def top_selling_products(transactions, n=5):
    product_totals = {}

    for t in transactions:
        name = t["ProductName"]
        qty = t["Quantity"]
        revenue = t["Quantity"] * t["UnitPrice"]

        if name not in product_totals:
            product_totals[name] = {"qty": 0, "revenue": 0}

        product_totals[name]["qty"] += qty
        product_totals[name]["revenue"] += revenue

    sorted_products = sorted(
        [(name, data["qty"], data["revenue"]) for name, data in product_totals.items()],
        key=lambda x: x[1],
        reverse=True
    )

    return sorted_products[:n]


def customer_analysis(transactions):
    customer_stats = {}
    for t in transactions:
        cid = t["CustomerID"]
        amount = t["Quantity"] * t["UnitPrice"]
        product = t["ProductName"]

        if cid not in customer_stats:
            customer_stats[cid] = {
                "total_spent": 0,
                "purchase_count": 0,
                "products_bought": set()
            }

        customer_stats[cid]["total_spent"] += amount
        customer_stats[cid]["purchase_count"] += 1
        customer_stats[cid]["products_bought"].add(product)

    for cid, data in customer_stats.items():
        data["avg_order_value"] = round(data["total_spent"] / data["purchase_count"], 2)
        data["products_bought"] = list(data["products_bought"])

    sorted_data = dict(
        sorted(customer_stats.items(), key=lambda x: x[1]["total_spent"], reverse=True)
    )

    return sorted_data


def daily_sales_trend(transactions):
    daily_data = {}
    for t in transactions:
        date = t["Date"]
        amount = t["Quantity"] * t["UnitPrice"]
        cid = t["CustomerID"]

        if date not in daily_data:
            daily_data[date] = {
                "revenue": 0,
                "transaction_count": 0,
                "unique_customers": set()
            }

        daily_data[date]["revenue"] += amount
        daily_data[date]["transaction_count"] += 1
        daily_data[date]["unique_customers"].add(cid)

    final_output = {}
    for date, info in sorted(daily_data.items()):
        final_output[date] = {
            "revenue": info["revenue"],
            "transaction_count": info["transaction_count"],
            "unique_customers": len(info["unique_customers"])
        }

    return final_output


def find_peak_sales_day(transactions):
    trend = daily_sales_trend(transactions)
    peak_date = max(trend.items(), key=lambda x: x[1]["revenue"])
    date = peak_date[0]
    revenue = peak_date[1]["revenue"]
    count = peak_date[1]["transaction_count"]
    return date, revenue, count


def low_performing_products(transactions, threshold=10):
    product_totals = {}
    for t in transactions:
        name = t["ProductName"]
        qty = t["Quantity"]
        revenue = t["Quantity"] * t["UnitPrice"]
        if name not in product_totals:
            product_totals[name] = {"qty": 0, "revenue": 0}
        product_totals[name]["qty"] += qty
        product_totals[name]["revenue"] += revenue

    low_products = [
        (name, data["qty"], data["revenue"])
        for name, data in product_totals.items()
        if data["qty"] < threshold
    ]
    low_products.sort(key=lambda x: x[1])
    return low_products


def validate_and_filter(transactions, region=None, min_amount=None, max_amount=None):
    filtered = []
    filtered_by_region = 0
    filtered_by_amount = 0

    for item in transactions:
        amount = item["Quantity"] * item["UnitPrice"]

        if region and item["Region"] != region:
            filtered_by_region += 1
            continue

        if min_amount and amount < min_amount:
            filtered_by_amount += 1
            continue

        if max_amount and amount > max_amount:
            filtered_by_amount += 1
            continue

        filtered.append(item)

    summary = {
        "total_input": len(transactions),
        "filtered_by_region": filtered_by_region,
        "filtered_by_amount": filtered_by_amount,
        "final_count": len(filtered)
    }

    return filtered, summary