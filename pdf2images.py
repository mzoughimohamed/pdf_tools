import fitz
import argparse
import os

def parse_args():
    parser = argparse.ArgumentParser(description="Convert PDF pages to images")
    parser.add_argument("input", help="Path to the input PDF file")
    parser.add_argument("-o", "--output", default="./images", help="Output directory (default: current directory)")
    parser.add_argument("-z", "--zoom", type=float, default=4.0, help="Zoom factor for resolution (default: 4.0 = 72 * 4= 288 DPI)")
    parser.add_argument("-p", "--pages", default="all", help='Pages to extract: "all", single "3", or range "1-5"')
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

    os.makedirs(args.output, exist_ok=True)

    doc = fitz.open(args.input)
    base_name = os.path.splitext(os.path.basename(args.input))[0]
    mat = fitz.Matrix(args.zoom, args.zoom)

    try:
        pages_to_extract = parse_pages(args.pages, doc.page_count)
    except ValueError as e:
        print(f"Error: {e}")
        return

    print(f"Extracting {len(pages_to_extract)} page(s) from '{args.input}' → '{args.output}/'")

    for page_num in pages_to_extract:
        page = doc.load_page(page_num)
        pix = page.get_pixmap(matrix=mat)
        output_filename = os.path.join(args.output, f"{base_name}_page_{page_num + 1}.png")
        pix.save(output_filename)
        print(f"  ✓ Page {page_num + 1:>3} → {output_filename}")

    print(f"\nDone. {len(pages_to_extract)} image(s) saved to '{args.output}/'")

if __name__ == "__main__":
    main()