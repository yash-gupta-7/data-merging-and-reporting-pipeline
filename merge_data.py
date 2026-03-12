import csv
import json
from pathlib import Path
from datetime import datetime

def main():
    # Find all data CSV files using pathlib.glob()
    # Looking for files matching 'data*.csv' or we can just look for 'data1.csv', etc.
    # The requirement says "Use a loop with pathlib.glob() to automatically locate the files."
    csv_files = list(Path('.').glob('data*.csv'))
    
    all_rows = []
    
    # Read all CSV files and combine all rows into a single list of dictionaries
    for file_path in csv_files:
        with open(file_path, mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                all_rows.append(row)
                
    # Remove Duplicate Rows
    # Rows are duplicates if all fields match: date, product, qty, price
    unique_rows = []
    seen = set()
    
    for row in all_rows:
        # Tuple uniquely identifying a row based on required fields
        identifier = (row['date'], row['product'], row['qty'], row['price'])
        if identifier not in seen:
            seen.add(identifier)
            unique_rows.append(row)
            
    # Calculate total revenue per product across all stores
    revenue_by_product = {}
    total_revenue = 0.0
    
    for row in unique_rows:
        product = row['product']
        qty = float(row['qty'])
        price = float(row['price'])
        revenue = qty * price
        
        if product not in revenue_by_product:
            revenue_by_product[product] = 0.0
            
        revenue_by_product[product] += revenue
        total_revenue += revenue

    # Export Results
    
    # (a) merged_sales.csv
    # Sort the unique rows by date
    unique_rows.sort(key=lambda x: x['date'])
    
    with open('merged_sales.csv', mode='w', encoding='utf-8', newline='') as f:
        fieldnames = ['date', 'product', 'qty', 'price']
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        if unique_rows:
            writer.writeheader()
            writer.writerows(unique_rows)
            
    # Format current time to match example like "2025-01-18T14:30:00"
    current_time = datetime.now().replace(microsecond=0).isoformat()

    # Create metadata
    metadata = {
        "files_processed": len(csv_files),
        "total_rows": len(unique_rows),
        "total_revenue": round(total_revenue, 2),
        "generated_at": current_time
    }
    
    # Round revenue_by_product totals for cleaner JSON
    for product in revenue_by_product:
        revenue_by_product[product] = round(revenue_by_product[product], 2)
        
    summary = {
        "metadata": metadata,
        "revenue_by_product": revenue_by_product
    }
    
    # (b) revenue_summary.json
    with open('revenue_summary.json', mode='w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2)

if __name__ == "__main__":
    main()
