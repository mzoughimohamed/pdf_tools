import fitz
import argparse
import os
import math

def parse_args():
    parser = argparse.ArgumentParser(description="Split a PDF into parts by page count")
    parser.add_argument("input", help="Path to the input PDF file")
    parser.add_argument("-o", "--output", default="./split", help="Output directory (default: ./split)")
    parser.add_argument("-n", "--pages-per-part", type=int, required=True, help="Number of pages per part")
    parser.add_argument("-p", "--pages", default="all", help='Pages to consider: "all", single "3", or range "1-5"')
    return parser.parse_args()

def parse_pages(pages_arg, total_pages):
    if pages_arg == "all":
        return list(range(total_pages))
    elif "-" in pages_arg:
        start, end = pages_arg.split("-")
        start = max(0, int(start) - 1)
        end = min(total_pages, int(end))
        return list(range(start, end))
    else:
        page = int(pages_arg) - 1
        if 0 <= page < total_pages:
            return [page]
        else:
            raise ValueError(f"Page {pages_arg} out of range (1-{total_pages})")

def main():
    args = parse_args()

    if not os.path.exists(args.input):
        print(f"Error: File '{args.input}' not found.")
        return

    if args.pages_per_part < 1:
        print("Error: --pages-per-part must be at least 1.")
        return

    os.makedirs(args.output, exist_ok=True)

    doc = fitz.open(args.input)
    base_name = os.path.splitext(os.path.basename(args.input))[0]

    try:
        pages_to_split = parse_pages(args.pages, doc.page_count)
    except ValueError as e:
        print(f"Error: {e}")
        return

    total_pages = len(pages_to_split)
    num_parts = math.ceil(total_pages / args.pages_per_part)
    pad = len(str(num_parts))

    print(f"Splitting '{args.input}' → {num_parts} part(s) of {args.pages_per_part} page(s) each")
    print(f"Total pages considered: {total_pages} | Output: '{args.output}/'")
    print()

    for part_idx in range(num_parts):
        part_num = part_idx + 1
        chunk = pages_to_split[part_idx * args.pages_per_part : (part_idx + 1) * args.pages_per_part]

        out_doc = fitz.open()
        out_doc.insert_pdf(doc, from_page=chunk[0], to_page=chunk[-1])

        output_filename = os.path.join(args.output, f"{base_name}_part_{str(part_num).zfill(pad)}.pdf")
        out_doc.save(output_filename)
        out_doc.close()

        page_range_label = f"pages {chunk[0]+1}–{chunk[-1]+1}"
        print(f"  ✓ Part {part_num:>{pad}} → {output_filename}  ({page_range_label})")

    doc.close()
    print(f"\nDone. {num_parts} PDF(s) saved to '{args.output}/'")

if __name__ == "__main__":
    main()