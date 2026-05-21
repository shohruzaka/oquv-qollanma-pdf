import os
import re
import html2text
from pathlib import Path

# Configuration
input_dir = "."
output_dir = "markdown_output"
os.makedirs(output_dir, exist_ok=True)

# Define order (Manually sorted based on logical C++ curriculum)
file_order = [
    "Murakkab tiplar(Struct va Enum) Ma’lumotlarni guru 2f4bf1d8d31f8075ba25e5f2e2e9cd65.html",
    "C++ da matnlar bilan ishlash String kutubxonasi me 335bf1d8d31f8073a7d2e3f5598ed1cb.html",
    "Obyektga yo‘naltirilgan dasturlash tushunchasi pub 338bf1d8d31f805b8fc4c6d075c3e891.html",
    "Inkapsulyatsiya (Encapsulation) prinsipi getter va 304bf1d8d31f80a7ad36f3757896a648.html",
    "Merosxo‘rlik tushunchasi Kodni qayta ishlatish (Re 305bf1d8d31f8042b006d2f34df49dcf.html",
    "Polimorfizm va Virtual funksiyalar 305bf1d8d31f80ebaf56f8b945840910.html",
    "Abstrakt classlar va Interfeyslar orqali dastur di 305bf1d8d31f8002b346ff06d194c4c1.html",
    "Operatorlarni qayta yuklash (Operator Overloading) 350bf1d8d31f81388e43ca69cb502abc.html",
    "Class ichidagi static o‘zgaruvchi va metodlar cons 305bf1d8d31f80cb948ce21d9d80c599.html",
    "Ketma-ket konteynerlar std vector, std list, std d 348bf1d8d31f81db98a3dd0b64a42073.html",
    "Assotsiativ konteynerlar std map, std set, std pai 349bf1d8d31f813abb6ef8b4d4841a48.html",
    "Funksiya va Class shablonlari (Templates) 33abf1d8d31f814592d5f5a31eb304d7.html",
    "Xatoliklar bilan ishlash try, catch, throw Standar 33abf1d8d31f8168ba3adb11a7712cd8.html",
    "Nomlar fazosi (Namespace) Loyiha arxitekturasi ( h 34fbf1d8d31f8145be6bcfc3ee1177b2.html",
    "C++ da zamonaviy GUI yaratish Qt va Windows Forms  34fbf1d8d31f81699f52e320fd56cb21.html"
]

h = html2text.HTML2Text()
h.ignore_links = False
h.ignore_images = False
h.body_width = 0 # No wrapping

def clean_filename(name):
    # Remove Notion hash (32 hex chars)
    name = re.sub(r'\s[0-9a-f]{32}\.html$', '', name)
    # Remove special chars and spaces for safe filenames
    name = name.replace(' ', '_').replace('‘', '').replace('’', '').replace('(', '').replace(')', '').replace(',', '')
    return name

print(f"Starting conversion of {len(file_order)} files...")

for i, filename in enumerate(file_order, 1):
    input_path = os.path.join(input_dir, filename)
    if not os.path.exists(input_path):
        print(f"Warning: File {filename} not found.")
        continue
    
    clean_name = clean_filename(filename)
    output_filename = f"{i:02d}_{clean_name}.md"
    output_path = os.path.join(output_dir, output_filename)
    
    with open(input_path, 'r', encoding='utf-8') as f:
        html_content = f.read()
    
    # Pre-processing: Notion HTML sometimes has specific structures
    # We can add custom logic here if needed
    
    markdown_content = h.handle(html_content)
    
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(markdown_content)
    
    print(f"Converted: {filename} -> {output_filename}")

print("Conversion complete.")
