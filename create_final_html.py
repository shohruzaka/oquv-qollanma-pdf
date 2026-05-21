import os
import markdown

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
output_file = "Dasturlash_2_Darslik_Final.html"

html_start = """<!DOCTYPE html>
<html lang="uz">
<head>
    <meta charset="UTF-8">
    <title>Dasturlash 2 - O'quv Qo'llanma</title>
    <style>
        body { background-color: #f0f2f5; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; line-height: 1.6; color: #333; margin: 0; padding: 0; }
        .container { max-width: 900px; margin: 40px auto; background: #fff; padding: 60px; box-shadow: 0 0 20px rgba(0,0,0,0.1); }
        h1 { border-bottom: 3px solid #0056b3; padding-bottom: 10px; color: #0056b3; text-align: center; }
        h2 { border-left: 5px solid #0056b3; padding-left: 15px; margin-top: 40px; color: #0056b3; }
        h3 { color: #333; border-bottom: 1px solid #eee; padding-bottom: 5px; }
        pre { background: #f8f9fa; border: 1px solid #e1e4e8; border-radius: 6px; padding: 16px; overflow-x: auto; font-family: 'Consolas', 'Monaco', monospace; font-size: 14px; line-height: 1.45; }
        code { background: #f1f2f4; padding: 2px 4px; border-radius: 4px; font-family: 'Consolas', monospace; font-size: 90%; }
        pre code { background: transparent; padding: 0; }
        blockquote { background: #e7f3ff; border-left: 5px solid #007bff; margin: 20px 0; padding: 15px 25px; font-style: italic; }
        table { width: 100%; border-collapse: collapse; margin: 25px 0; font-size: 15px; }
        th, td { border: 1px solid #dee2e6; padding: 12px; text-align: left; }
        th { background-color: #f8f9fa; font-weight: bold; }
        .page-break { page-break-before: always; }
        @media print {
            body { background: white; }
            .container { margin: 0; box-shadow: none; width: 100%; max-width: none; }
            pre { white-space: pre-wrap; word-break: break-all; }
        }
    </style>
</head>
<body>
<div class="container">
"""

html_end = "</div></body></html>"

with open(output_file, "w", encoding="utf-8") as out:
    out.write(html_start)
    for chap in chapters:
        path = os.path.join(input_dir, chap)
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                content = f.read()
                out.write(markdown.markdown(content, extensions=['tables', 'fenced_code']))
                out.write('<div class="page-break"></div>')
    out.write(html_end)

print(f"Final HTML created: {output_file}")
