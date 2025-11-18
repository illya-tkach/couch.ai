from reportlab.pdfgen import canvas
import os

def create_dummy_pdf():
    os.makedirs("backend/knowledge_base", exist_ok=True)
    path = "backend/knowledge_base/guidelines_injury_recovery.pdf"
    
    c = canvas.Canvas(path)
    c.drawString(100, 800, "Scientific Guidelines for Injury Recovery")
    c.drawString(100, 780, "Abstract: This document outlines protocols for knee injuries.")
    c.drawString(100, 760, "1. Meniscus Tears: High impact activities like sprinting are contraindicated.")
    c.drawString(100, 740, "   Recommended: Swimming, Elliptical, Low-load resistance training.")
    c.drawString(100, 720, "2. ACL Recovery: Focus on stability and proprioception.")
    c.drawString(100, 700, "   Avoid: Pivoting sports (Basketball, Soccer) for 6-9 months.")
    c.drawString(100, 680, "3. General Inflammation: Cortisol levels correlate with recovery time.")
    c.drawString(100, 660, "   Stress management is crucial.")
    c.save()
    print(f"Created {path}")

if __name__ == "__main__":
    create_dummy_pdf()

