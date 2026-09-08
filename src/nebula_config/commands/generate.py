from nebula_config.generators.ansible_provision_script_generator import \
    generate_ansible_provision_script
from nebula_config.generators.issue_certificates_script_generator import \
    generate_issue_certificates_script
from nebula_config.generators.node_config_generator import \
    generate_node_configs
from nebula_config.generators.ping_hosts_script_generator import \
    generate_ping_hosts_script
from nebula_config.parser import parse_config
from nebula_config.writer import OutputFileWriter


def generate_config_command(config_file: str, output_dir: str):
    config = parse_config(config_file)

    output_files = [
        *generate_node_configs(config),
        *generate_issue_certificates_script(config),
        *generate_ansible_provision_script(config),
        *generate_ping_hosts_script(config)
    ]

    writer = OutputFileWriter(output_dir)

    for file in output_files:
        writer.write(file)
