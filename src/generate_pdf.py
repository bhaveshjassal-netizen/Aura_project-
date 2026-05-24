import os
import re
from fpdf import FPDF

class ProjectReportPDF(FPDF):
    def header(self):
        # Only draw header on page 2 and onwards
        if self.page_no() > 1:
            self.set_font('helvetica', 'I', 8)
            self.set_text_color(100, 116, 139) # slate-500
            self.cell(0, 10, 'Aura: Student Career Recommendation System (Indian Education Landscape)', 0, 0, 'L')
            self.ln(8)
            self.set_draw_color(226, 232, 240) # slate-200
            self.set_line_width(0.5)
            self.line(10, 18, 200, 18)
            self.ln(4)

    def footer(self):
        self.set_y(-15)
        self.set_font('helvetica', 'I', 8)
        self.set_text_color(100, 116, 139)
        # Current page / Total pages
        self.cell(0, 10, f'Page {self.page_no()}/{{nb}}', 0, 0, 'C')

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
    # Strip emojis and other non-latin1 characters to prevent FPDF crash
    text = text.encode('latin-1', 'ignore').decode('latin-1')
    return text.strip()


def build_pdf_from_markdown(md_path="DOCUMENTATION.md", pdf_path="Aura_Project_Report.pdf"):
    if not os.path.exists(md_path):
        raise FileNotFoundError(f"Markdown documentation not found at {md_path}")
        
    pdf = ProjectReportPDF(orientation='P', unit='mm', format='A4')
    pdf.alias_nb_pages()
    
    # ------------------ COVER PAGE ------------------
    pdf.add_page()
    pdf.ln(35)
    
    # Large Indigo Title
    pdf.set_font('helvetica', 'B', 28)
    pdf.set_text_color(30, 41, 59) # Slate-800
    pdf.cell(0, 12, "A U R A", ln=True, align="C")
    
    pdf.set_font('helvetica', 'B', 20)
    pdf.cell(0, 12, "STUDENT CAREER ALIGNMENT SYSTEM", ln=True, align="C")
    pdf.ln(6)
    
    # Indigo Accent subtitle
    pdf.set_font('helvetica', 'B', 12)
    pdf.set_text_color(79, 70, 229) # Indigo-600
    pdf.cell(0, 8, "Machine Learning Career Predictive Pathway Matching", ln=True, align="C")
    pdf.cell(0, 8, "Tailored for the Indian Education System (10th/12th standard)", ln=True, align="C")
    pdf.ln(30)
    
    # Decorative line
    pdf.set_draw_color(79, 70, 229)
    pdf.set_line_width(1.5)
    pdf.line(50, 115, 160, 115)
    pdf.ln(25)
    
    # Details
    pdf.set_font('helvetica', '', 11)
    pdf.set_text_color(71, 85, 105) # Slate-600
    pdf.cell(0, 8, "Comprehensive Academic Project Report & Documentation", ln=True, align="C")
    pdf.cell(0, 8, "Prepared for Secondary & Higher Secondary College Evaluations", ln=True, align="C")
    pdf.ln(20)
    
    pdf.set_font('helvetica', 'B', 10)
    pdf.set_text_color(15, 23, 42) # Slate-900
    pdf.cell(0, 7, "AI Engine: Random Forest Classification Model (Accuracy: 97.0%)", ln=True, align="C")
    pdf.cell(0, 7, "User Interface: Streamlit Responsive Web Dashboard", ln=True, align="C")
    
    pdf.ln(25)
    pdf.set_font('helvetica', 'I', 10)
    pdf.set_text_color(100, 116, 139)
    pdf.cell(0, 6, "Academic Session: 2026", ln=True, align="C")
    pdf.cell(0, 6, "Report Version: 1.0.0 (Release)", ln=True, align="C")
    
    # ------------------ CONTENT PAGES ------------------
    pdf.add_page()
    pdf.set_text_color(51, 65, 85) # Slate-700
    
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
            # Render Table
            pdf.ln(2)
            # Filter separator row (e.g. |:---|:---|)
            valid_rows = [r for r in table_rows if not re.match(r'^\|[\s:-|]+$', r)]
            
            # Draw table
            col_widths = [40, 25, 75, 45] # Column widths for feature table
            
            for row_idx, row in enumerate(valid_rows):
                # Split cells
                cells = [clean_markdown_formatting(c) for c in row.split('|')[1:-1]]
                
                # Setup font styling
                if row_idx == 0:
                    pdf.set_font('helvetica', 'B', 9)
                    pdf.set_fill_color(241, 245, 249) # Slate-100 (Header bg)
                    pdf.set_text_color(15, 23, 42) # Slate-900
                else:
                    pdf.set_font('helvetica', '', 8.5)
                    pdf.set_fill_color(255, 255, 255)
                    pdf.set_text_color(71, 85, 105)
                
                # Determine max height required for cells in this row to avoid overflow
                max_cell_height = 6
                
                # Render cells
                for col_idx, cell in enumerate(cells[:4]):
                    width = col_widths[col_idx]
                    # Print cell with borders and fill color
                    pdf.cell(width, max_cell_height, cell, border=1, fill=(row_idx == 0), align='L')
                pdf.ln(max_cell_height)
                
            pdf.ln(4)
            table_rows = []
            continue
            
        if not cleaned_line:
            # Empty line, add a small break
            pdf.ln(3)
            continue
            
        # Parse H1
        if cleaned_line.startswith('# '):
            title = clean_markdown_formatting(cleaned_line[2:])
            # Skip overall project title H1 since we have the cover page
            if "Aura" in title and "System" in title:
                continue
            pdf.ln(5)
            pdf.set_font('helvetica', 'B', 18)
            pdf.set_text_color(15, 23, 42)
            pdf.cell(0, 10, title, ln=True)
            pdf.ln(3)
            
        # Parse H2
        elif cleaned_line.startswith('## '):
            title = clean_markdown_formatting(cleaned_line[3:])
            # If not first section, insert page break for clean division
            if pdf.page_no() > 2:
                pdf.add_page()
            else:
                pdf.ln(6)
            pdf.set_font('helvetica', 'B', 14)
            pdf.set_text_color(79, 70, 229) # Indigo accent
            pdf.cell(0, 8, title, ln=True)
            # Indigo underline
            current_x = pdf.get_x()
            current_y = pdf.get_y()
            pdf.set_draw_color(79, 70, 229)
            pdf.set_line_width(0.8)
            pdf.line(current_x, current_y, current_x + 60, current_y)
            pdf.ln(4)
            
        # Parse H3
        elif cleaned_line.startswith('### '):
            title = clean_markdown_formatting(cleaned_line[4:])
            pdf.ln(3)
            pdf.set_font('helvetica', 'B', 11)
            pdf.set_text_color(30, 41, 59)
            pdf.cell(0, 7, title, ln=True)
            pdf.ln(2)
            
        # Parse Bullets
        elif cleaned_line.startswith('- ') or cleaned_line.startswith('* '):
            bullet_text = clean_markdown_formatting(cleaned_line[2:])
            pdf.set_font('helvetica', '', 9.5)
            pdf.set_text_color(71, 85, 105)
            # Indent bullet slightly
            pdf.set_x(15)
            # Bullet symbol bullet point
            pdf.cell(5, 5, chr(149), ln=False)
            pdf.multi_cell(0, 5, bullet_text)
            pdf.set_x(10) # Reset margin
            
        # Parse Blockquotes
        elif cleaned_line.startswith('> '):
            quote_text = clean_markdown_formatting(cleaned_line[2:])
            pdf.set_font('helvetica', 'I', 9.5)
            pdf.set_text_color(100, 116, 139) # slate-500
            pdf.set_x(18)
            # Draw gray border on left
            orig_y = pdf.get_y()
            pdf.multi_cell(0, 5, quote_text)
            new_y = pdf.get_y()
            pdf.set_draw_color(203, 213, 225)
            pdf.set_line_width(1.0)
            pdf.line(15, orig_y + 1, 15, new_y - 1)
            pdf.set_x(10) # Reset margin
            pdf.ln(2)
            
        # Skip Mermaid diagrams text block markers since Mermaid isn't parsed in standard FPDF text mode
        elif cleaned_line.startswith('```') or cleaned_line.startswith('graph') or cleaned_line.startswith('subgraph') or "-->" in cleaned_line or cleaned_line == '---':
            continue
            
        # Parse ordinary paragraphs
        else:
            paragraph = clean_markdown_formatting(cleaned_line)
            pdf.set_font('helvetica', '', 10)
            pdf.set_text_color(51, 65, 85)
            pdf.multi_cell(0, 5.5, paragraph)
            pdf.ln(1.5)
            
    # Save the file
    pdf.output(pdf_path)
    print(f"Project report successfully compiled to {pdf_path}")

if __name__ == "__main__":
    build_pdf_from_markdown()
