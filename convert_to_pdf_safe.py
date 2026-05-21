from fpdf import FPDF
import os
import re

def generate_safe_pdf(md_file, pdf_file):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    pdf.set_left_margin(20)
    pdf.set_right_margin(20)
    W = 170
    
    pdf.set_font("helvetica", size=11)
    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # STRIP ALL NON-LATIN1 CHARACTERS (including emojis)
    # This is to ensure fpdf2 doesn't crash
    content = content.encode('ascii', 'ignore').decode('ascii')

    print(f"Safe PDF tayyorlanmoqda: {pdf_file}...")
    lines = content.split('\n')
    in_code = False
    for line in lines:
        line = line.strip('\n')
        if line.startswith('```'):
            in_code = not in_code
            continue
        if in_code:
            pdf.set_font("courier", size=9)
            pdf.multi_cell(W, 5, line[:90])
            continue
        pdf.set_font("helvetica", size=11)
        if line.startswith('# '):
            pdf.ln(5)
            pdf.set_font("helvetica", 'B', 16)
            pdf.multi_cell(W, 10, line[2:].upper(), align='C')
        elif line.startswith('## '):
            pdf.ln(3)
            pdf.set_font("helvetica", 'B', 13)
            pdf.multi_cell(W, 8, line[3:])
        elif line.strip():
            pdf.set_font("helvetica", size=10)
            pdf.multi_cell(W, 5, line)
        else:
            pdf.ln(2)

    pdf.output(pdf_file)
    print("Safe PDF yaratildi.")

if __name__ == "__main__":
    generate_safe_pdf("Cplusplus_Darslik_Xomaki.md", "Dasturlash_2_Darslik.pdf")
