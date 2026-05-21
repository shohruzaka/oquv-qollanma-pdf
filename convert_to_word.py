import os
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
import re

def markdown_to_word(md_file, docx_file):
    doc = Document()
    
    # Set default styles
    style = doc.styles['Normal']
    font = style.font
    font.name = 'Times New Roman'
    font.size = Pt(11)

    with open(md_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    print(f"Converting {md_file} to {docx_file}...")

    in_code_block = False
    
    for line in lines:
        line = line.strip('\n')
        
        # Code block handling
        if line.startswith('```'):
            in_code_block = not in_code_block
            continue
            
        if in_code_block:
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Pt(20)
            run = p.add_run(line)
            run.font.name = 'Consolas'
            run.font.size = Pt(9)
            continue

        # Headers
        if line.startswith('# '):
            h = doc.add_heading(line[2:], level=1)
            h.alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif line.startswith('## '):
            doc.add_heading(line[3:], level=2)
        elif line.startswith('### '):
            doc.add_heading(line[4:], level=3)
        
        # Horizontal rules
        elif line.strip() == '---':
            doc.add_paragraph('__________________________________________________').alignment = WD_ALIGN_PARAGRAPH.CENTER
            
        # Blockquotes / Callouts
        elif line.startswith('> '):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Pt(15)
            run = p.add_run(line[2:])
            run.font.italic = True
            run.font.color.rgb = RGBColor(0, 102, 204) # Blueish for callouts
            
        # Tables (Very basic handling)
        elif '|' in line:
            # Skip separator lines
            if '-|' in line or '|-' in line:
                continue
            doc.add_paragraph(line).paragraph_format.alignment = WD_ALIGN_PARAGRAPH.LEFT
            
        # Plain text
        elif line.strip():
            # Basic bold handling **text**
            parts = re.split(r'(\*\*.*?\*\*)', line)
            p = doc.add_paragraph()
            for part in parts:
                if part.startswith('**') and part.endswith('**'):
                    run = p.add_run(part[2:-2])
                    run.bold = True
                else:
                    p.add_run(part)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        
        else:
            # Empty line
            doc.add_paragraph('')

    doc.save(docx_file)
    print("Word document created successfully.")

if __name__ == "__main__":
    markdown_to_word("Cplusplus_Darslik_Xomaki.md", "Dasturlash_2_Darslik.docx")
