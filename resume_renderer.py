import os
import json
from jinja2 import Environment, FileSystemLoader
from weasyprint import HTML
import logging
from pydantic import ValidationError


from validation import ResumeRendererValidation


class ResumeRenderer:

    def __init__(self):
        base_dir = os.path.dirname(os.path.abspath(__file__))
        template_dir = os.path.join(base_dir, "templates")
        self.env = Environment(loader = FileSystemLoader(template_dir))
        self.logger = logging.getLogger(__name__)

    def _render_resume_content(self, template_name="classic_resume.html", resume_json_file="resume.json"):
        template = self.env.get_template(template_name)
        with open(resume_json_file) as f:
            data = json.load(f)
        resume_html_content = template.render(data)
        return resume_html_content

    def _store_html_file(self, html_file, html_content):
        with open(html_file, "w") as f:
            f.write(html_content)
        
    def __generate_pdf(self, html_file, resume_name="Jegan_S_Resume.pdf"):
        with open(html_file, "r") as f:
            html_content = f.read()
        HTML(string=html_content).write_pdf(resume_name)
        return True

    def _validate_json(self, json_file="resume.json"):
        with open(json_file, "r", encoding="utf-8") as f:
            json_string = json.load(f)
        
        try:
            ResumeRendererValidation(**json_string)
        except ValidationError as e:
            self.logger.info(f"Error while validating the JSON. Error {e}")
            raise Exception("Error while validating the JSON")
            
    def start(self):
        html_file_name = "jegan_s_resume.html"
        self._validate_json()
        resume_html_content = self._render_resume_content()
        self._store_html_file(html_file = html_file_name, html_content = resume_html_content)
        generate_pdf = self.__generate_pdf(html_file = html_file_name)
        if generate_pdf:
            self.logger.info("Resume has been generated successfully")
            return 
        self.logger.error("Resume generation Failed.")

    

ResumeRenderer().start()