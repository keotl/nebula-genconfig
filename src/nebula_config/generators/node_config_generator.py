from typing import Iterable, List

from jivago.lang.stream import Stream
from nebula_config.generators.templates.render import render_template
from nebula_config.generators.types import OutputFile
from nebula_config.types import (GroupConfig, NebulaConfig, NodeConfig,
                                 UnsafeRouteConfig)


def generate_node_configs(config: NebulaConfig) -> Iterable[OutputFile]:
    for node, node_config in config["node"].items():
        content = _generate_single_config(node_config, config)
        yield OutputFile(f"nodes/{node}/config.yaml", content)


def _generate_single_config(node_config: NodeConfig,
                            config: NebulaConfig) -> str:
    matching_groups: List[GroupConfig] = Stream(
        node_config["groups"]).map(lambda g: config["group"].get(g)).filter(
            lambda x: x is not None).toList()  # type: ignore
    firewall_rules = Stream(matching_groups, [node_config]).map(
        lambda x: x.get("firewall")).filter(lambda x: x is not None).toList()

    firewall_inbound_rules = Stream(firewall_rules).map(
        lambda f: f["inbound_rules"]).flat().toList()  # type: ignore

    unsafe_routes: List[UnsafeRouteConfig] = Stream(matching_groups).map(
        lambda g: g.get("unsafe_routes", [])).flat().toList()  # type: ignore

    unsafe_routes.extend(node_config.get("unsafe_routes", []))

    return render_template(
        "node_config.yaml.j2", {
            "am_lighthouse":
            "true" if node_config.get('am_lighthouse') else "false",
            "lighthouse_nebula_ip": config["config"]["lighthouse_nebula_ip"],
            "lighthouse_endpoint": config["config"]["lighthouse_endpoint"],
            "firewall_inbound_rules": firewall_inbound_rules,
            "unsafe_routes": unsafe_routes
        })
