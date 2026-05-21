import os
import shutil

# The folder with current markdown files
folder = "markdown_output"
# Mapping from CURRENT filename part to NEW index (based on image)
# Note: I'll use unique parts of the current names to identify them
rename_map = {
    "String_kutubxonasi": "01",
    "Murakkab_tiplar": "02",
    "Obyektga_yonaltirilgan": "03",
    "Inkapsulyatsiya": "04",
    "Nomlar_fazosi": "05",
    "Operatorlarni_qayta_yuklash": "06",
    "Class_ichidagi_static": "07",
    "Merosxorlik": "08",
    "Polimorfizm": "09",
    "Abstrakt_classlar": "10",
    "shablonlari_Templates": "11",
    "Xatoliklar_bilan_ishlash": "12",
    "Ketma-ket_konteynerlar": "13",
    "Assotsiativ_konteynerlar": "14",
    "GUI_yaratish": "15"
}

files = [f for f in os.listdir(folder) if f.endswith(".md")]
new_folder = "book_chapters"
os.makedirs(new_folder, exist_ok=True)

print("Re-indexing files according to the new Table of Contents...")

for filename in files:
    for key, new_idx in rename_map.items():
        if key in filename:
            # Strip old index (XX_) and keep the rest
            parts = filename.split('_', 1)
            name_part = parts[1] if len(parts) > 1 else filename
            new_filename = f"{new_idx}_{name_part}"
            src = os.path.join(folder, filename)
            dst = os.path.join(new_folder, new_filename)
            shutil.copy(src, dst)
            print(f"  {filename} -> {new_filename}")
            break

print("Re-indexing complete. Files are in 'book_chapters' folder.")
