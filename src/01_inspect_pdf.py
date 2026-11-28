"""
Step 1: Inspect PDF structure, extract page-level text, identify tables and content.
"""
import os
import sys
import json
import pymupdf  # PyMuPDF
import pdfplumber
import pandas as pd

PDF_PATH = "Pragati_Prativedan_Inner_Page_2025_01_raw report.pdf"

def inspect_pdf():
    if not os.path.exists(PDF_PATH):
        print(f"Error: PDF not found at {PDF_PATH}")
        sys.exit(1)

    print(f"Inspecting: {PDF_PATH}")
    doc = pymupdf.open(PDF_PATH)
    total_pages = len(doc)
    print(f"Total pages: {total_pages}")

    inventory = []
    full_text_records = []

    for page_idx in range(total_pages):
        page_num = page_idx + 1
        page = doc[page_idx]
        text = page.get_text("text").strip()
        text_len = len(text)
        has_images = len(page.get_images()) > 0
        lines = [line.strip() for line in text.split("\n") if line.strip()]
        first_few_lines = " | ".join(lines[:3]) if lines else "NO_TEXT"

        # Determine extraction confidence and method
        if text_len > 100:
            method = "PyMuPDF text extraction"
            confidence = "High"
            is_scanned = False
        elif text_len > 0:
            method = "PyMuPDF text extraction (sparse)"
            confidence = "Medium"
            is_scanned = False
        else:
            method = "Image / Scanned / No text"
            confidence = "Low (OCR needed if data exists)"
            is_scanned = True

        inventory.append({
            "pdf_page_number": page_num,
            "char_count": text_len,
            "line_count": len(lines),
            "has_images": has_images,
            "is_scanned": is_scanned,
            "extraction_method": method,
            "extraction_confidence": confidence,
            "first_few_lines": first_few_lines
        })

        full_text_records.append({
            "page": page_num,
            "text": text
        })

    # Save page inventory raw
    df_inv = pd.DataFrame(inventory)
    os.makedirs("output/data/raw", exist_ok=True)
    df_inv.to_csv("output/data/raw/preliminary_page_inventory.csv", index=False, encoding="utf-8-sig")
    print("Preliminary page inventory saved to output/data/raw/preliminary_page_inventory.csv")

    with open("output/data/raw/extracted_text_all_pages.json", "w", encoding="utf-8") as f:
        json.dump(full_text_records, f, ensure_ascii=False, indent=2)
    print("Full text extracted and saved to output/data/raw/extracted_text_all_pages.json")

    # Print summary statistics
    print("\n--- Summary Statistics ---")
    print(f"Pages with text: {(df_inv['char_count'] > 0).sum()} / {total_pages}")
    print(f"Pages with >100 chars: {(df_inv['char_count'] > 100).sum()} / {total_pages}")
    print(f"Pages with 0 chars: {(df_inv['char_count'] == 0).sum()} / {total_pages}")

    # Inspect key regions mentioned in prompt:
    # Pages 18-21 (budget), 22-23 (tourist arrival), 24-27 (events), 46-48 (assistance), 55-70 (destinations/accommodation)
    key_ranges = [
        ("Budget & Expenditure", range(18, 22)),
        ("Tourist Arrivals", range(22, 24)),
        ("Events & Activities", range(24, 28)),
        ("Tourist Assistance", range(46, 49)),
        ("Destinations & Accommodations", range(55, 71))
    ]

    print("\n--- Key Range Text Previews ---")
    for name, r in key_ranges:
        print(f"\n=== Section: {name} (Pages {min(r)} - {max(r)}) ===")
        for p in r:
            if p <= total_pages:
                rec = full_text_records[p - 1]
                t = rec["text"]
                first_lines = "\n".join(t.split("\n")[:5]) if t else "[NO TEXT]"
                print(f"[Page {p}]: length={len(t)} chars | First lines:\n{first_lines}\n---")

if __name__ == "__main__":
    inspect_pdf()
