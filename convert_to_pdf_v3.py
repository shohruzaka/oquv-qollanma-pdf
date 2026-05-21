from fpdf import FPDF
import os

def generate_pdf_v3(md_file, pdf_file):
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    pdf.set_left_margin(20)
    pdf.set_right_margin(20)
    
    W = 170 # Fixed width for A4 with 20mm margins
    
    pdf.set_font("helvetica", size=11)

    with open(md_file, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    print(f"PDF tayyorlanmoqda: {pdf_file}...")

    in_code = False
    for line in lines:
        line = line.strip('\n')
        
        if line.startswith('```'):
            in_code = not in_code
            continue
            
        if in_code:
            pdf.set_font("courier", size=9)
            # Ensure line isn't too long
            if len(line) > 80:
                line = line[:77] + "..."
            pdf.multi_cell(W, 5, line.encode('latin-1', 'replace').decode('latin-1'))
            continue
            
        pdf.set_font("helvetica", size=11)
        if line.startswith('# '):
            pdf.ln(10)
            pdf.set_font("helvetica", 'B', 16)
            pdf.multi_cell(W, 10, line[2:].upper(), align='C')
        elif line.startswith('## '):
            pdf.ln(5)
            pdf.set_font("helvetica", 'B', 14)
            pdf.multi_cell(W, 10, line[3:])
        elif line.startswith('> '):
            pdf.set_font("helvetica", 'I', 11)
            pdf.multi_cell(W, 7, "   " + line[2:])
        elif line.strip():
            clean = line.replace('**', '').encode('latin-1', 'replace').decode('latin-1')
            pdf.multi_cell(W, 6, clean)
        else:
            pdf.ln(2)

    pdf.output(pdf_file)
    print("PDF yaratildi.")

if __name__ == "__main__":
    generate_pdf_v3("Cplusplus_Darslik_Xomaki.md", "Dasturlash_2_Darslik.pdf")
