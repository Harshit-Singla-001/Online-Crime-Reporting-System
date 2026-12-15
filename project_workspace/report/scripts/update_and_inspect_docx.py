import os
import re
import time
import docx
import win32com.client as win32

DOCX_PATH = r"d:\crs\project_workspace\report\deliverables\Online_Crime_Reporting_System_Report.docx"


def run_word_update_and_inspect():
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        doc = word.Documents.Open(os.path.abspath(DOCX_PATH))
        doc.Repaginate()
        for f in doc.Fields:
            f.Update()
        doc.Fields.Update()
        doc.Repaginate()
        doc.Save()

        total_pages = doc.ComputeStatistics(2)  # wdStatisticPages = 2
        print(f"Total Physical Pages: {total_pages}")

        # Inspect every physical page
        wdGoToPage = 1
        wdGoToAbsolute = 1
        wdActiveEndAdjustedPageNumber = 1
        wdActiveEndPageNumber = 3
        wdVerticalPositionRelativeToPage = 6

        empty_pages = []
        low_fill_main_pages = []
        main_started = False
        last_arabic_num = 0

        for pno in range(1, total_pages + 1):
            rng_start = doc.GoTo(What=wdGoToPage, Which=wdGoToAbsolute, Count=pno)
            if pno < total_pages:
                rng_next = doc.GoTo(What=wdGoToPage, Which=wdGoToAbsolute, Count=pno + 1)
                page_range = doc.Range(rng_start.Start, rng_next.Start - 1)
            else:
                page_range = doc.Range(rng_start.Start, doc.Content.End)

            txt = page_range.Text.strip()
            shapes_cnt = page_range.InlineShapes.Count + page_range.ShapeRange.Count
            adj_pnum = rng_start.Information(wdActiveEndAdjustedPageNumber)

            if not main_started and adj_pnum == 1 and "CHAPTER 1:" in txt and "\t" not in txt:
                main_started = True

            # Estimate vertical fill using last character/inline shape bottom
            # Page height A4 = 841.9 pt, top margin ~70.87 pt (2.5 cm), bottom ~35.4 pt (1.25 cm) -> printable ~735 pt
            if page_range.End > page_range.Start:
                last_char_rng = doc.Range(page_range.End - 1, page_range.End)
                vpos = last_char_rng.Information(wdVerticalPositionRelativeToPage)
            else:
                vpos = 0

            fill_pct = max(0.0, min(100.0, ((vpos - 70.0) / 735.0) * 100.0)) if (txt or shapes_cnt > 0) else 0.0
            if shapes_cnt > 0 and fill_pct < 35.0:
                # InlineShapes sometimes report top of line; account for figure height
                fill_pct = max(fill_pct, 45.0)

            if not txt and shapes_cnt == 0:
                empty_pages.append(pno)
            elif main_started and fill_pct < 30.0:
                low_fill_main_pages.append((pno, adj_pnum, round(fill_pct, 1), txt[:60].replace('\r', ' ')))

            if main_started:
                last_arabic_num = adj_pnum

        print(f"Last Arabic Page Number (Main Body): {last_arabic_num}")
        print(f"Completely Empty Pages (0% fill): {empty_pages}")
        print(f"Main-Body Pages < 30% fill: {low_fill_main_pages}")

        # Verify TOC / LOF / LOT entries
        print("\n--- TOC / LOF / LOT Verification ---")
        for p in doc.Paragraphs:
            t = p.Range.Text.strip()
            if any(t.startswith(k) for k in ["ACKNOWLEDGEMENT\t", "ABSTRACT\t", "CHAPTER ", "REFERENCES\t", "APPENDICES\t", "Figure ", "Table "]):
                if "\t" in t:
                    print(f"  {t}")

        doc.Close(False)
    finally:
        word.Quit()


def run_python_docx_audit():
    d = docx.Document(DOCX_PATH)
    blank_rows = []
    for ti, tbl in enumerate(d.tables):
        for ri, row in enumerate(tbl.rows):
            if not any(c.text.strip() for c in row.cells):
                blank_rows.append((ti, ri))

    leak_patterns = [r'\*\*[^*]+\*\*', r'^#{1,6}\s', r'\\mathbf', r'\\mathcal', r'\\text\{', r'\$[^$]+\$']
    leaks = []
    for pi, p in enumerate(d.paragraphs):
        for pat in leak_patterns:
            if re.search(pat, p.text):
                leaks.append((pi, pat, p.text[:80]))
    for ti, tbl in enumerate(d.tables):
        for ri, row in enumerate(tbl.rows):
            for ci, cell in enumerate(row.cells):
                for pat in leak_patterns:
                    if re.search(pat, cell.text):
                        leaks.append((f"T{ti}R{ri}C{ci}", pat, cell.text[:80]))

    print(f"\nPython-DOCX Audit -> Blank Table Rows: {blank_rows}")
    print(f"Python-DOCX Audit -> Raw Markdown/LaTeX Leaks: {leaks}")


if __name__ == "__main__":
    run_word_update_and_inspect()
    run_python_docx_audit()
