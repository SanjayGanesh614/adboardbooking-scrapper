import json, os
from scraper import fetch_boards_generator, attach_pricing_parallel

os.makedirs("output", exist_ok=True)

print("Starting Residential scraping (Incremental Mode)...")

output_file = "output/residential_full.json"
category = "RESIDENTIAL"

with open(output_file, "w", encoding="utf-8") as f:
    f.write("[\n")  # Start of JSON array
    
    first_batch = True
    
    for batch in fetch_boards_generator(category):
        # Fetch pricing for this batch only
        try:
            batch_with_pricing = attach_pricing_parallel(batch)
            
            if not batch_with_pricing:
                continue

            # Write each board to file
            # Write each board to file
            for board in batch_with_pricing:
                if not first_batch:
                    f.write(",\n")
                else:
                    first_batch = False
                    
                json.dump(board, f, indent=2, ensure_ascii=False)
            
            # Flush to ensure data is written to disk
            f.flush()
            
        except Exception as e:
            print(f"Error processing batch: {e}")

    f.write("\n]")  # End of JSON array

print(f"Residential dataset saved to {output_file}")
