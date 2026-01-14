from utils.file_handler import read_sales_file
from utils.data_processor import (
    clean_sales_data,
    validate_and_filter,
    calculate_total_revenue,
    region_wise_sales,
    top_selling_products,
    customer_analysis,
    daily_sales_trend,
    find_peak_sales_day,
    low_performing_products
)
from utils.api_handler import (
    fetch_all_products,
    create_product_mapping,
    enrich_sales_data,
    save_enriched_data,
)
from utils.report_generator import generate_sales_report


def main():
    print("\n==========================================")
    print("        SALES ANALYTICS SYSTEM")
    print("==========================================\n")

    try:
        # 1️⃣ READ DATA
        print("[1/10] Reading sales data...")
        file_path = "data/sales_data.txt"
        raw_rows = read_sales_file(file_path)
        print(f"✓ Successfully read {len(raw_rows)} transactions\n")

        # 2️⃣ CLEAN DATA
        print("[2/10] Parsing and cleaning data...")
        total, invalid, valid, cleaned_data = clean_sales_data(raw_rows)
        print(f"✓ Parsed {valid} clean records (Invalid: {invalid})\n")

        # 3️⃣ SHOW POSSIBLE FILTERS
        print("[3/10] Filter Options Available:")
        regions = sorted(list(set([t["Region"] for t in cleaned_data])))
        print("Regions:", ", ".join(regions))

        amounts = [t["Quantity"] * t["UnitPrice"] for t in cleaned_data]
        print(f"Amount Range: ₹{min(amounts)} - ₹{max(amounts)}\n")

        apply_filter = input("Do you want to filter the data? (y/n): ").strip().lower()

        region_filter = None
        min_amount = None
        max_amount = None

        if apply_filter == "y":
            print("\nEnter filter criteria:")
            region_filter = input("Filter by region (leave blank for none): ").strip()
            region_filter = region_filter if region_filter else None

            try:
                min_amount = input("Minimum amount (blank = none): ").strip()
                min_amount = float(min_amount) if min_amount else None

                max_amount = input("Maximum amount (blank = none): ").strip()
                max_amount = float(max_amount) if max_amount else None
            except:
                print("Invalid amount input. Ignoring amount filters.")

        # 4️⃣ VALIDATE & FILTER
        print("\n[4/10] Validating transactions...")
        filtered_data, summary = validate_and_filter(
            cleaned_data, region_filter, min_amount, max_amount
        )

        print(f"✓ Valid: {summary['final_count']} | Invalid Filtered: {summary['filtered_by_region'] + summary['filtered_by_amount']}\n")

        # 5️⃣ ANALYTICS
        print("[5/10] Analyzing sales data...")
        total_revenue = calculate_total_revenue(filtered_data)
        region_stats = region_wise_sales(filtered_data)
        tops = top_selling_products(filtered_data)
        cust_stats = customer_analysis(filtered_data)
        daily = daily_sales_trend(filtered_data)
        peak = find_peak_sales_day(filtered_data)
        low_perf = low_performing_products(filtered_data)
        print("✓ Analysis complete\n")

        # 6️⃣ FETCH API PRODUCTS
        print("[6/10] Fetching product data from API...")
        api_products = fetch_all_products()
        print(f"✓ Fetched {len(api_products)} products\n")

        # 7️⃣ ENRICH DATA
        print("[7/10] Enriching sales data...")
        product_mapping = create_product_mapping(api_products)
        enriched_data = enrich_sales_data(filtered_data, product_mapping)
        enrichment_success = sum(1 for t in enriched_data if t["API_Match"])
        print(f"✓ Enriched {enrichment_success}/{len(enriched_data)} records\n")

        # 8️⃣ SAVE ENRICHED DATA
        print("[8/10] Saving enriched data...")
        save_enriched_data(enriched_data, filename="output/enriched_sales_data.txt")
        print("✓ Saved to: output/enriched_sales_data.txt\n")

        # 9️⃣ GENERATE REPORT
        print("[9/10] Generating report...")
        generate_sales_report(filtered_data, enriched_data, "output/sales_report.txt")
        print("✓ Report saved to: output/sales_report.txt\n")

        # 🔟 COMPLETE
        print("[10/10] Process Complete!")
        print("==========================================")

    except Exception as e:
        print("\n❌ ERROR OCCURRED:")
        print(str(e))
        print("Program handled the error gracefully and will exit now.")


if __name__ == "__main__":
    main()
