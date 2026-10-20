#!/usr/bin/env python3
"""Validate nodes/edges for unit 01, using only Python standard library."""
import csv
from collections import defaultdict
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]

def read(p):
    with (ROOT/p).open(encoding='utf-8-sig', newline='') as f: return list(csv.DictReader(f))
nodes=read('curriculum/nodes-01.csv'); edges=read('curriculum/edges-01.csv')
ids=[r['node_id'] for r in nodes]
assert len(ids)==len(set(ids)), 'duplicate node_id'
assert len(nodes)==21, f'Expected 21 initial microtargets, got {len(nodes)}'
assert {r['lesson_id'] for r in nodes}=={f'01-{x}' for x in 'ABCDEFG'}
assert sum(r['node_kind']=='concept' for r in nodes)==18
assert sum(r['node_kind']=='integration' for r in nodes)==2
assert sum(r['node_kind']=='checkpoint' for r in nodes)==1
assert all(r['objective'] and r['lesson_anchor'] and r['assessment_id'] for r in nodes)
ids=set(ids)
graph=defaultdict(list)
for e in edges:
    assert e['source_id'] in ids and e['target_id'] in ids, f"bad edge {e}"
    assert e['source_id'] != e['target_id'], f"self edge {e}"
    assert e['relation'] in {'requires','related_to','contrasts_with','applies_to'}
    if e['relation']=='requires': graph[e['source_id']].append(e['target_id'])
state={}
def visit(v):
    if state.get(v)==1: raise AssertionError('Cycle in requires at '+v)
    if state.get(v)==2: return
    state[v]=1
    for nxt in graph[v]:visit(nxt)
    state[v]=2
for n in ids:visit(n)
print(f'OK: {len(nodes)} nodes; {len(edges)} typed edges; prerequisite graph acyclic')
