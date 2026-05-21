import os

output_dir = "book_chapters"
master_file = "Cplusplus_Darslik_Xomaki.md"

# Get sorted list of files
md_files = sorted([f for f in os.listdir(output_dir) if f.endswith(".md")])

print(f"Combining {len(md_files)} files into {master_file}...")

with open(master_file, "w", encoding="utf-8") as master:
    master.write("% Dasturlash 2\n")
    master.write("% O'quv Qo'llanma\n\n")
    master.write("\\newpage\n\n") # LaTeX page break for Pandoc
    
    for filename in md_files:
        filepath = os.path.join(output_dir, filename)
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
            # Optional: adjust heading levels if needed
            # For example, if each file starts with #, it's fine.
            master.write(content)
            master.write("\n\n\\newpage\n\n")

print("Master file created.")
