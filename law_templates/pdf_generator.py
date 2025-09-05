from reportlab.lib.pagesizes import letter, A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
import os
from datetime import datetime
from .templates import LEGAL_TEMPLATES

def generate_pdf(template_type, fields_data, session_id):
    """Generate PDF from template and field data"""
    
    # Create downloads directory if it doesn't exist
    downloads_dir = os.path.join(os.getcwd(), 'downloads')
    if not os.path.exists(downloads_dir):
        os.makedirs(downloads_dir)
    
    # Generate filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{template_type}_notice_{session_id[:8]}_{timestamp}.pdf"
    filepath = os.path.join(downloads_dir, filename)
    
    # Create PDF document
    doc = SimpleDocTemplate(filepath, pagesize=A4,
                           rightMargin=72, leftMargin=72,
                           topMargin=72, bottomMargin=18)
    
    # Get styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=16,
        spaceAfter=30,
        alignment=1  # Center alignment
    )
    
    normal_style = styles['Normal']
    normal_style.fontSize = 11
    normal_style.spaceAfter = 12
    
    # Build PDF content
    content = []
    
    # Add title
    template_name = LEGAL_TEMPLATES[template_type]['name']
    title = Paragraph(template_name.upper(), title_style)
    content.append(title)
    content.append(Spacer(1, 12))
    
    # Get template content and fill with data
    template_content = LEGAL_TEMPLATES[template_type]['template']
    
    # Replace placeholders with actual data
    for field, value in fields_data.items():
        if value:
            template_content = template_content.replace(f'{{{{{field}}}}}', str(value))
        else:
            template_content = template_content.replace(f'{{{{{field}}}}}', f'[{field.replace("_", " ").title()}]')
    
    # Split content into paragraphs and add to PDF
    paragraphs = template_content.split('\n\n')
    for para_text in paragraphs:
        if para_text.strip():
            # Replace single line breaks with <br/> tags for proper formatting
            para_text = para_text.replace('\n', '<br/>')
            para = Paragraph(para_text, normal_style)
            content.append(para)
            content.append(Spacer(1, 12))
    
    # Build PDF
    doc.build(content)
    
    return filepath