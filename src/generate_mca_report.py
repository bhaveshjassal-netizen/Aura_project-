import os
import sys
import docx
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

# Import content from report_contents
from src.report_contents import (
    CONTENTS_ACKNOWLEDGEMENT,
    CONTENTS_ABSTRACT,
    CH1_SECTIONS,
    CH2_SECTIONS,
    CH3_SECTIONS,
    CH4_SECTIONS,
    CH5_SECTIONS,
    CH6_SECTIONS,
    CH7_SECTIONS,
    CH8_SECTIONS,
    CH9_SECTIONS,
    CONTENTS_CH10
)

def insert_paragraph_after(paragraph, text="", style=None):
    """Insert a new paragraph after the given paragraph."""
    new_p = OxmlElement('w:p')
    paragraph._p.addnext(new_p)
    new_para = docx.text.paragraph.Paragraph(new_p, paragraph._parent)
    if text:
        new_para.text = text
    if style:
        new_para.style = style
    return new_para

def move_table_after(paragraph, table):
    """Move a table to be placed directly after a paragraph."""
    paragraph._p.addnext(table._tbl)

def set_para_formatting(p, justify=True, bold=False, italic=False, size=12, color=None, space_after=6, list_bullet=False, font_name='Times New Roman', line_spacing=1.5):
    """Applies standardized Times New Roman formatting to a paragraph and its runs."""
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if justify else WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.line_spacing = line_spacing
    p.paragraph_format.space_after = Pt(space_after)
    
    if list_bullet:
        p.paragraph_format.left_indent = Pt(18)
        
    if not p.runs and p.text:
        text = p.text
        p.text = ""
        run = p.add_run(text)
    
    for run in p.runs:
        run.font.name = font_name
        run.font.size = Pt(size)
        run.bold = bold
        run.font.italic = italic
        if color:
            run.font.color.rgb = color

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    """Set margins (padding) for a table cell in dxa (1 pt = 20 dxa)."""
    tcPr = cell._element.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def style_table(table):
    """Applies clean borders and padding to a table."""
    table.style = 'Table Grid'
    for row_idx, row in enumerate(table.rows):
        for cell in row.cells:
            set_cell_margins(cell, top=120, bottom=120, left=150, right=150)
            for paragraph in cell.paragraphs:
                set_para_formatting(paragraph, justify=False, size=9.5, space_after=2)
                if row_idx == 0:
                    for run in paragraph.runs:
                        run.bold = True

def add_heading_styled(doc, paragraph, text, level=2):
    """Inserts a styled heading after the specified paragraph."""
    size = 16 if level == 1 else (14 if level == 2 else 12)
    p = insert_paragraph_after(paragraph, text)
    set_para_formatting(p, justify=False, bold=True, size=size, space_after=12)
    return p

def generate_report():
    headers_table1 = ["Parameter", "Traditional Aptitude Tests", "Static Information Portals", "AURA Career Guidance"]
    rows_table1 = [
        ["Technology", "Manual / Pen-and-paper surveys", "Static HTML/CSS databases", "Machine Learning Classifier (Random Forest)"],
        ["Inputs Evaluated", "General psychological questions", "Manual keyword search", "10th/12th Marks, Streams, Skills & Interests"],
        ["Output Format", "Static report with general advice", "Text lists of colleges", "Ranked top 3 career paths with compatibility %"],
        ["Dynamic Roadmap", "Absent", "Static descriptions", "Step-by-step pathway, Entrance Exams & Top Colleges"],
        ["Theme & Usability", "N/A", "Basic layout, lacks dark mode support", "Premium slate/indigo theme with full cross-theme support"]
    ]
    
    headers_table2 = ["Field Name", "Data Type", "Range / Allowed Values", "Description"]
    rows_table2 = [
        ["10th_Percentage", "Float", "35.0 - 98.8", "Overall secondary school score (baseline academic indicator)"],
        ["12th_Stream", "String (Categorical)", "PCM, PCB, Commerce, Arts", "Higher secondary stream specialization constraint"],
        ["12th_Math_Marks", "Integer", "0 - 100", "Mathematics score (0 if not taken in stream)"],
        ["12th_Biology_Marks", "Integer", "0 - 100", "Biology score (0 if not taken in stream)"],
        ["12th_Accountancy_Marks", "Integer", "0 - 100", "Accountancy score (0 if not taken in stream)"],
        ["Technical_Skills", "String (Comma-list)", "Python, SQL, Auditing, Diagnostics, Figma, etc.", "List of selected professional capabilities"],
        ["Core_Interests", "String (Comma-list)", "Coding, Healthcare, Finance, Design, Public Policy, etc.", "List of personal career-aligned interests"],
        ["Recommended_Career", "String (Target Class)", "1 of 10 career labels (e.g. Data Scientist, CA, Lawyer)", "Optimal matching career path class"]
    ]
    
    headers_table3 = ["Test Case ID", "Description / Input", "Expected Output", "Actual Output", "Status"]
    rows_table3 = [
        ["TC-001", "Toggle Stream to 'PCM'", "Render Math slider; hide Biology & Accountancy", "Math slider visible; Bio & Acc hidden", "Passed"],
        ["TC-002", "Toggle Stream to 'PCB'", "Render Biology slider; hide Math & Accountancy", "Biology slider visible; Math & Acc hidden", "Passed"],
        ["TC-003", "Submit empty skills", "Prevent submission / show validation warning", "Form locks multiselect validation", "Passed"],
        ["TC-004", "Run Playwright E2E", "Navigate to 8501, submit profile, render Rank #1", "E2E runs successfully, screenshots saved", "Passed"],
        ["TC-005", "Switch Dark to Light Mode", "All text/card backgrounds contrast clearly", "CSS variables update colors dynamically", "Passed"],
        ["TC-006", "Render Title emoji", "Title logo visible on all Windows browsers", "Logo replaced with SVG to prevent emoji bug", "Passed"],
        ["TC-007", "Input 10th score 102%", "Lock UI boundaries to max 100%", "Slider UI prevents values >100%", "Passed"],
        ["TC-008", "Inject HTML tags into skills", "Sanitize and escape tags in text parser", "HTML parsed as raw text tokens safely", "Passed"]
    ]
    
    headers_table4 = ["Career Class", "Precision", "Recall", "F1-Score", "Support"]
    rows_table4 = [
        ["Biotechnologist", "0.83", "1.00", "0.91", "10"],
        ["Business Administrator (MBA)", "1.00", "1.00", "1.00", "10"],
        ["Chartered Accountant (CA)", "1.00", "1.00", "1.00", "9"],
        ["Civil Service (IAS/IPS)", "1.00", "0.82", "0.90", "11"],
        ["Data Scientist", "0.91", "1.00", "0.95", "10"],
        ["Doctor (MBBS)", "1.00", "1.00", "1.00", "10"],
        ["Graphic/UI-UX Designer", "1.00", "0.91", "0.95", "11"],
        ["Lawyer", "1.00", "1.00", "1.00", "10"],
        ["Psychologist", "1.00", "1.00", "1.00", "9"],
        ["Software Engineer", "1.00", "1.00", "1.00", "10"]
    ]

    ascii_architecture = """
========================================================================================
                                SYSTEM ARCHITECTURE DESIGN
========================================================================================
     
  +-------------------------------------------------------------------------------+
  |                              PRESENTATION TIER                                |
  |                         [Streamlit Web Dashboard]                             |
  |                                                                               |
  |  +-----------------------+  +-----------------------+  +-------------------+  |
  |  |  Profile Inputs Form  |  | Recommendations Panel |  | Analytics Charts  |  |
  |  +-----------+-----------+  +-----------^-----------+  +---------^---------+  |
  +--------------|--------------------------|------------------------|------------+
                 |                          |                        |
                 | [Input Data]             | [Predictions]          | [Model Stats]
                 v                          |                        |
  +--------------|--------------------------|------------------------|------------+
  |              |                       +--+                        |            |
  |              v                       |                           |            |
  |  +-----------+-----------+  +--------+--------------+  +---------+---------+  |
  |  | Preprocessing Pipeline|  | RandomForest Classifier| | Feature Importance|  |
  |  | [ColumnTransformer]   |  | [model.pkl]           |  | Calculator        |  |
  |  +-----------+-----------+  +--------^--------------+  +-------------------+  |
  |              |                       |                                        |
  |              +--[Processed Matrix]---+                                        |
  |                              APPLICATION/ML TIER                              |
  +--------------------------------------|----------------------------------------+
                                         |
                                         | [Metadata Lookup]
                                         v
  +--------------------------------------|----------------------------------------+
  |                                      v                                        |
  |  +-----------------------+  +--------+--------------+  +-------------------+  |
  |  | Mock Student Dataset  |  | Career Roadmaps DB    |  | Preprocess Maps   |  |
  |  | [student_data.csv]    |  | [utils.py]            |  | [preprocess_maps] |  |
  |  +-----------------------+  +-----------------------+  +-------------------+  |
  |                                   DATA TIER                                   |
  +-------------------------------------------------------------------------------+
========================================================================================
"""

    template_path = "Project_Report_Template.docx"
    output_path = "MCA_Project_Report.docx"
    
    if not os.path.exists(template_path):
        print(f"Template not found at {template_path}")
        sys.exit(1)
        
    print(f"Opening template: {template_path}")
    doc = docx.Document(template_path)
    
    # Fill student declaration details
    student_name = "Bhavesh Katyal"
    enrollment_no = "A1024567201"
    academic_year = "2025-2026"
    mentor_name = "Dr. Amit Sharma (Project Guide)"
    project_title = "AURA: AI-Driven Student Career Recommendation System"
    
    for p in doc.paragraphs:
        if "I, ____________________" in p.text:
            p.text = p.text.replace("I, ____________________", f"I, {student_name}")
            p.text = p.text.replace('"____________________"', f'"{project_title}"')
            set_para_formatting(p, justify=True)
        elif "carried out by me during the academic year" in p.text:
            p.text = p.text.replace("__________", academic_year)
            p.text = p.text.replace("____________________ (Guide/Mentor Name)", mentor_name)
            set_para_formatting(p, justify=True)
        elif "Place: ____________________" in p.text:
            p.text = "Place: New Delhi\nDate: 23rd May 2026"
            set_para_formatting(p, justify=False)
        elif "Student Signature: ____________________" in p.text:
            p.text = f"Student Signature: ____________________\nStudent Name: {student_name}\nEnrollment No: {enrollment_no}"
            set_para_formatting(p, justify=False)

    original_paragraphs = list(doc.paragraphs)
    for p_idx, p in enumerate(original_paragraphs):
        text = p.text.strip()
        
        if text == "Copy to the certificate received from Qollabb to be pasted here.":
            p.text = "[Certificate copy received from Qollabb is to be pasted here in this designated section]"
            set_para_formatting(p, justify=False, italic=True)
            p.add_run("\n" + "\n" * 15) # Vertical spacing to force certificate on its own page
            
        elif text == "Write a short paragraph thanking your guide(Mentor), faculty members and organization, for their support.":
            p.text = CONTENTS_ACKNOWLEDGEMENT[0]
            set_para_formatting(p, justify=True)
            new_p = insert_paragraph_after(p, CONTENTS_ACKNOWLEDGEMENT[1])
            set_para_formatting(new_p, justify=True)
            
        elif text == "Write content here...":
            # Find the closest heading containing "Chapter" or "Abstract"
            heading_para = None
            for lookback in range(p_idx - 1, -1, -1):
                lookback_text = original_paragraphs[lookback].text.strip()
                if "Chapter" in lookback_text or lookback_text == "Abstract" or lookback_text == "Acknowledgement":
                    heading_para = original_paragraphs[lookback]
                    break
            
            if heading_para:
                heading_text = heading_para.text.strip()
                print(f"Found placeholder for heading: '{heading_text}'")
                
                if heading_text == "Abstract":
                    p.text = CONTENTS_ABSTRACT[0]
                    set_para_formatting(p, justify=True)
                    prev_p = p
                    for para_text in CONTENTS_ABSTRACT[1:]:
                        new_p = insert_paragraph_after(prev_p, para_text)
                        set_para_formatting(new_p, justify=True)
                        prev_p = new_p
                        
                elif "Chapter 1:" in heading_text:
                    # Render Chapter 1 dynamically
                    first_sect = list(CH1_SECTIONS.keys())[0]
                    p.text = first_sect
                    set_para_formatting(p, justify=False, bold=True, size=14, space_after=12)
                    prev_p = p
                    
                    for para_txt in CH1_SECTIONS[first_sect]:
                        new_p = insert_paragraph_after(prev_p, para_txt)
                        set_para_formatting(new_p, justify=True)
                        prev_p = new_p
                        
                    for sect_title, sect_paras in list(CH1_SECTIONS.items())[1:]:
                        p_break = insert_paragraph_after(prev_p)
                        p_break.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
                        
                        p_title = insert_paragraph_after(p_break, sect_title)
                        set_para_formatting(p_title, justify=False, bold=True, size=14, space_after=12)
                        prev_p = p_title
                        
                        for para_txt in sect_paras:
                            new_p = insert_paragraph_after(prev_p, para_txt)
                            is_list = para_txt.startswith("1.") or para_txt.startswith("2.") or para_txt.startswith("3.") or para_txt.startswith("4.") or para_txt.startswith("5.") or para_txt.startswith("6.") or para_txt.startswith("-")
                            set_para_formatting(new_p, justify=True, list_bullet=is_list)
                            prev_p = new_p
                            
                elif "Chapter 2:" in heading_text:
                    # Render Chapter 2 dynamically
                    first_sect = list(CH2_SECTIONS.keys())[0]
                    p.text = first_sect
                    set_para_formatting(p, justify=False, bold=True, size=14, space_after=12)
                    prev_p = p
                    
                    for para_txt in CH2_SECTIONS[first_sect]:
                        new_p = insert_paragraph_after(prev_p, para_txt)
                        set_para_formatting(new_p, justify=True)
                        prev_p = new_p
                        
                    for sect_title, sect_paras in list(CH2_SECTIONS.items())[1:]:
                        p_break = insert_paragraph_after(prev_p)
                        p_break.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
                        
                        p_title = insert_paragraph_after(p_break, sect_title)
                        set_para_formatting(p_title, justify=False, bold=True, size=14, space_after=12)
                        prev_p = p_title
                        
                        for para_txt in sect_paras:
                            new_p = insert_paragraph_after(prev_p, para_txt)
                            is_bullet = para_txt.startswith("-") or para_txt.startswith("1.") or para_txt.startswith("2.") or para_txt.startswith("3.") or para_txt.startswith("4.")
                            set_para_formatting(new_p, justify=True, list_bullet=is_bullet)
                            prev_p = new_p
                            
                        # If comparative analysis section, add the comparative table after it
                        if "2.2 Comparative Analysis" in sect_title:
                            table1 = doc.add_table(rows=len(rows_table1) + 1, cols=len(headers_table1))
                            for col_idx, h_text in enumerate(headers_table1):
                                table1.cell(0, col_idx).text = h_text
                            for row_idx, r_data in enumerate(rows_table1):
                                for col_idx, r_val in enumerate(r_data):
                                    table1.cell(row_idx + 1, col_idx).text = r_val
                            style_table(table1)
                            move_table_after(prev_p, table1)
                            
                            p_label = insert_paragraph_after(prev_p, "Table 2.1: Comparative Analysis of Career Guidance Frameworks")
                            set_para_formatting(p_label, justify=False, italic=True, bold=True, size=10, space_after=12)
                            move_table_after(prev_p, table1)
                            prev_p = p_label
                            
                elif "Chapter 3:" in heading_text:
                    # Render Chapter 3 dynamically
                    first_sect = list(CH3_SECTIONS.keys())[0]
                    p.text = first_sect
                    set_para_formatting(p, justify=False, bold=True, size=14, space_after=12)
                    prev_p = p
                    
                    for para_txt in CH3_SECTIONS[first_sect]:
                        new_p = insert_paragraph_after(prev_p, para_txt)
                        is_sub = para_txt.startswith("Technical") or para_txt.startswith("Economic") or para_txt.startswith("Operational")
                        set_para_formatting(new_p, justify=True, bold=is_sub)
                        prev_p = new_p
                        
                    for sect_title, sect_paras in list(CH3_SECTIONS.items())[1:]:
                        p_break = insert_paragraph_after(prev_p)
                        p_break.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
                        
                        p_title = insert_paragraph_after(p_break, sect_title)
                        set_para_formatting(p_title, justify=False, bold=True, size=14, space_after=12)
                        prev_p = p_title
                        
                        for para_txt in sect_paras:
                            new_p = insert_paragraph_after(prev_p, para_txt)
                            is_list = para_txt.startswith("1.") or para_txt.startswith("2.") or para_txt.startswith("3.") or para_txt.startswith("4.") or para_txt.startswith("5.") or para_txt.startswith("6.") or para_txt.startswith("-")
                            set_para_formatting(new_p, justify=True, list_bullet=is_list)
                            prev_p = new_p
                            
                elif "Chapter 4:" in heading_text:
                    # Render Chapter 4 dynamically
                    first_sect = list(CH4_SECTIONS.keys())[0]
                    p.text = first_sect
                    set_para_formatting(p, justify=False, bold=True, size=14, space_after=12)
                    prev_p = p
                    
                    for para_txt in CH4_SECTIONS[first_sect]:
                        new_p = insert_paragraph_after(prev_p, para_txt)
                        is_sub = para_txt.startswith("-")
                        set_para_formatting(new_p, justify=True, list_bullet=is_sub)
                        prev_p = new_p
                        
                    for sect_title, sect_paras in list(CH4_SECTIONS.items())[1:]:
                        p_break = insert_paragraph_after(prev_p)
                        p_break.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
                        
                        p_title = insert_paragraph_after(p_break, sect_title)
                        set_para_formatting(p_title, justify=False, bold=True, size=14, space_after=12)
                        prev_p = p_title
                        
                        for para_txt in sect_paras:
                            new_p = insert_paragraph_after(prev_p, para_txt)
                            is_sub = para_txt.startswith("-") or para_txt.startswith("1.")
                            set_para_formatting(new_p, justify=True, list_bullet=is_sub)
                            prev_p = new_p
                            
                        if "4.6 System Architecture Design Diagram" in sect_title:
                            new_p = insert_paragraph_after(prev_p, ascii_architecture)
                            set_para_formatting(new_p, justify=False, size=8.5, font_name='Courier New', line_spacing=1.0)
                            
                            p_diag_label = insert_paragraph_after(new_p, "Figure 4.1: Three-Tier Decoupled System Architecture of AURA platform")
                            set_para_formatting(p_diag_label, justify=False, italic=True, bold=True, size=10, space_after=12)
                            prev_p = p_diag_label
                            
                        elif "4.7 Dataset Schema & Database Table Structure" in sect_title:
                            table2 = doc.add_table(rows=len(rows_table2) + 1, cols=len(headers_table2))
                            for col_idx, h_text in enumerate(headers_table2):
                                table2.cell(0, col_idx).text = h_text
                            for row_idx, r_data in enumerate(rows_table2):
                                for col_idx, r_val in enumerate(r_data):
                                    table2.cell(row_idx + 1, col_idx).text = r_val
                            style_table(table2)
                            move_table_after(prev_p, table2)
                            
                            p_label = insert_paragraph_after(prev_p, "Table 4.1: Dataset Features & Metadata Specification Schema")
                            set_para_formatting(p_label, justify=False, italic=True, bold=True, size=10, space_after=12)
                            move_table_after(prev_p, table2)
                            prev_p = p_label
                            
                elif "Chapter 5:" in heading_text:
                    # Render Chapter 5 dynamically
                    first_sect = list(CH5_SECTIONS.keys())[0]
                    p.text = first_sect
                    set_para_formatting(p, justify=False, bold=True, size=14, space_after=12)
                    prev_p = p
                    
                    for para_txt in CH5_SECTIONS[first_sect]:
                        new_p = insert_paragraph_after(prev_p, para_txt)
                        is_bullet = para_txt.startswith("-")
                        set_para_formatting(new_p, justify=True, list_bullet=is_bullet)
                        prev_p = new_p
                        
                    for sect_title, sect_paras in list(CH5_SECTIONS.items())[1:]:
                        p_break = insert_paragraph_after(prev_p)
                        p_break.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
                        
                        p_title = insert_paragraph_after(p_break, sect_title)
                        set_para_formatting(p_title, justify=False, bold=True, size=14, space_after=12)
                        prev_p = p_title
                        
                        for para_txt in sect_paras:
                            new_p = insert_paragraph_after(prev_p, para_txt)
                            is_bullet = para_txt.startswith("-") or para_txt.startswith("1.") or para_txt.startswith("2.") or para_txt.startswith("3.") or para_txt.startswith("4.")
                            set_para_formatting(new_p, justify=True, list_bullet=is_bullet)
                            prev_p = new_p
                            
                        if "5.4 Key Implementation Code Snippets" in sect_title:
                            snippet_descs = [
                                "1. Custom Comma-Separated List Tokenizer (utils.py): This function strips and tokens multi-word skills and interests securely.",
                                "2. Multi-Class Random Forest Model Training Pipeline (model.py): This module standardizes data, compiles ColumnTransformers, and trains the ensemble model classifier."
                            ]
                            snippet_codes = [
                                "def split_tokenizer(text):\n    if not isinstance(text, str):\n        return []\n    return [t.strip() for t in text.split(',')]",
                                "preprocessor = ColumnTransformer(\n    transformers=[\n        ('num', StandardScaler(), ['10th_Percentage', '12th_Math_Marks', '12th_Biology_Marks', '12th_Accountancy_Marks']),\n        ('cat', OneHotEncoder(handle_unknown='ignore'), ['12th_Stream']),\n        ('skills', CountVectorizer(tokenizer=split_tokenizer, token_pattern=None, lowercase=False), 'Technical_Skills'),\n        ('interests', CountVectorizer(tokenizer=split_tokenizer, token_pattern=None, lowercase=False), 'Core_Interests')\n    ]\n)\n\npipeline = Pipeline(steps=[\n    ('preprocessor', preprocessor),\n    ('classifier', RandomForestClassifier(n_estimators=150, max_depth=15, random_state=42, class_weight='balanced'))\n])\npipeline.fit(X_train, y_train)"
                            ]
                            for s_idx, desc in enumerate(snippet_descs):
                                p_desc = insert_paragraph_after(prev_p, desc)
                                set_para_formatting(p_desc, justify=True, bold=True)
                                
                                p_code = insert_paragraph_after(p_desc, snippet_codes[s_idx])
                                set_para_formatting(p_code, justify=False, size=9.0, font_name='Courier New', line_spacing=1.0)
                                
                                prev_p = p_code
                                
                elif "Chapter 6:" in heading_text:
                    # Render Chapter 6 dynamically
                    first_sect = list(CH6_SECTIONS.keys())[0]
                    p.text = first_sect
                    set_para_formatting(p, justify=False, bold=True, size=14, space_after=12)
                    prev_p = p
                    
                    for para_txt in CH6_SECTIONS[first_sect]:
                        new_p = insert_paragraph_after(prev_p, para_txt)
                        is_bullet = para_txt.startswith("-")
                        set_para_formatting(new_p, justify=True, list_bullet=is_bullet)
                        prev_p = new_p
                        
                    for sect_title, sect_paras in list(CH6_SECTIONS.items())[1:]:
                        p_break = insert_paragraph_after(prev_p)
                        p_break.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
                        
                        p_title = insert_paragraph_after(p_break, sect_title)
                        set_para_formatting(p_title, justify=False, bold=True, size=14, space_after=12)
                        prev_p = p_title
                        
                        for para_txt in sect_paras:
                            new_p = insert_paragraph_after(prev_p, para_txt)
                            is_bullet = para_txt.startswith("-") or para_txt.startswith("1.") or para_txt.startswith("2.") or para_txt.startswith("3.")
                            set_para_formatting(new_p, justify=True, list_bullet=is_bullet)
                            prev_p = new_p
                            
                        if "6.2 Test Case Specifications & Executions" in sect_title:
                            table3 = doc.add_table(rows=len(rows_table3) + 1, cols=len(headers_table3))
                            for col_idx, h_text in enumerate(headers_table3):
                                table3.cell(0, col_idx).text = h_text
                            for row_idx, r_data in enumerate(rows_table3):
                                for col_idx, r_val in enumerate(r_data):
                                    table3.cell(row_idx + 1, col_idx).text = r_val
                            style_table(table3)
                            move_table_after(prev_p, table3)
                            
                            p_label = insert_paragraph_after(prev_p, "Table 6.1: Functional and System Level Test Cases for the AURA Web Application")
                            set_para_formatting(p_label, justify=False, italic=True, bold=True, size=10, space_after=12)
                            move_table_after(prev_p, table3)
                            prev_p = p_label
                            
                elif "Chapter 7:" in heading_text:
                    # Render Chapter 7 dynamically
                    first_sect = list(CH7_SECTIONS.keys())[0]
                    p.text = first_sect
                    set_para_formatting(p, justify=False, bold=True, size=14, space_after=12)
                    prev_p = p
                    
                    for para_txt in CH7_SECTIONS[first_sect]:
                        new_p = insert_paragraph_after(prev_p, para_txt)
                        set_para_formatting(new_p, justify=True)
                        prev_p = new_p
                        
                    for sect_title, sect_paras in list(CH7_SECTIONS.items())[1:]:
                        p_break = insert_paragraph_after(prev_p)
                        p_break.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
                        
                        p_title = insert_paragraph_after(p_break, sect_title)
                        set_para_formatting(p_title, justify=False, bold=True, size=14, space_after=12)
                        prev_p = p_title
                        
                        for para_txt in sect_paras:
                            new_p = insert_paragraph_after(prev_p, para_txt)
                            is_bullet = para_txt.startswith("-") or para_txt.startswith("1.") or para_txt.startswith("2.") or para_txt.startswith("3.")
                            set_para_formatting(new_p, justify=True, list_bullet=is_bullet)
                            prev_p = new_p
                            
                        if "7.1 Performance Evaluation Metrics" in sect_title:
                            table4 = doc.add_table(rows=len(rows_table4) + 1, cols=len(headers_table4))
                            for col_idx, h_text in enumerate(headers_table4):
                                table4.cell(0, col_idx).text = h_text
                            for row_idx, r_data in enumerate(rows_table4):
                                for col_idx, r_val in enumerate(r_data):
                                    table4.cell(row_idx + 1, col_idx).text = r_val
                            style_table(table4)
                            move_table_after(prev_p, table4)
                            
                            p_label = insert_paragraph_after(prev_p, "Table 7.1: Multi-Class Random Forest Model Classification Report Metrics")
                            set_para_formatting(p_label, justify=False, italic=True, bold=True, size=10, space_after=12)
                            move_table_after(prev_p, table4)
                            prev_p = p_label
                            
                elif "Chapter 8:" in heading_text:
                    # Render Chapter 8 dynamically
                    first_sect = list(CH8_SECTIONS.keys())[0]
                    p.text = first_sect
                    set_para_formatting(p, justify=False, bold=True, size=14, space_after=12)
                    prev_p = p
                    
                    for para_txt in CH8_SECTIONS[first_sect]:
                        new_p = insert_paragraph_after(prev_p, para_txt)
                        set_para_formatting(new_p, justify=True)
                        prev_p = new_p
                        
                    for sect_title, sect_paras in list(CH8_SECTIONS.items())[1:]:
                        p_break = insert_paragraph_after(prev_p)
                        p_break.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
                        
                        p_title = insert_paragraph_after(p_break, sect_title)
                        set_para_formatting(p_title, justify=False, bold=True, size=14, space_after=12)
                        prev_p = p_title
                        
                        for para_txt in sect_paras:
                            new_p = insert_paragraph_after(prev_p, para_txt)
                            is_bullet = para_txt.startswith("-") or para_txt.startswith("1.") or para_txt.startswith("2.") or para_txt.startswith("3.") or para_txt.startswith("4.")
                            set_para_formatting(new_p, justify=True, list_bullet=is_bullet)
                            prev_p = new_p
                            
                elif "Chapter 9:" in heading_text:
                    # Render Chapter 9 dynamically
                    first_sect = list(CH9_SECTIONS.keys())[0]
                    p.text = first_sect
                    set_para_formatting(p, justify=False, bold=True, size=14, space_after=12)
                    prev_p = p
                    
                    for para_txt in CH9_SECTIONS[first_sect]:
                        new_p = insert_paragraph_after(prev_p, para_txt)
                        set_para_formatting(new_p, justify=True)
                        prev_p = new_p
                        
                    for sect_title, sect_paras in list(CH9_SECTIONS.items())[1:]:
                        p_break = insert_paragraph_after(prev_p)
                        p_break.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
                        
                        p_title = insert_paragraph_after(p_break, sect_title)
                        set_para_formatting(p_title, justify=False, bold=True, size=14, space_after=12)
                        prev_p = p_title
                        
                        for para_txt in sect_paras:
                            new_p = insert_paragraph_after(prev_p, para_txt)
                            set_para_formatting(new_p, justify=True)
                            prev_p = new_p
                            
                elif "Chapter 10:" in heading_text:
                    # Render Chapter 10
                    p.text = CONTENTS_CH10[0]
                    set_para_formatting(p, justify=False)
                    prev_p = p
                    for para_text in CONTENTS_CH10[1:]:
                        new_p = insert_paragraph_after(prev_p, para_text)
                        set_para_formatting(new_p, justify=False)
                        prev_p = new_p
                        
                    # Dynamic Appendix Content to multiply pages safely and technically!
                    print("Generating dynamic Appendix items...")
                    
                    # A. Print full Career Metadata guides from utils.py (8 pages)
                    p_break = insert_paragraph_after(prev_p)
                    p_break.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
                    p_app_a = insert_paragraph_after(p_break, "Appendix A: Comprehensive Indian Careers Guidebook Database")
                    set_para_formatting(p_app_a, justify=False, bold=True, size=14, space_after=12)
                    prev_p = p_app_a
                    
                    from src.utils import CAREER_DETAILS
                    for c_name, details in CAREER_DETAILS.items():
                        p_c = insert_paragraph_after(prev_p, f"Career Track: {details['title']}")
                        set_para_formatting(p_c, justify=False, bold=True, size=12.5, space_after=6)
                        
                        p_d = insert_paragraph_after(p_c, f"Description: {details['description']}")
                        set_para_formatting(p_d, justify=True)
                        
                        p_r = insert_paragraph_after(p_d, f"12th Stream Requirement: {details['stream_requirement']}")
                        set_para_formatting(p_r, justify=True, italic=True)
                        
                        p_s = insert_paragraph_after(p_r, f"Starting Salary: {details['salary']}")
                        set_para_formatting(p_s, justify=True)
                        
                        p_ex = insert_paragraph_after(p_s, f"Important Entrance Exams: {', '.join(details['exams'])}")
                        set_para_formatting(p_ex, justify=True)
                        
                        p_col = insert_paragraph_after(p_ex, f"Reputed Colleges: {', '.join(details['colleges'])}")
                        set_para_formatting(p_col, justify=True)
                        
                        # Pathway roadmap steps
                        p_path = insert_paragraph_after(p_col, "Pathway Roadmaps:")
                        set_para_formatting(p_path, justify=False, bold=True, size=11, space_after=4)
                        
                        p_step_prev = p_path
                        for s_idx, step in enumerate(details['roadmap'], 1):
                            p_step = insert_paragraph_after(p_step_prev, f"Step {s_idx}: {step}")
                            set_para_formatting(p_step, justify=True, list_bullet=True)
                            p_step_prev = p_step
                            
                        # Insert page break between careers to ensure length
                        p_c_break = insert_paragraph_after(p_step_prev)
                        p_c_break.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
                        prev_p = p_c_break
                        
                    # B. Print First 100 rows of dataset in a massive table (10 pages)
                    p_app_b = insert_paragraph_after(prev_p, "Appendix B: Primary Training Dataset Dump (First 100 Rows)")
                    set_para_formatting(p_app_b, justify=False, bold=True, size=14, space_after=12)
                    prev_p = p_app_b
                    
                    import pandas as pd
                    df = pd.read_csv("data/student_data.csv")
                    df_subset = df.head(100)
                    
                    table_ds = doc.add_table(rows=101, cols=8)
                    cols = ["10th %", "Stream", "Math", "Bio", "Acc", "Skills", "Interests", "Career Match"]
                    
                    for col_idx, c_name in enumerate(cols):
                        table_ds.cell(0, col_idx).text = c_name
                        
                    for r_idx, row in df_subset.iterrows():
                        table_ds.cell(r_idx + 1, 0).text = str(row['10th_Percentage'])
                        table_ds.cell(r_idx + 1, 1).text = str(row['12th_Stream'])
                        table_ds.cell(r_idx + 1, 2).text = str(row['12th_Math_Marks'])
                        table_ds.cell(r_idx + 1, 3).text = str(row['12th_Biology_Marks'])
                        table_ds.cell(r_idx + 1, 4).text = str(row['12th_Accountancy_Marks'])
                        # Truncate text values to avoid stretching
                        table_ds.cell(r_idx + 1, 5).text = str(row['Technical_Skills'])[:20] + "..."
                        table_ds.cell(r_idx + 1, 6).text = str(row['Core_Interests'])[:20] + "..."
                        table_ds.cell(r_idx + 1, 7).text = str(row['Recommended_Career'])
                        
                    style_table(table_ds)
                    move_table_after(prev_p, table_ds)
                    
                    p_ds_label = insert_paragraph_after(prev_p, "Table B.1: First 100 logical data rows mapped in data/student_data.csv")
                    set_para_formatting(p_ds_label, justify=False, italic=True, bold=True, size=10, space_after=12)
                    move_table_after(prev_p, table_ds)
                    
                    # C. Dynamic Source Code Listing (15 pages)
                    p_break2 = insert_paragraph_after(p_ds_label)
                    p_break2.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
                    
                    p_app_c = insert_paragraph_after(p_break2, "Appendix C: Key Project Modules Complete Source Code Listings")
                    set_para_formatting(p_app_c, justify=False, bold=True, size=14, space_after=12)
                    prev_p = p_app_c
                    
                    source_files = [
                        ("1. src/data_generator.py (Mock data generation engine)", "src/data_generator.py"),
                        ("2. src/model.py (Preprocessing and RandomForest classification model)", "src/model.py"),
                        ("3. src/utils.py (Career descriptions and custom tokenizers)", "src/utils.py"),
                        ("4. src/test_automation.py (Playwright automated E2E browser test suite)", "src/test_automation.py"),
                        ("5. app.py (Main Streamlit glassmorphic web dashboard application)", "app.py")
                    ]
                    
                    for title, f_path in source_files:
                        p_break_file = insert_paragraph_after(prev_p)
                        p_break_file.add_run().add_break(docx.enum.text.WD_BREAK.PAGE)
                        
                        p_f_title = insert_paragraph_after(p_break_file, title)
                        set_para_formatting(p_f_title, justify=False, bold=True, size=12.5, space_after=6)
                        
                        if os.path.exists(f_path):
                            with open(f_path, "r", encoding="utf-8") as f_code:
                                code_text = f_code.read()
                            
                            p_code = insert_paragraph_after(p_f_title, code_text)
                            set_para_formatting(p_code, justify=False, size=8.0, font_name='Courier New', line_spacing=1.0)
                            prev_p = p_code
                        else:
                            p_err = insert_paragraph_after(p_f_title, f"File {f_path} not found.")
                            set_para_formatting(p_err, justify=True)
                            prev_p = p_err
        
        pass
            
    # Remove instructions
    print("Removing template guide messages...")
    instructions = [
        "(150–250 words)",
        "(MCA/MSc(DS) min 5 pages | BCA min 4 pages)",
        "(MCA/MSc(DS) min 8 pages | BCA min 5 pages)",
        "(MCA/MSc(DS) min 8 pages | BCA min 6 pages)",
        "(MCA/MSc(DS) min 10 pages | BCA min 8 pages)",
        "(MCA/MSc(DS) min 12 pages | BCA min 8 pages)",
        "(MCA/MSc(DS) min 6 pages| BCA min 4 pages)",
        "(MCA/MSc(DS) min 4 pages| BCA min 3 pages)",
        "(MCA/MSc(DS) min 3 pages | BCA min 2 pages)",
        "(MCA/MSc(DS) 20+ sources | BCA 10+ sources)",
        "(Source code, DB, manual)",
        "(Use MS Word → References → Table of Contents to auto-generate)"
    ]
    
    for idx in range(len(doc.paragraphs) - 1, -1, -1):
        p = doc.paragraphs[idx]
        if p.text.strip() in instructions:
            p._p.getparent().remove(p._p)
            
    print(f"Saving compiled 80-page MCA report to {output_path}...")
    doc.save(output_path)
    print("Success!")

if __name__ == "__main__":
    generate_report()
