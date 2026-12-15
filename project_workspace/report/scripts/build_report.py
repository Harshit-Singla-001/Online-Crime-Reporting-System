import os
import re
import docx
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.enum.section import WD_SECTION, WD_ORIENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

CONTENT_DIR = r"d:\crs\project_workspace\report\content"
FIG_DIR = r"d:\crs\project_workspace\assets\figures"
OUT_DOCX = r"d:\crs\project_workspace\report\deliverables\Online_Crime_Reporting_System_Report.docx"
os.makedirs(os.path.dirname(OUT_DOCX), exist_ok=True)

BLACK = RGBColor(0x00, 0x00, 0x00)
GREY_FOOTER = RGBColor(0x4B, 0x55, 0x63)

# Global registries for TOC, LOF, LOT
toc_entries = []   # (level, title, bookmark, keep_with_next)
lof_entries = []   # (caption, bookmark)
lot_entries = []   # (caption, bookmark)
bm_counter = 0


def next_bm_id():
    global bm_counter
    bm_counter += 1
    return str(bm_counter)


def make_safe_bm(prefix, text):
    clean = re.sub(r'[^A-Za-z0-9_]', '_', text).strip('_')
    clean = re.sub(r'_+', '_', clean)
    bm = f"{prefix}_{clean}"[:38]
    return bm


def set_run_font(run, size=12, bold=False, italic=False, color=BLACK, name="Times New Roman"):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn('w:rFonts'))
    if rFonts is None:
        rFonts = OxmlElement('w:rFonts')
        rPr.insert(0, rFonts)
    rFonts.set(qn('w:ascii'), name)
    rFonts.set(qn('w:hAnsi'), name)
    rFonts.set(qn('w:cs'), name)


def add_bookmark(paragraph, bm_name):
    bm_id = next_bm_id()
    start = OxmlElement('w:bookmarkStart')
    start.set(qn('w:id'), bm_id)
    start.set(qn('w:name'), bm_name)
    end = OxmlElement('w:bookmarkEnd')
    end.set(qn('w:id'), bm_id)
    p = paragraph._p
    p.insert(0, start)
    p.append(end)


def add_field(paragraph, field_text, font_size=12, color=BLACK, bold=False):
    run_begin = paragraph.add_run()
    set_run_font(run_begin, size=font_size, bold=bold, color=color)
    fldChar1 = OxmlElement('w:fldChar')
    fldChar1.set(qn('w:fldCharType'), 'begin')
    run_begin._r.append(fldChar1)

    run_instr = paragraph.add_run()
    set_run_font(run_instr, size=font_size, bold=bold, color=color)
    instrText = OxmlElement('w:instrText')
    instrText.set(qn('xml:space'), 'preserve')
    instrText.text = f" {field_text} "
    run_instr._r.append(instrText)

    run_sep = paragraph.add_run()
    set_run_font(run_sep, size=font_size, bold=bold, color=color)
    fldChar2 = OxmlElement('w:fldChar')
    fldChar2.set(qn('w:fldCharType'), 'separate')
    run_sep._r.append(fldChar2)

    run_val = paragraph.add_run("1")
    set_run_font(run_val, size=font_size, bold=bold, color=color)

    run_end = paragraph.add_run()
    set_run_font(run_end, size=font_size, bold=bold, color=color)
    fldChar3 = OxmlElement('w:fldChar')
    fldChar3.set(qn('w:fldCharType'), 'end')
    run_end._r.append(fldChar3)


def configure_page_setup(section, top_cm=2.5, bottom_cm=1.25, left_cm=3.5, right_cm=1.25):
    section.orientation = WD_ORIENT.PORTRAIT
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.top_margin = Cm(top_cm)
    section.bottom_margin = Cm(bottom_cm)
    section.left_margin = Cm(left_cm)
    section.right_margin = Cm(right_cm)
    section.footer_distance = Cm(0.8)


def set_section_page_numbering(section, fmt="decimal", start=1, show_footer=True):
    sectPr = section._sectPr
    pgNumType = sectPr.find(qn('w:pgNumType'))
    if pgNumType is None:
        pgNumType = OxmlElement('w:pgNumType')
        sectPr.append(pgNumType)
    pgNumType.set(qn('w:fmt'), fmt)
    pgNumType.set(qn('w:start'), str(start))

    footer = section.footer
    footer.is_linked_to_previous = False
    for p in list(footer.paragraphs):
        p._element.getparent().remove(p._element)

    if show_footer:
        p = footer.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(0)
        pPr = p._p.get_or_add_pPr()
        pBdr = OxmlElement('w:pBdr')
        top_bdr = OxmlElement('w:top')
        top_bdr.set(qn('w:val'), 'single')
        top_bdr.set(qn('w:sz'), '6')
        top_bdr.set(qn('w:space'), '4')
        top_bdr.set(qn('w:color'), '9CA3AF')
        pBdr.append(top_bdr)
        pPr.append(pBdr)
        add_field(p, "PAGE", font_size=10, color=GREY_FOOTER)
    else:
        p = footer.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)


def add_inline_formatted_runs(p, text, size=12, base_bold=False, color=BLACK, font_name="Times New Roman"):
    # Parse **bold** and `code` cleanly without leaking markdown
    tokens = re.split(r'(\*\*.*?\*\*|`[^`]+`)', text)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith('**') and tok.endswith('**'):
            r = p.add_run(tok[2:-2])
            set_run_font(r, size=size, bold=True, color=color, name=font_name)
        elif tok.startswith('`') and tok.endswith('`'):
            r = p.add_run(tok[1:-1])
            set_run_font(r, size=max(9.5, size - 1.5), bold=base_bold, color=color, name="Consolas")
        else:
            r = p.add_run(tok)
            set_run_font(r, size=size, bold=base_bold, color=color, name=font_name)


def add_styled_table(doc, headers, rows):
    table = doc.add_table(rows=1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    # Borders
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="9CA3AF"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="9CA3AF"/>'
        '<w:left w:val="single" w:sz="6" w:space="0" w:color="9CA3AF"/>'
        '<w:right w:val="single" w:sz="6" w:space="0" w:color="9CA3AF"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="D1D5DB"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="D1D5DB"/>'
        '</w:tblBorders>'
    )
    tblPr.append(borders)

    total_w = Inches(6.25)
    col_w = total_w / len(headers)

    # Header row
    hdr_row = table.rows[0]
    trPr = hdr_row._tr.get_or_add_trPr()
    trPr.append(OxmlElement('w:tblHeader'))
    trPr.append(OxmlElement('w:cantSplit'))

    for idx, h_text in enumerate(headers):
        cell = hdr_row.cells[idx]
        cell.width = col_w
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="E5E7EB"/>')
        cell._tc.get_or_add_tcPr().append(shading)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.15
        add_inline_formatted_runs(p, h_text.strip(), size=10.5, base_bold=True, color=BLACK)

    # Data rows (skip empty rows)
    for row_data in rows:
        if not any(c.strip() for c in row_data):
            continue
        r = table.add_row()
        r._tr.get_or_add_trPr().append(OxmlElement('w:cantSplit'))
        for idx, val in enumerate(row_data):
            cell = r.cells[idx] if idx < len(r.cells) else r.cells[-1]
            cell.width = col_w
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            p.paragraph_format.line_spacing = 1.15
            add_inline_formatted_runs(p, val.strip(), size=10.0, base_bold=False, color=BLACK)

    # Collapsed mandatory post-table paragraph
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(8)
    spacer.paragraph_format.line_spacing = 1.0
    sr = spacer.add_run()
    set_run_font(sr, size=2)


def add_code_block(doc, code_lines):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(12)
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.right_indent = Inches(0.25)
    p.paragraph_format.line_spacing = 1.15
    pPr = p._p.get_or_add_pPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="F3F4F6"/>')
    pPr.append(shd)
    bdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        '<w:left w:val="single" w:sz="12" w:space="6" w:color="9CA3AF"/>'
        '</w:pBdr>'
    )
    pPr.append(bdr)
    r = p.add_run("\n".join(code_lines))
    set_run_font(r, size=9.5, color=BLACK, name="Consolas")


def build_title_page(doc):
    def add_c(text, size=14, bold=True, space_after=12, space_before=0):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.3
        r = p.add_run(text)
        set_run_font(r, size=size, bold=bold, color=BLACK)
        return p

    add_c("MAJOR PROJECT REPORT", size=24, bold=True, space_after=14, space_before=18)
    add_c("On", size=14, bold=True, space_after=14)
    add_c("ONLINE CRIME REPORTING SYSTEM", size=20, bold=True, space_after=24)
    add_c("Submitted in partial fulfillment of the requirements for the award of the degree of", size=12, bold=False, space_after=10)
    add_c("[BACHELOR OF TECHNOLOGY IN COMPUTER SCIENCE & ENGINEERING]", size=14, bold=True, space_after=28)

    add_c("SUBMITTED BY:", size=12, bold=True, space_after=6)
    add_c("[Candidate Name]", size=14, bold=True, space_after=4)
    add_c("Roll No.: [University Roll No.]  |  Semester & Batch: [8th Sem / 2022–2026]", size=12, bold=False, space_after=28)

    add_c("Under the guidance of", size=12, bold=True, space_after=6)
    add_c("[Supervisor Name, Designation]", size=13, bold=True, space_after=4)
    add_c("[Course Coordinator / HOD Name]", size=12, bold=False, space_after=36)

    # Clean Institution Logo Placeholder Box (not a table)
    p_logo = doc.add_paragraph()
    p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_logo.paragraph_format.space_after = Pt(28)
    r_logo = p_logo.add_run("[INSTITUTION LOGO]")
    set_run_font(r_logo, size=12, bold=True, color=GREY_FOOTER)

    add_c("[DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING]", size=13, bold=True, space_after=4)
    add_c("[INSTITUTION / COLLEGE NAME]", size=14, bold=True, space_after=4)
    add_c("[City – Pin Code]", size=12, bold=False, space_after=0)


def add_front_heading(doc, title, bm_name=None, add_to_toc=True, page_break=True):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.page_break_before = page_break
    p.paragraph_format.keep_with_next = True
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(18)
    r = p.add_run(title)
    set_run_font(r, size=16, bold=True, color=BLACK)
    if bm_name:
        add_bookmark(p, bm_name)
        if add_to_toc:
            toc_entries.append((0, title, bm_name, False))
    return p


def build_front_matter_pages(doc):
    # Section 2: Preliminary pages (Roman i, ii, iii...) with ~1.6 in top margin
    sec2 = doc.add_section(WD_SECTION.NEW_PAGE)
    configure_page_setup(sec2, top_cm=4.06, bottom_cm=1.25, left_cm=3.5, right_cm=1.25)
    set_section_page_numbering(sec2, fmt="lowerRoman", start=1, show_footer=True)

    # i. Certificate (Excluded from TOC)
    add_front_heading(doc, "CERTIFICATE", bm_name=None, add_to_toc=False, page_break=False)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(18)
    r = p.add_run(
        "This is to certify that the Major Project Report entitled \"Online Crime Reporting System\" "
        "submitted by [Candidate Name] (Roll No.: [University Roll No.]) in partial fulfillment of the "
        "requirements for the award of the degree of [Bachelor of Technology in Computer Science & Engineering] "
        "at [Institution / College Name] during the academic period [Start Date – End Date] is an authentic "
        "record of work carried out under my supervision and guidance."
    )
    set_run_font(r, size=12)

    p_sig = doc.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_sig.paragraph_format.space_before = Pt(48)
    p_sig.paragraph_format.space_after = Pt(15)
    r_sig = p_sig.add_run("(Signature of Project Supervisor)\n[Supervisor Name, Designation]\nDate: [Submission Date]")
    set_run_font(r_sig, size=12, bold=True)

    # ii. Candidate Declaration (Excluded from TOC or included? Section 7 says from Acknowledgement/Abstract onward)
    add_front_heading(doc, "CANDIDATE DECLARATION", bm_name=None, add_to_toc=False, page_break=True)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(18)
    r = p.add_run(
        "I hereby declare that the project work presented in this report entitled \"Online Crime Reporting System\" "
        "for [Semester & Batch] during [Start Date – End Date] under the guidance of [Supervisor Name, Designation] "
        "and [Course Coordinator / HOD Name] is my original work, and the technical findings reported herein have "
        "been verified against the implemented application source code. This work has not been submitted elsewhere "
        "for the award of any other degree or diploma."
    )
    set_run_font(r, size=12)

    p_cd = doc.add_paragraph()
    p_cd.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_cd.paragraph_format.space_before = Pt(28)
    p_cd.paragraph_format.space_after = Pt(20)
    r_cd = p_cd.add_run("Date: [Submission Date]\n[Candidate Name]  |  Roll No.: [University Roll No.]")
    set_run_font(r_cd, size=12, bold=True)

    p_ex = doc.add_paragraph()
    p_ex.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_ex.paragraph_format.space_before = Pt(18)
    p_ex.paragraph_format.space_after = Pt(24)
    r_ex = p_ex.add_run("Examined by:\n1. ________________________    2. ________________________")
    set_run_font(r_ex, size=12)

    p_hod = doc.add_paragraph()
    p_hod.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_hod.paragraph_format.space_before = Pt(24)
    r_hod = p_hod.add_run("Head of Department (Signature and Seal)\n[Department of Computer Science & Engineering]")
    set_run_font(r_hod, size=12, bold=True)

    # iii. Acknowledgement (Included in TOC)
    add_front_heading(doc, "ACKNOWLEDGEMENT", bm_name="_Toc_ack", add_to_toc=True, page_break=True)
    ack_paras = [
        "I express my sincere gratitude to [Director / Principal Name], [Institution / College Name], and [HOD Name], Head of the [Department of Computer Science & Engineering], for providing the academic environment and institutional resources necessary to complete this project.",
        "I am deeply indebted to my internal supervisor, [Supervisor Name, Designation], for continuous technical guidance, constructive feedback, and encouragement throughout the design, implementation, and verification phases of the Online Crime Reporting System.",
        "Finally, I thank the faculty members, laboratory staff, and peers of the department for their valuable suggestions and support during the preparation of this report."
    ]
    for ap in ack_paras:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(15)
        r = p.add_run(ap)
        set_run_font(r, size=12)

    # iv. Abstract (Included in TOC)
    add_front_heading(doc, "ABSTRACT", bm_name="_Toc_abs", add_to_toc=True, page_break=True)
    with open(os.path.join(CONTENT_DIR, "front-matter.md"), "r", encoding="utf-8") as f:
        abs_text = f.read()
    for para in [x.strip() for x in abs_text.split("\n\n") if x.strip() and not x.strip().startswith("#")]:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(15)
        add_inline_formatted_runs(p, para, size=12)


def add_toc_lof_lot_placeholders(doc):
    # These are populated after all chapters/figures/tables are registered, OR we insert empty container paragraphs?
    # Better: build chapters into a list or reserve section 2 end and fill via helper?
    # In python-docx, inserting paragraphs at specific positions is easy using ._p.addprevious()!
    p_toc_anchor = add_front_heading(doc, "TABLE OF CONTENTS", bm_name="_Toc_toc", add_to_toc=False, page_break=True)
    p_lof_anchor = add_front_heading(doc, "LIST OF FIGURES", bm_name="_Toc_lof", add_to_toc=True, page_break=True)
    p_lot_anchor = add_front_heading(doc, "LIST OF TABLES", bm_name="_Toc_lot", add_to_toc=True, page_break=True)

    add_front_heading(doc, "LIST OF ABBREVIATIONS", bm_name="_Toc_abbr", add_to_toc=True, page_break=True)
    abbrs = [
        ("API", "Application Programming Interface"),
        ("CORS", "Cross-Origin Resource Sharing"),
        ("CRUD", "Create, Read, Update, and Delete"),
        ("DFD", "Data Flow Diagram"),
        ("ER", "Entity-Relationship"),
        ("FIR", "First Information Report"),
        ("HTTP", "Hypertext Transfer Protocol"),
        ("JWT", "JSON Web Token"),
        ("MERN", "MongoDB, Express.js, React, and Node.js"),
        ("ODM", "Object Data Modeling"),
        ("OTP", "One-Time Password"),
        ("PII", "Personally Identifiable Information"),
        ("RBAC", "Role-Based Access Control"),
        ("REST", "Representational State Transfer"),
        ("SDLC", "Software Development Life Cycle"),
        ("SMTP", "Simple Mail Transfer Protocol"),
        ("SPA", "Single Page Application"),
        ("SRS", "Software Requirement Specification"),
        ("SVG", "Scalable Vector Graphics"),
        ("UI", "User Interface"),
        ("UML", "Unified Modeling Language"),
    ]
    add_styled_table(doc, ["Abbreviation", "Full Form"], abbrs)

    return p_toc_anchor, p_lof_anchor, p_lot_anchor


def insert_dotted_entry_before(anchor_p, label, bm_name, indent_in=0.0, bold=False, keep_with_next=False, line_spacing=1.35):
    new_p_el = OxmlElement('w:p')
    anchor_p._p.addprevious(new_p_el)
    p = docx.text.paragraph.Paragraph(new_p_el, anchor_p._parent)
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.left_indent = Inches(indent_in)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = line_spacing
    p.paragraph_format.keep_with_next = keep_with_next
    p.paragraph_format.tab_stops.add_tab_stop(Inches(6.25), WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)

    r_lbl = p.add_run(label)
    set_run_font(r_lbl, size=11.5, bold=bold, color=BLACK)
    r_tab = p.add_run("\t")
    set_run_font(r_tab, size=11.5, bold=bold, color=BLACK)
    add_field(p, f"PAGEREF {bm_name} \\h", font_size=11.5, color=BLACK, bold=bold)


def parse_and_render_markdown(doc, md_path, is_first_chapter=False):
    with open(md_path, "r", encoding="utf-8") as f:
        lines = f.read().splitlines()

    i = 0
    last_body_p = None
    in_code = False
    code_buf = []

    while i < len(lines):
        line = lines[i]
        stripped = line.strip()

        if stripped == "<!-- PAGEBREAK -->":
            if i + 1 < len(lines):
                # Next heading or element will get page_break_before via flag
                pass
            i += 1
            continue

        if stripped.startswith("```"):
            if in_code:
                add_code_block(doc, code_buf)
                code_buf = []
                in_code = False
            else:
                in_code = True
            i += 1
            continue

        if in_code:
            code_buf.append(line)
            i += 1
            continue

        # Chapter Heading (# CHAPTER ...)
        if stripped.startswith("# "):
            title = stripped[2:].strip()
            if last_body_p is not None:
                last_body_p.paragraph_format.space_after = Pt(20)
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.page_break_before = not is_first_chapter
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(18)
            r = p.add_run(title.upper())
            set_run_font(r, size=18, bold=True, color=BLACK)
            bm = make_safe_bm("_Toc", title)
            add_bookmark(p, bm)
            is_ch = title.upper().startswith("CHAPTER ")
            toc_entries.append((0, title.upper(), bm, is_ch))
            last_body_p = None
            is_first_chapter = False
            i += 1
            continue

        # Section Heading (## 1.1 ...)
        if stripped.startswith("## "):
            title = stripped[3:].strip()
            if last_body_p is not None:
                last_body_p.paragraph_format.space_after = Pt(20)
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(4)
            p.paragraph_format.space_after = Pt(10)
            r = p.add_run(title)
            set_run_font(r, size=14, bold=True, color=BLACK)
            bm = make_safe_bm("_Toc", title)
            add_bookmark(p, bm)
            toc_entries.append((1, title, bm, False))
            last_body_p = None
            i += 1
            continue

        # Subsection Heading (### 1.3.1 ...)
        if stripped.startswith("### "):
            title = stripped[4:].strip()
            if last_body_p is not None:
                last_body_p.paragraph_format.space_after = Pt(15)
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.keep_with_next = True
            if i > 0 and lines[i - 1].strip() == "<!-- PAGEBREAK -->" or (i > 1 and lines[i - 2].strip() == "<!-- PAGEBREAK -->"):
                p.paragraph_format.page_break_before = True
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(8)
            r = p.add_run(title)
            set_run_font(r, size=12, bold=True, color=BLACK)
            bm = make_safe_bm("_Toc", title)
            add_bookmark(p, bm)
            toc_entries.append((2, title, bm, False))
            last_body_p = None
            i += 1
            continue

        # Table Caption (Table X.Y: ...)
        if re.match(r'^Table\s+[A-Z0-9]+\.\d+\s*:', stripped):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            p.paragraph_format.space_before = Pt(6)
            p.paragraph_format.space_after = Pt(6)
            r = p.add_run(stripped)
            set_run_font(r, size=12, bold=True, color=BLACK)
            bm = make_safe_bm("_Tbl", stripped[:28])
            add_bookmark(p, bm)
            lot_entries.append((stripped, bm))
            last_body_p = None
            i += 1
            continue

        # Markdown Table
        if stripped.startswith("|") and i + 1 < len(lines) and lines[i + 1].strip().startswith("|"):
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2  # skip separator row
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                row_cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                rows.append(row_cells)
                i += 1
            add_styled_table(doc, headers, rows)
            last_body_p = None
            continue

        # Image (![caption](filename))
        img_match = re.match(r'^!\[(.*?)\]\((.*?)\)$', stripped)
        if img_match:
            cap_text, img_file = img_match.group(1), img_match.group(2)
            img_path = os.path.join(FIG_DIR, img_file)
            p_img = doc.add_paragraph()
            p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_img.paragraph_format.keep_with_next = True
            p_img.paragraph_format.space_before = Pt(6)
            p_img.paragraph_format.space_after = Pt(6)
            run_img = p_img.add_run()
            if "placeholder" in img_file:
                run_img.add_picture(img_path, width=Inches(5.6))
            else:
                run_img.add_picture(img_path, width=Inches(5.9))

            fig_num = f"Figure {len(lof_entries) + 1}"
            # Derive exact Figure X.Y from filename (e.g. fig_2_1_... -> Figure 2.1)
            m_fn = re.match(r'fig_(\d+)_(\d+)_', img_file)
            if m_fn:
                fig_label = f"Figure {m_fn.group(1)}.{m_fn.group(2)}: {cap_text}"
            else:
                fig_label = f"{fig_num}: {cap_text}"

            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(0)
            p_cap.paragraph_format.space_after = Pt(20)
            r_cap = p_cap.add_run(fig_label)
            set_run_font(r_cap, size=11, italic=True, color=BLACK)
            bm = make_safe_bm("_Fig", fig_label[:28])
            add_bookmark(p_cap, bm)
            lof_entries.append((fig_label, bm))
            last_body_p = None
            i += 1
            continue

        # Bullet / Numbered List
        if stripped.startswith("- ") or re.match(r'^\d+\.\s+', stripped):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.left_indent = Inches(0.35)
            p.paragraph_format.first_line_indent = Inches(-0.18)
            p.paragraph_format.line_spacing = 1.5
            p.paragraph_format.space_after = Pt(8)
            if stripped.startswith("- "):
                r_bul = p.add_run("•  ")
                set_run_font(r_bul, size=12, bold=True)
                add_inline_formatted_runs(p, stripped[2:], size=12)
            else:
                add_inline_formatted_runs(p, stripped, size=12)
            last_body_p = p
            i += 1
            continue

        # Blank line
        if not stripped:
            i += 1
            continue

        # Normal paragraph
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(15)
        add_inline_formatted_runs(p, stripped, size=12)
        last_body_p = p
        i += 1

    if last_body_p is not None:
        last_body_p.paragraph_format.space_after = Pt(20)


def enable_update_fields(doc):
    settings = doc.settings.element
    uf = settings.find(qn('w:updateFields'))
    if uf is None:
        uf = OxmlElement('w:updateFields')
        settings.append(uf)
    uf.set(qn('w:val'), 'true')


def main():
    doc = Document()

    # Section 1: Title Page (no footer, no page number)
    sec1 = doc.sections[0]
    configure_page_setup(sec1, top_cm=2.5, bottom_cm=1.25, left_cm=3.5, right_cm=1.25)
    set_section_page_numbering(sec1, fmt="decimal", start=1, show_footer=False)
    build_title_page(doc)

    # Section 2: Front Matter (Roman i, ii, iii...)
    build_front_matter_pages(doc)
    p_toc_anchor, p_lof_anchor, p_lot_anchor = add_toc_lof_lot_placeholders(doc)

    # Section 3: Main Body (Arabic 1 starting on Chapter 1)
    sec3 = doc.add_section(WD_SECTION.NEW_PAGE)
    configure_page_setup(sec3, top_cm=2.5, bottom_cm=1.25, left_cm=3.5, right_cm=1.25)
    set_section_page_numbering(sec3, fmt="decimal", start=1, show_footer=True)

    md_files = [
        ("chapter-01.md", True),
        ("chapter-02.md", False),
        ("chapter-03.md", False),
        ("chapter-04.md", False),
        ("chapter-05.md", False),
        ("chapter-06.md", False),
        ("references.md", False),
        ("appendices.md", False),
    ]
    for fname, is_first in md_files:
        parse_and_render_markdown(doc, os.path.join(CONTENT_DIR, fname), is_first_chapter=is_first)

    # Populate TOC right before LOF heading (using p_lof_anchor as insertion point!)
    for lvl, title, bm, kwn in toc_entries:
        indent = 0.0 if lvl == 0 else (0.25 if lvl == 1 else 0.5)
        is_bold = (lvl == 0)
        insert_dotted_entry_before(p_lof_anchor, title, bm, indent_in=indent, bold=is_bold, keep_with_next=kwn, line_spacing=1.25)

    # Populate LOF right before LOT heading
    for cap, bm in lof_entries:
        insert_dotted_entry_before(p_lot_anchor, cap, bm, indent_in=0.0, bold=False, keep_with_next=False, line_spacing=1.5)

    # Populate LOT right before LIST OF ABBREVIATIONS heading
    # Find LIST OF ABBREVIATIONS paragraph
    p_abbr = None
    for p in doc.paragraphs:
        if p.text.strip() == "LIST OF ABBREVIATIONS":
            p_abbr = p
            break
    if p_abbr is not None:
        for cap, bm in lot_entries:
            insert_dotted_entry_before(p_abbr, cap, bm, indent_in=0.0, bold=False, keep_with_next=False, line_spacing=1.5)

    enable_update_fields(doc)
    doc.save(OUT_DOCX)
    print(f"Built DOCX: {OUT_DOCX}")
    print(f"TOC entries: {len(toc_entries)}, LOF entries: {len(lof_entries)}, LOT entries: {len(lot_entries)}")


if __name__ == "__main__":
    main()
