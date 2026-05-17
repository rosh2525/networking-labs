#!/usr/bin/env python3
"""VLAN isolation and trunking lab using Mininet + Open vSwitch.

Topology:
    h1 VLAN10 --- s1 === trunk VLAN10,20 === s2 --- h3 VLAN10
    h2 VLAN20 --- s1 === trunk VLAN10,20 === s2 --- h4 VLAN20
"""

from pathlib import Path
import time

from mininet.log import setLogLevel, info
from mininet.net import Mininet
from mininet.link import TCLink
from mininet.node import OVSSwitch


LAB_DIR = Path(__file__).resolve().parent
ARTIFACTS = LAB_DIR / "artifacts"
CAPTURES = LAB_DIR / "captures"


def write(name: str, data: str) -> None:
    path = ARTIFACTS / name
    path.write_text(data, encoding="utf-8")


def ping_result(src, dst_ip: str, count: int = 2) -> tuple[bool, str]:
    output = src.cmd(f"ping -c {count} -W 1 {dst_ip}")
    return (" 0% packet loss" in output), output


def run() -> None:
    ARTIFACTS.mkdir(exist_ok=True)
    CAPTURES.mkdir(exist_ok=True)

    net = Mininet(controller=None, switch=OVSSwitch, link=TCLink, autoSetMacs=True)

    h1 = net.addHost("h1", ip="10.0.10.1/24")
    h2 = net.addHost("h2", ip="10.0.20.1/24")
    h3 = net.addHost("h3", ip="10.0.10.2/24")
    h4 = net.addHost("h4", ip="10.0.20.2/24")

    s1 = net.addSwitch("s1", failMode="standalone")
    s2 = net.addSwitch("s2", failMode="standalone")

    net.addLink(h1, s1)  # s1-eth1 access VLAN 10
    net.addLink(h2, s1)  # s1-eth2 access VLAN 20
    net.addLink(h3, s2)  # s2-eth1 access VLAN 10
    net.addLink(h4, s2)  # s2-eth2 access VLAN 20
    net.addLink(s1, s2)  # s1-eth3 <-> s2-eth3 trunk VLAN 10,20

    net.start()
    try:
        # Access ports.
        s1.cmd("ovs-vsctl set port s1-eth1 tag=10")
        s1.cmd("ovs-vsctl set port s1-eth2 tag=20")
        s2.cmd("ovs-vsctl set port s2-eth1 tag=10")
        s2.cmd("ovs-vsctl set port s2-eth2 tag=20")

        # Trunk ports.
        s1.cmd("ovs-vsctl set port s1-eth3 trunks=10,20")
        s2.cmd("ovs-vsctl set port s2-eth3 trunks=10,20")

        # Give OVS a moment to settle before testing.
        time.sleep(1)

        write("ovs_vswitchd_config.txt", s1.cmd("ovs-vsctl show"))

        # Capture h2 while h1 ARPs for h3. h2 is VLAN 20, so it should not see
        # h1's VLAN 10 ARP broadcast.
        h1.cmd("ip neigh flush all")
        h2.cmd(f"timeout 4 tcpdump -i h2-eth0 -nn -e arp -w {CAPTURES / 'h2_vlan20_during_h1_arp.pcap'} >/dev/null 2>&1 &")
        time.sleep(0.5)
        h1_to_h3_ok, h1_to_h3 = ping_result(h1, "10.0.10.2", count=1)
        time.sleep(4)

        tests = [
            ("h1", "h3", "10.0.10.2", True, h1_to_h3_ok, h1_to_h3),
            ("h2", "h4", "10.0.20.2", True, *ping_result(h2, "10.0.20.2")),
            ("h1", "h2", "10.0.20.1", False, *ping_result(h1, "10.0.20.1")),
            ("h1", "h4", "10.0.20.2", False, *ping_result(h1, "10.0.20.2")),
            ("h2", "h3", "10.0.10.2", False, *ping_result(h2, "10.0.10.2")),
        ]

        matrix_lines = ["source,destination,expected,actual,result"]
        raw_lines = []
        failures = []
        for src, dst, dst_ip, expected, actual, output in tests:
            result = "PASS" if actual == expected else "FAIL"
            matrix_lines.append(f"{src},{dst},{'reachable' if expected else 'blocked'},{'reachable' if actual else 'blocked'},{result}")
            raw_lines.append(f"===== {src} -> {dst} ({dst_ip}) =====\n{output}\n")
            if result == "FAIL":
                failures.append(f"{src}->{dst}: expected {expected}, got {actual}")

        write("reachability_matrix.csv", "\n".join(matrix_lines) + "\n")
        write("ping_outputs.txt", "\n".join(raw_lines))

        # Learn MACs and save FDB state.
        h1.cmd("ping -c 1 -W 1 10.0.10.2 >/dev/null 2>&1 || true")
        h2.cmd("ping -c 1 -W 1 10.0.20.2 >/dev/null 2>&1 || true")
        write("fdb_s1_before_failure.txt", s1.cmd("ovs-appctl fdb/show s1"))
        write("fdb_s2_before_failure.txt", s2.cmd("ovs-appctl fdb/show s2"))

        # Failure case: remove VLAN 10 from s1 trunk. VLAN 20 should continue.
        s1.cmd("ovs-vsctl set port s1-eth3 trunks=20")
        time.sleep(1)
        fail_h1_h3_ok, fail_h1_h3 = ping_result(h1, "10.0.10.2")
        fail_h2_h4_ok, fail_h2_h4 = ping_result(h2, "10.0.20.2")

        failure_report = [
            "Failure case: remove VLAN 10 from s1 trunk",
            "",
            "Expected:",
            "- h1 -> h3 should fail because VLAN 10 cannot cross trunk.",
            "- h2 -> h4 should still pass because VLAN 20 remains allowed.",
            "",
            f"Observed h1 -> h3 reachable: {fail_h1_h3_ok}",
            f"Observed h2 -> h4 reachable: {fail_h2_h4_ok}",
            "",
            "===== h1 -> h3 after VLAN 10 removed =====",
            fail_h1_h3,
            "===== h2 -> h4 after VLAN 10 removed =====",
            fail_h2_h4,
        ]
        write("failure_vlan10_removed_from_trunk.txt", "\n".join(failure_report))

        if fail_h1_h3_ok:
            failures.append("failure case did not block h1->h3 after removing VLAN 10")
        if not fail_h2_h4_ok:
            failures.append("failure case unexpectedly broke h2->h4 VLAN 20")

        if failures:
            write("result.txt", "FAIL\n" + "\n".join(failures) + "\n")
            raise SystemExit("Lab failed:\n" + "\n".join(failures))

        write("result.txt", "PASS\n")
        info("*** VLAN lab passed. Artifacts saved under labs/01_vlan/artifacts\n")
    finally:
        net.stop()


if __name__ == "__main__":
    setLogLevel("info")
    run()
