from crewai.tools import BaseTool
from typing import Type
from pydantic import BaseModel, Field
import os
from crewai import LLM
import random

class LessonPlannerToolSchema(BaseModel):
    notes: str

class LessonPlannerTool(BaseTool):
    name: str = "lesson_planner_tool"
    description: str = "Generate a lesson plan based on the given notes"
    args_schema: Type[BaseModel] = LessonPlannerToolSchema

    def _run(self, notes: str) -> str:
        """Generate a lesson plan using Gemini LLM"""

        gemini_llm = LLM(
            model="gemini/gemini-2.0-flash-001",
            api_key=os.getenv("GEMINI_API_KEY"),
            temperature=0.3
        )

        prompt = f"""
        Generate a detailed lesson plan from the following notes:
        {notes}

        Format the output very clearly.
        """

        response = gemini_llm(prompt)
        return response

def lesson_planner_tool():
    return LessonPlannerTool()



class QuizGeneratorToolSchema(BaseModel):
    notes: str

class QuizGeneratorTool(BaseTool):
    name : str = "quiz_generator_tool"
    description : str = "Generates a quiz based on the given notes"
    args_schema: Type[BaseModel] = QuizGeneratorToolSchema

    def _run(self, notes: str) -> str:
        """
        Use Gemini to generate  quizzes based on the lesson content.
        """
        gemini_llm = LLM(
            model="gemini/gemini-2.0-flash-001",   # fast and reliable
            api_key=os.getenv("GEMINI_API_KEY"),
            temperature=0.3
        )

        prompt = f"""
        Generate  quizzes based on the given {notes}.
        Format the response as a clean JSON list.
        """

        response = gemini_llm.call(prompt)

        # Return text only (CrewAI expects string output)
        return response
          

def quiz_generator_tool():
    return QuizGeneratorTool()

class TeachingCoachToolSchema(BaseModel):
    notes: str    

class TeachingCoachTool(BaseTool):
    name : str = "teach_coach_tool"
    description : str = "Provides teaching tips and strategies."
    args_schema: Type[BaseModel] = TeachingCoachToolSchema
    def _run(self, notes: str) -> str:
        """
        Use Gemini to generate teaching tips and strategies.
        """
        gemini_llm = LLM(
            model="gemini/gemini-2.0-flash-001",   # fast and reliable
            api_key=os.getenv("GEMINI_API_KEY"),
            temperature=0.3
        )

        prompt = f"""
        Generate tips and strategies for effective teaching..
        Format the response as a clean JSON list.
        """

        response = gemini_llm.call(prompt)

        # Return text only (CrewAI expects string output)
        return response
        


def teaching_coach_tool():
    return TeachingCoachTool()

   

    

