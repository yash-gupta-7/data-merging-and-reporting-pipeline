import sys
import subprocess

def install_package(package):
    try:
        import docx
    except ImportError:
        print(f"Installing {package}...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", package])

install_package('python-docx')

from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

def main():
    doc = Document()
    
    title = doc.add_heading('Python Assignment Answers', 0)
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    
    # Q1
    doc.add_heading('Q1 — Conceptual', level=1)
    
    doc.add_heading('json.load()', level=2)
    doc.add_paragraph()
    run = doc.paragraphs[-1].add_run("Definition: ")
    run.bold = True
    doc.paragraphs[-1].add_run("The json.load() function is used to read JSON data from a file-like object and decode it into a Python dictionary.")
    
    doc.add_paragraph()
    run = doc.paragraphs[-1].add_run("When to use: ")
    run.bold = True
    doc.paragraphs[-1].add_run("Use this when you have an actual JSON file (or a file object) that you want to read directly from the disk.")
    
    doc.add_paragraph()
    run = doc.paragraphs[-1].add_run("Example: ")
    run.bold = True
    code_p = doc.add_paragraph("import json\nwith open('data.json', 'r') as f:\n    data = json.load(f)")
    code_p.style = 'Intense Quote'
    
    doc.add_heading('json.loads()', level=2)
    doc.add_paragraph()
    run = doc.paragraphs[-1].add_run("Definition: ")
    run.bold = True
    doc.paragraphs[-1].add_run("The json.loads() function parses a valid JSON-formatted string and decodes it into a Python dictionary. The 's' in 'loads' stands for 'string'.")
    
    doc.add_paragraph()
    run = doc.paragraphs[-1].add_run("When to use: ")
    run.bold = True
    doc.paragraphs[-1].add_run("Use this when you already have the JSON data loaded in memory as a string (for example, receiving a response payload from a web API).")
    
    doc.add_paragraph()
    run = doc.paragraphs[-1].add_run("Example: ")
    run.bold = True
    code_p = doc.add_paragraph("import json\njson_string = '{\"name\": \"Alice\", \"age\": 30}'\ndata = json.loads(json_string)")
    code_p.style = 'Intense Quote'
    
    # Q2
    doc.add_heading('Q2 — Coding', level=1)
    doc.add_paragraph("Here is the implementation using pathlib. It searches recursively and returns the results sorted by file size in descending order.")
    
    q2_code = """from pathlib import Path

def find_large_files(directory, size_mb):
    dir_path = Path(directory)
    # Convert target size (MB) to Bytes
    size_bytes = size_mb * 1024 * 1024
    
    large_files = []
    
    # Search recursively for all files
    for file_path in dir_path.rglob('*'):
        if file_path.is_file():
            file_size_bytes = file_path.stat().st_size
            
            # If the file is strictly larger than size_mb
            if file_size_bytes > size_bytes:
                # Convert back to MB for output requirements
                file_size_mb = file_size_bytes / (1024 * 1024)
                large_files.append((file_path.name, file_size_mb))
                
    # Sort results by file size in descending order (2nd element of tuple)
    large_files.sort(key=lambda x: x[1], reverse=True)
    
    return large_files"""
    
    code_p = doc.add_paragraph(q2_code)
    code_p.style = 'Intense Quote'
    
    # Q3
    doc.add_heading('Q3 — Debug / Analyze', level=1)
    doc.add_paragraph("The bugs have been resolved. Fixes applied:")
    doc.add_paragraph("1. Added `import csv` at the top of the file.", style='List Bullet')
    doc.add_paragraph("2. Handled duplicated headers by fetching the first row of each file using `next(reader)`, and only appending it the first time.", style='List Bullet')
    doc.add_paragraph("3. Added `newline=''` in both `open()` functions to prevent blank spacing issues across platforms like Windows.", style='List Bullet')
    
    q3_code = """import csv

def merge_csv_files(file_list):
    all_data = []
    header_extracted = False
    
    for filename in file_list:
        with open(filename, "r", newline='', encoding='utf-8') as f:
            reader = csv.reader(f)
            try:
                # Read header
                header = next(reader)
                
                # Append header only once
                if not header_extracted:
                    all_data.append(header)
                    header_extracted = True
                
                # Read remaining rows
                for row in reader:
                    all_data.append(row)
                    
            except StopIteration:
                pass # Safely handle an empty csv file
    
    with open("merged.csv", "w", newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerows(all_data)
    
    return len(all_data)"""
    
    code_p = doc.add_paragraph(q3_code)
    code_p.style = 'Intense Quote'
    
    output_path = "assignment_answers.docx"
    doc.save(output_path)
    print(f"Document successfully created: {output_path}")

if __name__ == "__main__":
    main()
