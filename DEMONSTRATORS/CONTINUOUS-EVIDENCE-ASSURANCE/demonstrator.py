"""Synthetic evidence-applicability demonstrator, v0.1.0; not cryptographic code."""
import argparse
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
STATES = ('REVIEW', 'HOLD', 'NO_TRIGGER')
METHODS = ('graph', 'flat', 'broad')


def closure(nodes, roots):
    seen, active = set(), set()
    def visit(node):
        if node in active:
            raise ValueError(f'Cycle at {node}')
        if node not in nodes:
            raise ValueError(f'Unknown dependency: {node}')
        if node in seen:
            return
        active.add(node)
        for dep in nodes[node]:
            visit(dep)
        active.remove(node)
        seen.add(node)
    for node in roots:
        visit(node)
    return seen


def validate(data):
    if data['schema_version'] != 1 or data['synthetic'] is not True:
        raise ValueError('Only schema 1 synthetic fixtures are supported')
    nodes = data['nodes']
    closure(nodes, nodes)
    for claim in data['claims'].values():
        if not claim['roots'] or not claim['evidence']['id'] or not claim['evidence']['version']:
            raise ValueError('Empty roots or evidence identity')
        if set(claim['flat_scope']) - set(nodes):
            raise ValueError('Unknown flat-scope node')
    ids = set()
    for case in data['cases']:
        if case['id'] in ids or case['claim'] not in data['claims']:
            raise ValueError('Duplicate case or unknown claim')
        ids.add(case['id'])
        for change in case['changes']:
            if change['kind'] not in ('material', 'nonmaterial', 'unknown'):
                raise ValueError('Invalid change kind')
        if len({c['node'] for c in case['changes']}) != len(case['changes']):
            raise ValueError('Conflicting change entries')


def decide(data, case, method):
    """Returns a triage suggestion and reasons; never a security determination."""
    if method not in METHODS:
        raise ValueError('Unknown method')
    claim = data['claims'][case['claim']]
    if method == 'graph':
        scope = closure(data['nodes'], claim['roots'])
    elif method == 'flat':
        scope = set(claim['flat_scope'])
    else:
        scope = set(data['nodes'])  # deliberately broad control, not mature practice
    holds, reviews = [], []
    if case.get('scope_complete', True) is not True:
        holds.append('Declared scope incomplete')
    if case.get('provenance', claim['evidence']['provenance']) != 'synthetic-complete':
        holds.append('Evidence provenance unresolved')
    for change in case['changes']:
        node, kind = change['node'], change['kind']
        if node not in data['nodes']:
            holds.append(f'Unknown component: {node}')
        elif node in scope:
            if kind == 'unknown':
                holds.append(f'Impact unresolved: {node}')
            elif kind == 'material':
                reviews.append(f'Material change: {node}')
    state = 'HOLD' if holds else 'REVIEW' if reviews else 'NO_TRIGGER'
    return {'state': state, 'hold_reasons': sorted(holds), 'review_reasons': sorted(reviews)}


def evaluate(data, reference):
    validate(data)
    labels = {r['id']: r for r in reference['judgments']}
    if len(labels) != len(reference['judgments']) or set(labels) != {c['id'] for c in data['cases']}:
        raise ValueError('Reference IDs must match cases exactly')
    if any(r['expected'] not in STATES or r['group'] not in ('nominal','challenge') for r in labels.values()):
        raise ValueError('Invalid reference judgment')
    rows = []
    for case in data['cases']:
        # Predictions generated from inputs only; references used afterwards.
        decisions = {method: decide(data, case, method) for method in METHODS}
        r = labels[case['id']]
        rows.append(dict(id=case['id'], claim=case['claim'], group=r['group'], expected=r['expected'], reference_reason=r['reason'], decisions=decisions))
    metrics = {}
    for group in ('nominal','challenge','all'):
        subset = [r for r in rows if group == 'all' or r['group'] == group]
        metrics[group] = {}
        for method in METHODS:
            pairs = [(r['expected'], r['decisions'][method]['state']) for r in subset]
            metrics[group][method] = {
                'n':len(pairs), 'exact_matches':sum(a == b for a,b in pairs),
                'missed_escalations':sum(a in ('REVIEW','HOLD') and b == 'NO_TRIGGER' for a,b in pairs),
                'unnecessary_escalations':sum(a == 'NO_TRIGGER' and b in ('REVIEW','HOLD') for a,b in pairs),
                'review_hold_confusions':sum({a,b} == {'REVIEW','HOLD'} for a,b in pairs),
                'confusion':{a:{b:sum(x == a and y == b for x,y in pairs) for b in STATES} for a in STATES}}
    return {'version':'0.1.0','metrics':metrics,'cases':rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, help='Optional JSON output path; otherwise stdout')
    args = parser.parse_args()
    inputs = [HERE/'SCENARIOS.json', HERE/'REFERENCE-JUDGMENTS.json']
    blobs = [p.read_bytes() for p in inputs]
    result = evaluate(*(json.loads(b) for b in blobs))
    result['input_sha256'] = {p.name:hashlib.sha256(b).hexdigest() for p,b in zip(inputs,blobs)}
    rendered = json.dumps(result, indent=2, sort_keys=True)+'\n'
    if args.output:
        args.output.write_text(rendered, encoding='utf-8')
    else:
        print(rendered, end='')


if __name__ == '__main__':
    main()
