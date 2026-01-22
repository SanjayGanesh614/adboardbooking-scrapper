import json, os
from scraper import fetch_boards_generator, attach_pricing_parallel

os.makedirs("output", exist_ok=True)

print("Starting Office scraping (Incremental Mode)...")

output_file = "output/office_full.json"
category = "OFFICE"  # Changed from CORPORATE to OFFICE based on working payload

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
            for board in batch_with_pricing:
                try:
                    # Serialize prior to writing to ensure data is valid (Safety Fix)
                    board_json = json.dumps(board, indent=2, ensure_ascii=False)
                except Exception as e:
                    print(f"Skipping invalid board: {e}")
                    continue

                if not first_batch:
                    f.write(",\n")
                else:
                    first_batch = False
                    
                f.write(board_json)
            
            # Flush to ensure data is written to disk
            f.flush()
            
        except Exception as e:
            print(f"Error processing batch: {e}")

    f.write("\n]")  # End of JSON array

print(f"Office dataset saved to {output_file}")
