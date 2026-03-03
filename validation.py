from pydantic import BaseModel

class Links(BaseModel):
    linkedin: str
    github: str
    leetcode: str
    blogs: str


class PersonalDetails(BaseModel):
    email: str
    phone_number: int
    links: Links


class WorkExperience(BaseModel):
    company: str
    designation: str
    location: str
    start_date: str
    end_date: str
    highlights: list[str]


class Skills(BaseModel):
    languages: list[str]
    libraries: list[str]
    tools_and_softwares: list[str]
    databases: list[str]


class Education(BaseModel):
    university_name: str
    department: str
    start_date: str
    end_date: str
    cgpa: str


class Project(BaseModel):
    name: str
    description: list[str]


class ResumeRendererValidation(BaseModel):
    name: str
    personal_details: PersonalDetails
    professional_summary: str
    work_experience: list[WorkExperience]
    skills: Skills
    education: list[Education]
    projects: list[Project]
    achievements: list[str]
