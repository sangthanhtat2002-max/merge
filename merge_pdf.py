from PyPDF2 import PdfMerger

merger = PdfMerger()

# Thay tên file của bạn vào đây
files = ["TatThanhSang-QC.pdf", "TatThanhSang_Degree.pdf", "TatThanhSang_AcademicTranscript.pdf"]

for file in files:
    merger.append(file)

merger.write("merged.pdf")
merger.close()

print("Merge thành công!")