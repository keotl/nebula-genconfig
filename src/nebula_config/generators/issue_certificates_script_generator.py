from typing import List

from nebula_config.generators.templates.render import render_template
from nebula_config.generators.types import OutputFile
from nebula_config.types import NebulaConfig


def generate_issue_certificates_script(
        config: NebulaConfig) -> List[OutputFile]:
    content = render_template(
        "issue_certificates.sh.j2", {
            "nebula_ca_name":
            config["config"]["ca_cert_name"],
            "nodes": [{
                "name": node_name,
                "ip":
                f"{node_config['nebula_ip']}/{config['config']['nebula_subnet'].split('/')[-1]}",
                "groups": ",".join(node_config['groups']),
                "subnets": ",".join(node_config.get("subnets", []))
            } for node_name, node_config in config["node"].items()]
        })

    return [OutputFile("issue_certificates.sh", content, exec=True)]
