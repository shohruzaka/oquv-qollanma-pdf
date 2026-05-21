from fpdf import FPDF
import os

class SimplePDF(FPDF):
    def header(self):
        self.set_font('helvetica', 'B', 12)
        self.cell(0, 10, 'Dasturlash 2 - O\'quv Qo\'llanma', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 8)
        self.cell(0, 10, f'Sahifa {self.page_no()}', 0, 0, 'C')

def generate_clean_pdf(md_file, pdf_file):
    pdf = SimplePDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()
    
    # Using standard core fonts.
    # Note: Special Uzbek characters might be replaced by fpdf2.
    pdf.set_font("helvetica", size=11)

    if not os.path.exists(md_file):
        print(f"Error: {md_file} topilmadi.")
        return

    with open(md_file, 'r', encoding='utf-8') as f:
        content = f.read()

    print(f"PDF generatsiya qilinmoqda: {pdf_file}...")

    lines = content.split('\n')
    in_code_block = False

    for line in lines:
        if line.startswith('```'):
            in_code_block = not in_code_block
            pdf.ln(2)
            continue
            
        if in_code_block:
            pdf.set_font("courier", size=9)
            # Use multi_cell with width to avoid horizontal space errors
            # We strip characters that might cause issues in this simple PDF
            clean_line = line.encode('latin-1', 'replace').decode('latin-1')
            pdf.multi_cell(0, 5, clean_line)
            continue
        
        pdf.set_font("helvetica", size=11)
        if line.startswith('# '):
            pdf.ln(10)
            pdf.set_font("helvetica", 'B', 18)
            pdf.multi_cell(0, 10, line[2:].upper(), align='C')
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
            pdf.set_text_color(50, 50, 50)
            pdf.multi_cell(0, 7, "     " + line[2:])
            pdf.set_text_color(0, 0, 0)
        elif line.strip():
            # Basic cleanup for latin-1 compatibility in core fonts
            clean_line = line.replace('**', '').replace('‘', "'").replace('’', "'").replace('—', '-')
            clean_line = clean_line.encode('latin-1', 'replace').decode('latin-1')
            pdf.multi_cell(0, 6, clean_line, align='J')
        else:
            pdf.ln(2)

    pdf.output(pdf_file)
    print("PDF muvaffaqiyatli yaratildi.")

if __name__ == "__main__":
    generate_clean_pdf("Cplusplus_Darslik_Xomaki.md", "Dasturlash_2_Darslik.pdf")
