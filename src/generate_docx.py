import os
import re
from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

def clean_markdown_formatting(text):
    # Remove markdown link markup e.g. [utils.py](file://...) -> utils.py
    text = re.sub(r'\[([^\]]+)\]\([^\)]+\)', r'\1', text)
    # Remove markdown bold markers e.g. **text** -> text
    text = text.replace('**', '')
    # Remove markdown inline code markers e.g. `text` -> text
    text = text.replace('`', '')
    # Replace em-dashes and other long dashes
    text = text.replace('—', ' - ').replace('–', ' - ')
    # Replace Rupee symbol with Rs.
    text = text.replace('₹', 'Rs. ')
    # Replace smart quotes and apostrophes
    text = text.replace('“', '"').replace('”', '"').replace('‘', "'").replace('’', "'")
    # Replace special bullet symbols
    text = text.replace('•', '-')
    # Replace emojis
    emojis = ['🎓', '🚀', '📚', '📊', '🌟', '📝', '🛠️', '🎒', '🏫', '📍', '🗺️', '🪜', '🏷️', '📈', '🤖', '✅', '❌', '⚠️', '💡', '👩‍🎓', '⚙️', '📁', '💡', '📝', '🛠️']
    for emoji in emojis:
        text = text.replace(emoji, '')
    return text.strip()

def build_docx_from_markdown(md_path="DOCUMENTATION.md", docx_path="Aura_Project_Report.docx"):
    if not os.path.exists(md_path):
        raise FileNotFoundError(f"Markdown documentation not found at {md_path}")
        
    doc = Document()
    
    # ------------------ COVER PAGE ------------------
    # Vertical spacer
    for _ in range(3):
        doc.add_paragraph()
        
    # Main Title
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_title = p_title.add_run("A U R A")
    run_title.font.name = 'Arial'
    run_title.font.size = Pt(32)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(30, 41, 59) # Slate-800
    
    # Subtitle
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_sub = p_sub.add_run("STUDENT CAREER ALIGNMENT SYSTEM\n")
    run_sub.font.name = 'Arial'
    run_sub.font.size = Pt(18)
    run_sub.font.bold = True
    run_sub.font.color.rgb = RGBColor(30, 41, 59)
    
    # Stream tagline
    p_tag = doc.add_paragraph()
    p_tag.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_tag = p_tag.add_run("AI-Driven Predictive Pathway Matching for the Indian Education System\n")
    run_tag.font.name = 'Arial'
    run_tag.font.size = Pt(12)
    run_tag.font.italic = True
    run_tag.font.color.rgb = RGBColor(79, 70, 229) # Indigo-600
    
    # Spacing
    for _ in range(8):
        doc.add_paragraph()
        
    # Secondary details
    p_details = doc.add_paragraph()
    p_details.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_det1 = p_details.add_run("Comprehensive Academic Project Report & Documentation\n")
    run_det1.font.name = 'Calibri'
    run_det1.font.size = Pt(11)
    run_det1.font.color.rgb = RGBColor(71, 85, 105) # Slate-600
    
    run_det2 = p_details.add_run("Prepared for Secondary & Higher Secondary College Evaluations\n\n")
    run_det2.font.name = 'Calibri'
    run_det2.font.size = Pt(11)
    run_det2.font.color.rgb = RGBColor(71, 85, 105)
    
    p_engine = doc.add_paragraph()
    p_engine.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_eng = p_engine.add_run("AI Engine: Random Forest Classification Model (Accuracy: 97.0%)\nUser Interface: Streamlit Responsive Web Dashboard\n")
    run_eng.font.name = 'Calibri'
    run_eng.font.size = Pt(10.5)
    run_eng.font.bold = True
    run_eng.font.color.rgb = RGBColor(15, 23, 42) # Slate-900
    
    p_ver = doc.add_paragraph()
    p_ver.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run_ver = p_ver.add_run("\nSession: 2026\nVersion: 1.0.0 (Release)")
    run_ver.font.name = 'Calibri'
    run_ver.font.size = Pt(9.5)
    run_ver.font.italic = True
    run_ver.font.color.rgb = RGBColor(100, 116, 139) # Slate-500
    
    doc.add_page_break()
    
    # ------------------ CONTENT PAGES ------------------
    with open(md_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        
    in_table = False
    table_rows = []
    
    for line in lines:
        cleaned_line = line.strip()
        
        # Check if line belongs to a table
        if cleaned_line.startswith('|'):
            in_table = True
            table_rows.append(cleaned_line)
            continue
        elif in_table:
            # Table ended, process accumulated rows
            in_table = False
            valid_rows = [r for r in table_rows if not re.match(r'^\|[\s:-|]+$', r)]
            
            if valid_rows:
                headers = [c.strip() for c in valid_rows[0].split('|')[1:-1]]
                # Create table
                table = doc.add_table(rows=len(valid_rows), cols=len(headers))
                table.style = 'Table Grid'
                
                for row_idx, row in enumerate(valid_rows):
                    cells = [c.strip() for c in row.split('|')[1:-1]]
                    for col_idx, cell_val in enumerate(cells):
                        clean_val = clean_markdown_formatting(cell_val)
                        docx_cell = table.cell(row_idx, col_idx)
                        docx_cell.text = clean_val
                        
                        # Apply header formatting
                        if row_idx == 0:
                            for paragraph in docx_cell.paragraphs:
                                for run in paragraph.runs:
                                    run.font.bold = True
                                    run.font.size = Pt(9.5)
                        else:
                            for paragraph in docx_cell.paragraphs:
                                for run in paragraph.runs:
                                    run.font.size = Pt(8.5)
            doc.add_paragraph() # Spacing
            table_rows = []
            continue
            
        if not cleaned_line:
            continue
            
        # Parse H1
        if cleaned_line.startswith('# '):
            title = clean_markdown_formatting(cleaned_line[2:])
            if "Aura" in title and "System" in title:
                continue
            h = doc.add_heading(level=1)
            run = h.add_run(title)
            run.font.name = 'Arial'
            run.font.color.rgb = RGBColor(15, 23, 42)
            
        # Parse H2
        elif cleaned_line.startswith('## '):
            title = clean_markdown_formatting(cleaned_line[3:])
            h = doc.add_heading(level=2)
            run = h.add_run(title)
            run.font.name = 'Arial'
            run.font.color.rgb = RGBColor(79, 70, 229)
            
        # Parse H3
        elif cleaned_line.startswith('### '):
            title = clean_markdown_formatting(cleaned_line[4:])
            h = doc.add_heading(level=3)
            run = h.add_run(title)
            run.font.name = 'Arial'
            run.font.color.rgb = RGBColor(30, 41, 59)
            
        # Parse Bullets
        elif cleaned_line.startswith('- ') or cleaned_line.startswith('* '):
            bullet_text = clean_markdown_formatting(cleaned_line[2:])
            p = doc.add_paragraph(style='List Bullet')
            run = p.add_run(bullet_text)
            run.font.name = 'Calibri'
            run.font.size = Pt(10.5)
            
        # Parse Blockquotes
        elif cleaned_line.startswith('> '):
            quote_text = clean_markdown_formatting(cleaned_line[2:])
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Pt(18)
            run = p.add_run(quote_text)
            run.font.name = 'Calibri'
            run.font.italic = True
            run.font.color.rgb = RGBColor(100, 116, 139)
            
        # Skip Mermaid diagrams text block markers since Mermaid isn't parsed in Word text mode
        elif cleaned_line.startswith('```') or cleaned_line.startswith('graph') or cleaned_line.startswith('subgraph') or "-->" in cleaned_line or cleaned_line == '---':
            continue
            
        # Parse ordinary paragraphs
        else:
            paragraph = clean_markdown_formatting(cleaned_line)
            p = doc.add_paragraph()
            run = p.add_run(paragraph)
            run.font.name = 'Calibri'
            run.font.size = Pt(10.5)
            
    doc.save(docx_path)
    print(f"Project report successfully compiled to {docx_path}")

if __name__ == "__main__":
    build_docx_from_markdown()
