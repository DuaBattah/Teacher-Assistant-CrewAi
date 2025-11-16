from dotenv import load_dotenv
import os
from crew import TeacherAssistantCrew
from docx import Document
load_dotenv()
from tools.custom_tool import (
    lesson_planner_tool,
    quiz_generator_tool,
    teaching_coach_tool
)


def run_teacher_assistant(notes: str):
    """Run the crew and return the generated content."""
    inputs = {
        'notes': notes
    }
    results =TeacherAssistantCrew().crew().kickoff(inputs=inputs)
    return results

def save_to_docx(results, file_path="Teacher_Assistant_Report.docx"):
    """Save the results to a .docx file."""
    doc = Document()
    doc.add_heading("Teacher Assistant Output", level=1)
    doc.add_paragraph(results)
    doc.save(file_path)
    return file_path
