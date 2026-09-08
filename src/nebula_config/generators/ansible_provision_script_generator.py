from typing import Iterable, List

from nebula_config.generators.templates.render import render_template
from nebula_config.generators.types import OutputFile
from nebula_config.types import NebulaConfig


def generate_ansible_provision_script(
        config: NebulaConfig) -> List[OutputFile]:
    provision_nodes_script_content = render_template(
        "provision_nodes.sh.j2", {
            "nodes": [{
                "name": node_name,
                "user": node_config['user'],
                "nebula_ip": node_config['nebula_ip'],
                "host": node_config["host"]
            } for node_name, node_config in config["node"].items()
                      if not node_config.get("skip_provisioning")]
        })
    rotate_ca_script_content = render_template("rotate_ca.sh.j2", {})

    return [
        OutputFile("ansible_provision_nodes.sh",
                   provision_nodes_script_content,
                   exec=True),
        OutputFile("rotate_ca.sh", rotate_ca_script_content, exec=True),
        *_generate_node_provision_playbooks(config)
    ]


def _generate_node_provision_playbooks(
        config: NebulaConfig) -> Iterable[OutputFile]:
    for node_name, node_config in config["node"].items():
        playbook_content = render_template(
            "provision-node.yml.j2", {
                "nebula_version": config["config"]['nebula_version'],
                "config_file": "./config.yaml",
                "ca_file": "../../ca-bundle.crt",
                "host_crt_file": "./host.crt",
                "host_key_file": "./host.key",
                "binary_format": node_config.get("binary_format", "amd64"),
                "binary_path": node_config.get("binary_path",
                                               "/usr/bin/nebula")
            })

        systemd_unit_content = render_template(
            "nebula.service.j2",
            {"binary_path": node_config.get("binary_path", "/usr/bin/nebula")})

        yield OutputFile(f"nodes/{node_name}/provision-node.yml",
                         playbook_content)
        yield OutputFile(f"nodes/{node_name}/nebula.service",
                         systemd_unit_content)
