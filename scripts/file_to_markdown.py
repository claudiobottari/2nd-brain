#!/usr/bin/env python3
import argparse
import os
import shutil
import sys
from pathlib import Path

# Attempt to import MarkItDown for advanced, native markdown conversion
try:
    from markitdown import MarkItDown
    HAS_MARKITDOWN = True
except ImportError:
    HAS_MARKITDOWN = False

def extract_with_fallbacks(file_path: Path) -> str:
    """
    Manual extraction logic using native reading, pdfplumber, and BeautifulSoup
    as a fallback if MarkItDown is unavailable.
    """
    ext = file_path.suffix.lower()
    content = ""

    if ext in ['.txt', '.md']:
        print(f"Reading {ext} natively...")
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()

    elif ext == '.pdf':
        print("Extracting text from PDF using pdfplumber...")
        try:
            import pdfplumber
        except ImportError:
            sys.exit("Error: pdfplumber is not installed. Run: pip install pdfplumber")
            
        with pdfplumber.open(file_path) as pdf:
            for i, page in enumerate(pdf.pages):
                text = page.extract_text()
                if text:
                    content += text + "\n\n"

    elif ext in ['.html', '.htm']:
        print("Extracting text from HTML using beautifulsoup4...")
        try:
            from bs4 import BeautifulSoup
        except ImportError:
            sys.exit("Error: beautifulsoup4 is not installed. Run: pip install beautifulsoup4")
            
        with open(file_path, 'r', encoding='utf-8') as f:
            soup = BeautifulSoup(f, 'html.parser')
            # Extract text, stripping tags and maintaining basic block spacing
            content = soup.get_text(separator='\n\n', strip=True)
            
    else:
        sys.exit(f"Error: Unsupported file extension '{ext}' for manual extraction.")

    return content

def convert_to_markdown(file_path: Path, output_dir: Path, force_manual: bool):
    """
    Orchestrates the conversion and writes the output to the target directory.
    """
    if not file_path.exists():
        sys.exit(f"Error: File '{file_path}' does not exist.")

    # Prepare output path
    output_dir.mkdir(parents=True, exist_ok=True)
    output_filename = file_path.with_suffix('.md').name
    output_path = output_dir / output_filename

    # Conversion logic
    markdown_content = ""
    
    if HAS_MARKITDOWN and not force_manual:
        print(f"Using Microsoft MarkItDown to convert {file_path.name}...")
        md_converter = MarkItDown()
        try:
            result = md_converter.convert(str(file_path))
            markdown_content = result.text_content
        except Exception as e:
            print(f"MarkItDown conversion failed: {e}. Falling back to manual extraction...")
            markdown_content = extract_with_fallbacks(file_path)
    else:
        markdown_content = extract_with_fallbacks(file_path)

    # Write the clean markdown file
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(markdown_content)
        
    print(f"Success: File saved to {output_path}")

    # Move the original file to archive
    archive_dir = Path("archive")
    archive_dir.mkdir(parents=True, exist_ok=True)
    shutil.move(str(file_path), str(archive_dir / file_path.name))
    print(f"Original file moved to {archive_dir / file_path.name}")

def main():
    parser = argparse.ArgumentParser(
        description="Convert documents (TXT, MD, PDF, HTML) to clean Markdown for ingestion."
    )
    parser.add_argument(
        "input_file", 
        type=str, 
        help="Path to the input file to convert."
    )
    parser.add_argument(
        "--output-dir", 
        type=str, 
        default="raw", 
        help="Directory to save the Markdown file (default: raw/)."
    )
    parser.add_argument(
        "--force-manual", 
        action="store_true", 
        help="Bypass MarkItDown and force manual extraction via pdfplumber/bs4."
    )

    args = parser.parse_args()

    input_path = Path(args.input_file)
    out_dir = Path(args.output_dir)

    convert_to_markdown(input_path, out_dir, args.force_manual)

if __name__ == "__main__":
    main()