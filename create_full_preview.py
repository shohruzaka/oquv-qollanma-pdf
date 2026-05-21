import os
import markdown
import re

# List of finalized chapters
chapters = [
    "00_Sozboshi_va_Kirish.md",
    "01_C++_da_matnlar_bilan_ishlash_String_kutubxonasi_me.md",
    "02_Murakkab_tiplarStruct_va_Enum_Malumotlarni_guru.md",
    "03_Obyektga_yonaltirilgan_dasturlash_tushunchasi_pub.md",
    "04_Inkapsulyatsiya_Encapsulation_prinsipi_getter_va.md",
    "05_Nomlar_fazosi_Namespace_Loyiha_arxitekturasi__h.md"
]

input_dir = "book_chapters"
output_file = "Full_Book_Preview.html"

# HTML Template
html_start = """<!DOCTYPE html>
<html lang="uz">
<head>
    <meta charset="UTF-8">
    <title>Dasturlash 2 - To'liq Preview</title>
    <style>
        body { background-color: #525659; display: flex; flex-direction: column; align-items: center; padding: 40px 0; font-family: Arial, sans-serif; }
        .a4-page { width: 210mm; min-height: 297mm; background: white; box-shadow: 0 4px 10px rgba(0,0,0,0.5); padding: 25mm 20mm; margin-bottom: 30px; box-sizing: border-box; font-family: 'Times New Roman', Times, serif; font-size: 11pt; line-height: 1.5; color: #333; position: relative; }
        .page-header { border-bottom: 1px solid #ccc; padding-bottom: 5px; margin-bottom: 20px; font-size: 9pt; color: #777; display: flex; justify-content: space-between; text-transform: uppercase; }
        h1 { font-size: 22pt; margin-bottom: 20px; color: #000; border-bottom: 2px solid #000; padding-bottom: 10px; }
        h2 { font-size: 16pt; margin-top: 30px; margin-bottom: 15px; color: #000; background: #f4f4f4; padding: 5px 10px; }
        h3 { font-size: 13pt; margin-top: 20px; margin-bottom: 10px; color: #333; }
        p { margin-bottom: 15px; text-align: justify; }
        pre { background-color: #f8f9fa; border: 1px solid #e1e4e8; border-radius: 4px; padding: 12px; font-family: 'Consolas', monospace; font-size: 9.5pt; overflow-x: auto; line-height: 1.4; margin: 15px 0; }
        code { font-family: 'Consolas', monospace; background: #f0f0f0; padding: 2px 4px; border-radius: 3px; }
        pre code { background: none; padding: 0; }
        blockquote { background-color: #f0f7ff; border-left: 5px solid #0366d6; padding: 15px; margin: 20px 0; font-style: italic; }
        table { width: 100%; border-collapse: collapse; margin: 20px 0; }
        th, td { padding: 10px; text-align: left; border-bottom: 1px solid #eee; }
        th { border-top: 2px solid #000; border-bottom: 2px solid #000; font-weight: bold; }
        .page-number { position: absolute; bottom: 15mm; left: 0; right: 0; text-align: center; font-size: 10pt; color: #888; }
        hr { border: 0; border-top: 1px solid #ddd; margin: 30px 0; }
    </style>
</head>
<body>
"""

html_end = """</body></html>"""

def md_to_html(md_text):
    # Convert markdown to HTML
    # Use extensions for tables and code blocks
    html = markdown.markdown(md_text, extensions=['tables', 'fenced_code'])
    # Replace the "Natija" block markers with styled divs if any (optional)
    return html

print(f"Creating full preview for {len(chapters)} chapters...")

with open(output_file, "w", encoding="utf-8") as out:
    out.write(html_start)
    
    for i, chap_file in enumerate(chapters):
        path = os.path.join(input_dir, chap_file)
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
                html_content = md_to_html(content)
                
                # Wrap each chapter in its own "A4 page" (or multiple if we wanted to be fancy)
                # For simplicity, 1 chapter = 1 long page container in this preview
                out.write(f'<div class="a4-page">')
                out.write(f'<div class="page-header"><span>DASTURLASH 2 - O\'QUV QO\'LLANMA</span><span>BOB {i}</span></div>')
                out.write(html_content)
                out.write(f'<div class="page-number">{i+1}</div>')
                out.write(f'</div>\n')
        else:
            print(f"Warning: {chap_file} not found.")

    out.write(html_end)

print(f"Full preview created: {output_file}")
