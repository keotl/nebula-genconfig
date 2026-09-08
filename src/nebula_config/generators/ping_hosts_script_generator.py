from typing import List

from nebula_config.generators.templates.render import render_template
from nebula_config.generators.types import OutputFile
from nebula_config.types import NebulaConfig


def generate_ping_hosts_script(config: NebulaConfig) -> List[OutputFile]:
    content = render_template(
        "ping_hosts.sh.j2", {
            "nodes": [{
                "name": node_name,
                "nebula_ip": node_config['nebula_ip'],
                "host": node_config['host'],
                "skip_provisioning": node_config.get('skip_provisioning', False),
            } for node_name, node_config in config["node"].items()]
        })

    return [OutputFile("ping_hosts.sh", content, exec=True)]
