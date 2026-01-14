from utils.data_processor import (
    calculate_total_revenue,
    region_wise_sales,
    top_selling_products,
    customer_analysis,
    daily_sales_trend,
    find_peak_sales_day,
    low_performing_products
)


def generate_sales_report(filtered_data, enriched_data, filename="output/sales_report.txt"):
    """
    Generates a complete text-based report summarizing:
    - Summary
    - Region-wise performance
    - Top 5 products
    - Customer purchase behavior
    - Daily sales trend
    - Peak sales day
    - Low performing products
    - Enrichment summary
    """

    try:
        with open(filename, "w", encoding="utf-8") as f:

            f.write("============================================\n")
            f.write("            SALES ANALYTICS REPORT\n")
            f.write("============================================\n\n")

            # --------------------------------------------------
            # 1. SUMMARY SECTION
            # --------------------------------------------------
            total_revenue = calculate_total_revenue(filtered_data)
            f.write("SUMMARY\n")
            f.write("--------------------------------------------\n")
            f.write(f"Total Transactions (After Filter): {len(filtered_data)}\n")
            f.write(f"Total Revenue: ₹{total_revenue}\n\n")

            # --------------------------------------------------
            # 2. REGION WISE SALES
            # --------------------------------------------------
            region_data = region_wise_sales(filtered_data)
            f.write("REGION-WISE SALES PERFORMANCE\n")
            f.write("--------------------------------------------\n")

            for region, info in region_data.items():
                f.write(
                    f"{region}: Total Sales = ₹{info['total_sales']}, "
                    f"Transactions = {info['transaction_count']}, "
                    f"Share = {info['percentage']}%\n"
                )
            f.write("\n")

            # --------------------------------------------------
            # 3. TOP PRODUCTS
            # --------------------------------------------------
            top5 = top_selling_products(filtered_data)
            f.write("TOP 5 SELLING PRODUCTS\n")
            f.write("--------------------------------------------\n")
            for name, qty, rev in top5:
                f.write(f"{name} - Qty Sold: {qty}, Revenue: ₹{rev}\n")
            f.write("\n")

            # --------------------------------------------------
            # 4. CUSTOMER PURCHASE ANALYSIS
            # --------------------------------------------------
            customers = customer_analysis(filtered_data)
            f.write("CUSTOMER PURCHASE ANALYSIS\n")
            f.write("--------------------------------------------\n")

            for cid, info in customers.items():
                f.write(
                    f"{cid} - Total Spent: ₹{info['total_spent']}, "
                    f"Purchases: {info['purchase_count']}, "
                    f"Avg Order: ₹{info['avg_order_value']}, "
                    f"Products: {info['products_bought']}\n"
                )
            f.write("\n")

            # --------------------------------------------------
            # 5. DAILY SALES TREND
            # --------------------------------------------------
            daily = daily_sales_trend(filtered_data)
            f.write("DAILY SALES TREND\n")
            f.write("--------------------------------------------\n")
            for date, stats in daily.items():
                f.write(
                    f"{date}: Revenue ₹{stats['revenue']}, "
                    f"Transactions {stats['transaction_count']}, "
                    f"Unique Customers {stats['unique_customers']}\n"
                )
            f.write("\n")

            # --------------------------------------------------
            # 6. PEAK SALES DAY
            # --------------------------------------------------
            peak_date, peak_rev, peak_count = find_peak_sales_day(filtered_data)
            f.write("PEAK SALES DAY\n")
            f.write("--------------------------------------------\n")
            f.write(
                f"Peak Date: {peak_date}\n"
                f"Revenue: ₹{peak_rev}\n"
                f"Transactions: {peak_count}\n\n"
            )

            # --------------------------------------------------
            # 7. LOW PERFORMING PRODUCTS
            # --------------------------------------------------
            low = low_performing_products(filtered_data)
            f.write("LOW PERFORMING PRODUCTS (Qty < 10)\n")
            f.write("--------------------------------------------\n")
            for name, qty, rev in low:
                f.write(f"{name}: Qty={qty}, Revenue=₹{rev}\n")
            f.write("\n")

            # --------------------------------------------------
            # 8. API ENRICHMENT SUMMARY
            # --------------------------------------------------
            api_match_count = len([t for t in enriched_data if t.get("API_Match")])
            api_total = len(enriched_data)
            percent = round((api_match_count / api_total) * 100, 2)

            f.write("API ENRICHMENT SUMMARY\n")
            f.write("--------------------------------------------\n")
            f.write(f"Total Records Enriched: {api_match_count}/{api_total}\n")
            f.write(f"Match Percentage: {percent}%\n")
            f.write("Data enriched using DummyJSON Product API.\n")

        print("✔ Report successfully created at:", filename)

    except Exception as e:
        print("❌ Error generating report:", str(e))
