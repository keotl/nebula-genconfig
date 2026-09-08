from typing import List, Literal, Mapping, NotRequired, Union

import sys

if sys.version_info >= (3, 12):
    from typing import TypedDict
else:
    from typing_extensions import TypedDict

Group = str


class GlobalConfig(TypedDict):
    nebula_subnet: str
    lighthouse_nebula_ip: str
    lighthouse_endpoint: str
    ca_cert_name: str
    nebula_version: str


class FirewallRule(TypedDict):
    port: Union[int, Literal["any"]]
    proto: Literal["tcp", "udp", "icmp", "any"]
    group: NotRequired[Group]
    host: NotRequired[str]
    cidr: NotRequired[str]
    local_cidr: NotRequired[str]


class FirewallConfig(TypedDict):
    inbound_rules: List[FirewallRule]


class UnsafeRouteConfig(TypedDict):
    route: str
    via: str


class NodeConfig(TypedDict):
    user: str
    host: str
    nebula_ip: str
    groups: List[Group]
    am_lighthouse: NotRequired[bool]
    binary_format: NotRequired[Literal["amd64", "arm64"]]
    binary_path: NotRequired[str]
    subnets: NotRequired[List[str]]
    firewall: NotRequired[FirewallConfig]
    subnets: NotRequired[List[str]]
    skip_provisioning: NotRequired[bool]
    unsafe_routes: NotRequired[List[UnsafeRouteConfig]]


class GroupConfig(TypedDict):
    firewall: NotRequired[FirewallConfig]
    unsafe_routes: NotRequired[List[UnsafeRouteConfig]]


class NebulaConfig(TypedDict):
    config: GlobalConfig
    node: Mapping[str, NodeConfig]
    group: Mapping[Group, GroupConfig]

    __pydantic_config__ = {"extra": "forbid"}  # type: ignore
