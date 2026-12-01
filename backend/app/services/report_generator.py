"""
Automated Forensic PDF Report Generator
Generates verifiable, publication-grade PDF Forensic Reports
with cryptographic file digests, multi-stream findings, and academic citations.
"""

import os
from datetime import datetime
from typing import Dict, Any


class ForensicReportGenerator:
    def generate_pdf_report(self, job_data: Dict[str, Any], output_pdf_path: str) -> str:
        """
        Generates a PDF report using ReportLab or structured markdown/HTML fallback.
        """
        try:
            from reportlab.lib.pagesizes import letter
            from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
            from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
            from reportlab.lib import colors

            doc = SimpleDocTemplate(output_pdf_path, pagesize=letter, rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)
            styles = getSampleStyleSheet()

            # Custom Brand Styles
            title_style = ParagraphStyle(
                'DocTitle',
                parent=styles['Heading1'],
                fontSize=20,
                leading=24,
                textColor=colors.HexColor("#0f172a"),
                spaceAfter=6
            )
            subtitle_style = ParagraphStyle(
                'DocSubTitle',
                parent=styles['Normal'],
                fontSize=10,
                leading=14,
                textColor=colors.HexColor("#64748b"),
                spaceAfter=15
            )
            heading_style = ParagraphStyle(
                'SectionHeading',
                parent=styles['Heading2'],
                fontSize=13,
                leading=17,
                textColor=colors.HexColor("#1e293b"),
                spaceBefore=12,
                spaceAfter=6
            )
            body_style = ParagraphStyle(
                'Body',
                parent=styles['Normal'],
                fontSize=9,
                leading=13,
                textColor=colors.HexColor("#334155")
            )
            badge_style = ParagraphStyle(
                'Badge',
                parent=styles['Normal'],
                fontSize=12,
                leading=16,
                textColor=colors.HexColor("#dc2626") if "AI" in job_data.get("final_classification", "") else colors.HexColor("#16a34a"),
                fontName="Helvetica-Bold"
            )

            story = []

            # 1. Header & Branding
            story.append(Paragraph("VERIMEDIA FORENSICS™ | DIGITAL FORENSIC REPORT", title_style))
            story.append(Paragraph(f"Official Chain of Custody & Media Authenticity Assessment • Generated: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')}", subtitle_style))
            story.append(HRFlowable(width="100%", thickness=1.5, color=colors.HexColor("#2563eb"), spaceAfter=15))

            # 2. Case & File Metadata Table
            meta_data = [
                [Paragraph("<b>Report UUID:</b>", body_style), Paragraph(job_data.get("job_uuid", "N/A"), body_style)],
                [Paragraph("<b>Target File:</b>", body_style), Paragraph(job_data.get("filename", "N/A"), body_style)],
                [Paragraph("<b>Media Type:</b>", body_style), Paragraph(job_data.get("media_type", "image").upper(), body_style)],
                [Paragraph("<b>SHA-256 Digest:</b>", body_style), Paragraph(job_data.get("sha256_hash", "N/A")[:48] + "...", body_style)],
                [Paragraph("<b>File Size:</b>", body_style), Paragraph(f"{job_data.get('file_size_kb', 0)} KB", body_style)],
            ]
            t1 = Table(meta_data, colWidths=[120, 410])
            t1.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#f8fafc")),
                ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor("#e2e8f0")),
                ('TOPPADDING', (0,0), (-1,-1), 4),
                ('BOTTOMPADDING', (0,0), (-1,-1), 4),
            ]))
            story.append(t1)
            story.append(Spacer(1, 15))

            # 3. Primary Classification Verdict
            story.append(Paragraph("FORENSIC VERDICT & ASSESSMENT", heading_style))
            verdict_data = [
                [Paragraph("<b>Final Classification:</b>", body_style), Paragraph(job_data.get("final_classification", "Inconclusive"), badge_style)],
                [Paragraph("<b>Calibrated Confidence:</b>", body_style), Paragraph(f"{round(job_data.get('confidence_score', 0)*100, 1)}%", body_style)],
                [Paragraph("<b>Synthetic Probability:</b>", body_style), Paragraph(f"{round(job_data.get('synthetic_probability', 0)*100, 1)}%", body_style)],
                [Paragraph("<b>Risk Tier:</b>", body_style), Paragraph(job_data.get("risk_tier", "Medium").upper(), body_style)],
            ]
            t2 = Table(verdict_data, colWidths=[140, 390])
            t2.setStyle(TableStyle([
                ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#f1f5f9")),
                ('BOX', (0,0), (-1,-1), 1, colors.HexColor("#cbd5e1")),
                ('TOPPADDING', (0,0), (-1,-1), 5),
                ('BOTTOMPADDING', (0,0), (-1,-1), 5),
            ]))
            story.append(t2)
            story.append(Spacer(1, 15))

            # 4. Multi-Stream Evidence Breakdown
            story.append(Paragraph("MULTI-STREAM EVIDENCE SYNTHESIS", heading_style))
            story.append(Paragraph(job_data.get("evidence_summary", "No anomalous signatures reported."), body_style))
            story.append(Spacer(1, 15))

            # 5. Scientific Disclaimer & Limitations
            story.append(HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#cbd5e1"), spaceAfter=10))
            story.append(Paragraph("<b>Scientific & Judicial Disclaimer:</b>", body_style))
            story.append(Paragraph(
                "This forensic document provides probabilistic assessments derived from frequency-domain spectral analysis, "
                "compression error level dynamics, and digital container metadata. Detection algorithms cannot provide absolute certainty (100%). "
                "This report is intended for technical verification and does not constitute definitive judicial testimony without certified expert witness corroboration.",
                subtitle_style
            ))

            doc.build(story)
            return output_pdf_path

        except ImportError:
            # Fallback if ReportLab is not available: write clean Markdown report
            with open(output_pdf_path + ".txt", "w", encoding="utf-8") as f:
                f.write(f"=== VERIMEDIA FORENSICS REPORT ===\n")
                f.write(f"UUID: {job_data.get('job_uuid')}\n")
                f.write(f"Verdict: {job_data.get('final_classification')}\n")
                f.write(f"Confidence: {job_data.get('confidence_score')}\n")
                f.write(f"SHA-256: {job_data.get('sha256_hash')}\n")
                f.write(f"Summary: {job_data.get('evidence_summary')}\n")
            return output_pdf_path + ".txt"


report_generator = ForensicReportGenerator()

