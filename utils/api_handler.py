import requests


# -------------------- FETCH ALL PRODUCTS --------------------
def fetch_all_products():
    """
    Fetches all products from DummyJSON API
    Returns: list of product dictionaries
    """
    url = "https://dummyjson.com/products?limit=100"

    try:
        response = requests.get(url)
        if response.status_code != 200:
            print("❌ Failed to fetch products from API")
            return []

        data = response.json()
        print("✔ Successfully fetched products from API")
        return data.get("products", [])

    except Exception as e:
        print("❌ API Error:", str(e))
        return []


# -------------------- CREATE PRODUCT MAPPING --------------------
def create_product_mapping(api_products):
    """
    Create mapping: numeric_id → product details
    Example: mapping[1] = { 'title': ..., 'category': ... }
    """
    mapping = {}

    for p in api_products:
        pid = p.get("id")  # numeric ID
        if pid:
            mapping[pid] = {
                "title": p.get("title"),
                "category": p.get("category"),
                "brand": p.get("brand"),
                "rating": p.get("rating")
            }

    return mapping


# -------------------- FETCH SINGLE PRODUCT DETAILS --------------------
def fetch_product_details(product_id):
    """
    Fetch single product by numeric ID
    """
    try:
        url = f"https://dummyjson.com/products/{product_id}"
        response = requests.get(url)

        if response.status_code != 200:
            return {"error": "Invalid product ID"}

        return response.json()

    except Exception as e:
        return {"error": str(e)}


# -------------------- ENRICH SALES DATA WITH API INFO --------------------
def enrich_sales_data(transactions, product_mapping):
    """
    Adds API data into each transaction dictionary:
    - API_Category
    - API_Brand
    - API_Rating
    - API_Match
    """
    enriched = []

    for t in transactions:
        try:
            # Convert P101 → 101
            numeric_id = int(t["ProductID"].replace("P", ""))

            # Wrap to API range (1–100)
            numeric_id = numeric_id % 100
            if numeric_id == 0:
                numeric_id = 100

        except:
            numeric_id = None

        api_info = product_mapping.get(numeric_id)

        new_record = t.copy()

        if api_info:
            new_record["API_Category"] = api_info.get("category")
            new_record["API_Brand"] = api_info.get("brand")
            new_record["API_Rating"] = api_info.get("rating")
            new_record["API_Match"] = True
        else:
            new_record["API_Category"] = None
            new_record["API_Brand"] = None
            new_record["API_Rating"] = None
            new_record["API_Match"] = False

        enriched.append(new_record)

    return enriched


# -------------------- SAVE ENRICHED DATA TO TEXT FILE --------------------
def save_enriched_data(enriched_transactions, filename="output/enriched_sales_data.txt"):
    """
    Saves enriched transactions to a pipe-delimited file
    """
    try:
        with open(filename, "w", encoding="utf-8") as f:
            # Header row
            f.write(
                "TransactionID|Date|ProductID|ProductName|Quantity|UnitPrice|"
                "CustomerID|Region|API_Category|API_Brand|API_Rating|API_Match\n"
            )

            # Write rows
            for t in enriched_transactions:
                f.write(
                    f"{t['TransactionID']}|{t['Date']}|{t['ProductID']}|{t['ProductName']}|"
                    f"{t['Quantity']}|{t['UnitPrice']}|{t['CustomerID']}|{t['Region']}|"
                    f"{t.get('API_Category')}|{t.get('API_Brand')}|{t.get('API_Rating')}|{t.get('API_Match')}\n"
                )

        print(f"✔ Enriched data saved to {filename}")

    except Exception as e:
        print("❌ Failed to save enriched data:", str(e))
