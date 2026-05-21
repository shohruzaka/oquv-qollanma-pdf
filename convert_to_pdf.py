from fpdf import FPDF
import re

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 10)
        self.cell(0, 10, 'Dasturlash 2 - O\'quv Qo\'llanma', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Sahifa {self.page_no()}', 0, 0, 'C')

def generate_pdf(md_file, pdf_file):
    pdf = PDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Simple Arial-like fonts (fpdf2 defaults) don't support all UTF-8 characters well.
    # We use 'helvetica' which is standard but might miss some Uzbek glyphs.
    pdf.set_font("helvetica", size=11)

    with open(md_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    print(f"Generating {pdf_file}...")

    in_code_block = False
    for line in lines:
        line = line.strip('\n')
        
        if line.startswith('```'):
            in_code_block = not in_code_block
            continue
            
        if in_code_block:
            pdf.set_font("courier", size=9)
            pdf.multi_cell(0, 5, line)
            continue
        
        pdf.set_font("helvetica", size=11)
        if line.startswith('# '):
            pdf.ln(10)
            pdf.set_font("helvetica", 'B', 16)
            pdf.multi_cell(0, 10, line[2:], align='C')
            pdf.ln(5)
        elif line.startswith('## '):
            pdf.ln(5)
            pdf.set_font("helvetica", 'B', 14)
            pdf.multi_cell(0, 10, line[3:])
        elif line.startswith('### '):
            pdf.set_font("helvetica", 'B', 12)
            pdf.multi_cell(0, 8, line[4:])
        elif line.startswith('> '):
            pdf.set_font("helvetica", 'I', 11)
            pdf.set_text_color(0, 102, 204)
            pdf.multi_cell(0, 7, line[2:])
            pdf.set_text_color(0, 0, 0)
        elif line.strip():
            # Strip markdown bold for simplicity in this basic PDF
            clean_line = line.replace('**', '')
            pdf.multi_cell(0, 6, clean_line, align='J')
        else:
            pdf.ln(3)

    pdf.output(pdf_file)
    print("PDF created successfully.")

if __name__ == "__main__":
    try:
        generate_pdf("Cplusplus_Darslik_Xomaki.md", "Dasturlash_2_Darslik.pdf")
    except Exception as e:
        print(f"PDF Error: {e}")
