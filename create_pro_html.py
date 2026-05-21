import os
import markdown
import re

chapters = [
    "00_Sozboshi_va_Kirish.md",
    "01_C++_da_matnlar_bilan_ishlash_String_kutubxonasi_me.md",
    "02_Murakkab_tiplarStruct_va_Enum_Malumotlarni_guru.md",
    "03_Obyektga_yonaltirilgan_dasturlash_tushunchasi_pub.md",
    "04_Inkapsulyatsiya_Encapsulation_prinsipi_getter_va.md",
    "05_Nomlar_fazosi_Namespace_Loyiha_arxitekturasi__h.md",
    "06_Operatorlarni_qayta_yuklash_Operator_Overloading.md",
    "07_Class_ichidagi_static_ozgaruvchi_va_metodlar_cons.md",
    "08_Merosxorlik_tushunchasi_Kodni_qayta_ishlatish_Re.md",
    "09_Polimorfizm_va_Virtual_funksiyalar.md",
    "10_Abstrakt_classlar_va_Interfeyslar_orqali_dastur_di.md",
    "11_Funksiya_va_Class_shablonlari_Templates.md",
    "12_Xatoliklar_bilan_ishlash_try_catch_throw_Standar.md",
    "13_Ketma-ket_konteynerlar_std_vector_std_list_std_d.md",
    "14_Assotsiativ_konteynerlar_std_map_std_set_std_pai.md",
    "15_C++_da_zamonaviy_GUI_yaratish_Qt_va_Windows_Forms_.md",
    "16_Xulosa_va_Adabiyotlar.md"
]

input_dir = "book_chapters"
output_file = "Dasturlash_2_Professional_Print.html"

html_template = """<!DOCTYPE html>
<html lang="uz">
<head>
    <meta charset="UTF-8">
    <title>Dasturlash 2 - O'quv Qo'llanma</title>
    <style>
        /* Global Styles */
        @page {
            size: A4;
            margin: 25mm 20mm;
        }
        
        body {
            background-color: #f0f2f5;
            font-family: "Times New Roman", Times, serif;
            margin: 0;
            padding: 0;
            color: #333;
        }

        /* Container for screen viewing */
        .book-container {
            width: 210mm;
            margin: 40px auto;
            background: white;
            box-shadow: 0 0 30px rgba(0,0,0,0.2);
            padding: 0;
        }

        /* Cover Page */
        .cover-page {
            height: 297mm;
            display: flex;
            flex-direction: column;
            justify-content: space-between;
            align-items: center;
            text-align: center;
            padding: 60px;
            border: 15px double #0056b3;
            box-sizing: border-box;
            background: linear-gradient(135deg, #ffffff 0%, #f8f9ff 100%);
        }

        .cover-title {
            margin-top: 100px;
            font-size: 60pt;
            color: #0056b3;
            font-weight: bold;
            text-transform: uppercase;
            letter-spacing: 5px;
        }

        .cover-subtitle {
            font-size: 24pt;
            color: #444;
            margin-top: 20px;
            font-style: italic;
        }

        .cover-footer {
            margin-bottom: 50px;
            font-size: 14pt;
            color: #666;
        }

        /* Content Pages */
        .content-section {
            padding: 25mm 20mm;
            min-height: 297mm;
            box-sizing: border-box;
            position: relative;
        }

        h1 {
            font-size: 28pt;
            color: #000;
            border-bottom: 3px solid #0056b3;
            padding-bottom: 10px;
            margin-top: 40px;
            text-align: center;
            page-break-before: always;
        }

        h2 {
            font-size: 20pt;
            color: #0056b3;
            margin-top: 35px;
            border-left: 8px solid #0056b3;
            padding-left: 15px;
            background: #f4f8ff;
        }

        h3 {
            font-size: 16pt;
            color: #333;
            border-bottom: 1px solid #eee;
            margin-top: 25px;
        }

        p {
            font-size: 12pt;
            line-height: 1.6;
            text-align: justify;
            margin-bottom: 15px;
        }

        /* Code Blocks */
        pre {
            background-color: #f8f9fa;
            border: 1px solid #ddd;
            border-left: 5px solid #28a745;
            padding: 15px;
            font-family: "Consolas", "Monaco", monospace;
            font-size: 10.5pt;
            line-height: 1.4;
            overflow-x: auto;
            margin: 20px 0;
            border-radius: 0 4px 4px 0;
        }

        code {
            font-family: "Consolas", monospace;
            background: #f1f2f4;
            padding: 2px 4px;
            border-radius: 3px;
            font-size: 95%;
        }

        pre code {
            background: none;
            padding: 0;
        }

        /* Callouts / Blockquotes */
        blockquote {
            background-color: #eef7ff;
            border: 1px solid #b3d7ff;
            border-left: 6px solid #007bff;
            padding: 20px 30px;
            margin: 25px 0;
            font-style: normal;
            border-radius: 4px;
        }

        blockquote p {
            margin-bottom: 0;
            color: #004085;
            font-weight: 500;
        }

        /* Tables */
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 30px 0;
            font-size: 11pt;
        }

        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: left;
        }

        th {
            background-color: #0056b3;
            color: white;
            font-weight: bold;
        }

        tr:nth-child(even) {
            background-color: #f9f9f9;
        }

        /* Page Breaks */
        .page-break {
            page-break-after: always;
        }

        /* Print Specifics */
        @media print {
            body { background: white; }
            .book-container { 
                width: 100%; 
                margin: 0; 
                box-shadow: none; 
            }
            h1 { page-break-before: always; }
            pre { white-space: pre-wrap; word-break: break-all; }
        }
    </style>
</head>
<body>

<div class="book-container">
    <!-- COVER -->
    <div class="cover-page">
        <div></div>
        <div>
            <div class="cover-title">Dasturlash 2</div>
            <div class="cover-subtitle">O'quv Qo'llanma</div>
        </div>
        <div class="cover-footer">
            Toshkent — 2026
        </div>
    </div>

    <div class="content-section">
"""

html_end = """
    </div>
</div>

</body>
</html>
"""

print(f"Creating professional print-ready HTML...")

with open(output_file, "w", encoding="utf-8") as out:
    out.write(html_template)
    
    for chap in chapters:
        path = os.path.join(input_dir, chap)
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
                # Use markdown conversion
                html_content = markdown.markdown(content, extensions=['tables', 'fenced_code'])
                out.write(html_content)
        else:
            print(f"Warning: {chap} not found.")

    out.write(html_end)

print(f"Final Professional HTML created: {output_file}")
