import os.path

from jinja2 import Template


def render_template(template_name: str, data: dict) -> str:
    with open(os.path.join(os.path.dirname(__file__), template_name),
              "r") as f:
        content = f.read()

    return Template(content).render(**data)
