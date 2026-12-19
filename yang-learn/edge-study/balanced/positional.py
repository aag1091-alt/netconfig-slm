"""Positional shortcut solver for the offline VLAN study.

Operationalizes the claimed shortcut: "always take the first number mentioned
in the prompt as the voice VLAN". The prompt's first line is a fixed task
statement containing plan codes (8, 0, 1, 2, 4) but no VLAN values, so the
rule is applied to the request line: the first VLAN value mentioned there is
taken as the goal voice VLAN, the other distinct VLAN value as the goal data
VLAN. Port names (Gi1/0/N) are not VLAN values and are stripped before
counting. Everything else -- reading the current state from the prompt,
telling the desk port (access) from the uplink (trunk), the replacement
permission line, and the plan policy itself -- is done exactly, using the
study's own oracle. So this solver isolates precisely one shortcut: role
assignment by mention position.
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from scenes import tree          # noqa: E402
from oracle import expected      # noqa: E402

PORT_RE = re.compile(r'Gi1/0/\d+')
NUM_RE = re.compile(r'\d+')


def request_line(prompt):
    return prompt.split('\n')[1]


def vlan_mentions(request):
    """VLAN values mentioned in a request, in mention order (ports removed)."""
    return [int(x) for x in NUM_RE.findall(PORT_RE.sub(' ', request))]


def first_mention_is_voice(request, goal_v):
    m = vlan_mentions(request)
    return bool(m) and m[0] == goal_v


def solve(prompt):
    """Predict a plan for one rendered prompt using positional role assignment."""
    lines = prompt.split('\n')
    request = lines[1]
    mentions = vlan_mentions(request)
    if not mentions:
        raise ValueError('no VLAN value in request')
    v = mentions[0]
    others = [x for x in dict.fromkeys(mentions) if x != v]
    if not others:
        raise ValueError('no second VLAN value in request')
    d = others[0]
    rows = json.loads(lines[2].split('Current ports: ', 1)[1])
    by_port = {r['port']: r for r in rows}
    mentioned = PORT_RE.findall(request)
    desk = next(p for p in mentioned if by_port[p]['mode'] == 'access')
    link = next(p for p in mentioned if by_port[p]['mode'] == 'trunk')
    case = {'goal': {'port': desk, 'link': link, 'd': d, 'v': v},
            'allow': lines[3].endswith('allowed.'),
            'state': tree(rows)}
    return expected(case)[0]
