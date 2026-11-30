
from django.shortcuts import render
from .models import Resume
from .skill_extractor import extract_skills

import fitz
import pytesseract
from PIL import Image
from docx import Document
from io import BytesIO


# Tesseract OCR installation path
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


# Extract text from PDF and DOCX files
def extract_resume_text(file_path):

    text = ""

    if file_path.lower().endswith(".pdf"):

        pdf = fitz.open(file_path)

        for page in pdf:

            # First try normal PDF text extraction
            page_text = page.get_text()

            if page_text.strip():

                text += page_text

            else:

                # Use OCR for scanned PDF pages
                pix = page.get_pixmap(dpi=200)

                image = Image.open(
                    BytesIO(pix.tobytes("png"))
                )

                page_text = pytesseract.image_to_string(
                    image,
                    lang="eng"
                )

                text += page_text

        pdf.close()

    elif file_path.lower().endswith(".docx"):

        document = Document(file_path)

        for paragraph in document.paragraphs:

            text += paragraph.text + "\n"

    return text


# Main homepage view
def home(request):

    if request.method == "POST":

        name = request.POST.get("name")

        resume_file = request.FILES.get("resume_file")

        job_description = request.POST.get(
            "job_description",
            ""
        )

        if name and resume_file and job_description.strip():

            # Save uploaded resume
            resume = Resume.objects.create(
                name=name,
                resume_file=resume_file
            )

            # Extract resume text
            extracted_text = extract_resume_text(
                resume.resume_file.path
            )

            # Detect skills from resume
            resume_skills = extract_skills(
                extracted_text
            )

            # Detect skills from job description
            job_skills = extract_skills(
                job_description
            )

            # Find matched skills
            matched_skills = [
                skill for skill in job_skills
                if skill in resume_skills
            ]

            # Find missing skills
            missing_skills = [
                skill for skill in job_skills
                if skill not in resume_skills
            ]

            # Calculate match percentage
            if job_skills:

                match_percentage = round(
                    (len(matched_skills) / len(job_skills)) * 100,
                    2
                )

            else:

                match_percentage = 0

            # Send results to HTML page
            return render(
                request,
                "analyzer/home.html",
                {
                    "uploaded": True,
                    "extracted_text": extracted_text,
                    "resume_skills": resume_skills,
                    "job_skills": job_skills,
                    "matched_skills": matched_skills,
                    "missing_skills": missing_skills,
                    "match_percentage": match_percentage,
                }
            )

    return render(request, "analyzer/home.html")
