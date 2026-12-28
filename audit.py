"""Claim review. Only explicit formulas and fixed probes have executable semantics."""
from itertools import product

DUTIES = {
    'analogy': 'List shared structure and where the correspondence fails. No theorem transfers.',
    'implication': 'Prove left implies right under the hypotheses. Seek left true and right false. Do not assume the converse.',
    'equivalence': 'Prove left implies right and right implies left separately. For objects construct inverse maps and check both composites.',
    'identity': 'Give a common type and equality criterion. Prove equality for every input. Isomorphism or equal measurements alone do not identify objects.'
}


def matrix_probe(kind, rank):
    if kind == 'determinant_smith':
        seen = {}
        for count, (a, b) in enumerate(product(range(1, 5), repeat=2), 1):
            m = [[a, 0], [0, b]]
            data = rank(m)
            det = data['determinant']
            sample = dict(matrix=m, factors=data['smith_nonzero_Z'])
            if det in seen and seen[det]['factors'] != sample['factors']:
                return dict(statement='Equal determinants imply equal Smith factors over Z',
                            bounds='diag(a,b), 1 <= a,b <= 4', tested=count,
                            status='counterexample', determinant=det, witness=[seen[det], sample])
            seen[det] = sample
        raise ValueError('Expected Smith collision missing')
    if kind != 'determinant_index':
        raise ValueError('Unknown matrix probe')
    result = dict(statement='For nonsingular square integer A, [Z^n : A Z^n] = |det A|',
                  bounds='2 by 2, entries -2 through 2', tested=0, singular_excluded=0,
                  status='no witness in this box',
                  proof_outline='Use integral Smith reduction U A V = D. Unimodular V preserves the source lattice and U induces a quotient isomorphism. The diagonal quotient has order product(d_i) = |det A| since det U and det V are units. Singular A has infinite index.')
    for a, b, c, d in product(range(-2, 3), repeat=4):
        det = abs(a*d - b*c)
        if not det:
            result['singular_excluded'] += 1
            continue
        # x and y represent the same coset iff adj(A)(x-y) vanishes mod det.
        residues = {((d*x-b*y) % det, (a*y-c*x) % det)
                    for x, y in product(range(det), repeat=2)}
        result['tested'] += 1
        if len(residues) != det:
            result.update(status='counterexample', witness=dict(matrix=[[a,b],[c,d]], index=len(residues), abs_det=det))
            break
    return result


def audit(counterexample, rank, parse, claim, relation, domain=None, assumptions=None, maps=None,
          proof=None, source=None, probe=None, left=None, right=None, domains=None):
    if relation not in DUTIES or not isinstance(claim, str) or not claim.strip():
        raise ValueError('Supply a claim and a supported relation')
    if assumptions is not None and not isinstance(assumptions, list):
        raise ValueError('Supply a list of assumptions')
    for item in [domain, maps, proof, source, left, right, *(assumptions or [])]:
        if item is not None and (not isinstance(item, str) or not item.strip()):
            raise ValueError('Use nonempty text for each supplied field')
    if assumptions and None in assumptions:
        raise ValueError('Empty assumption')
    missing = [k for k, v in dict(domain=domain, assumptions=assumptions, maps=maps).items() if v is None]
    duties = [DUTIES[relation], 'Check quantifiers, units, boundary cases and well-definedness of each map.']
    evidence = []
    if source:
        evidence.append('Citation supplied, unverified. Read the exact statement and match hypotheses before attributing it.')
    if proof:
        evidence.append('Submitted argument unverified. Check each inference independently.')
    if not evidence:
        evidence.append('Analogy only' if relation == 'analogy' else 'Conjecture only, no proof or citation supplied')
    report = dict(claim=claim, relation=relation, missing=missing, obligations=duties, evidence=evidence,
                  limit='No certification. Check witnesses against the original hypotheses. A bounded miss never proves the general claim.')
    words = claim.casefold()
    mixed = all(key in words for key in ('register', 'cohomolog', 'smith'))
    if mixed:
        duties.append('Specify the machine and cost model, complex, degree and coefficients, and integer presentation. A register minimum is a number, a cohomology class is an element of a quotient, and Smith factors form a divisibility list. No common type is given by these names. Compare explicit derived quantities separately.')
        if relation == 'identity':
            report['warning'] = 'Withhold literal identity. Require a common definition and equality proof.'
    if any(x is not None for x in (left, right, domains)):
        if probe or relation == 'analogy' or None in (left, right, domains):
            raise ValueError('Use left, right and domains together for a non-analogy, without a matrix probe')
        for side in (left, right):
            parse(side, set(), predicate=relation != 'identity', allow_mod=True)
        tests = [('equality', f'({left}) == ({right})')]
        if relation != 'identity':
            tests = [('forward', f'not ({left}) or ({right})')]
            if relation == 'equivalence':
                tests.append(('reverse', f'not ({right}) or ({left})'))
        report['box'] = domains
        report['filters'] = assumptions or []
        report['search'] = {label: dict(formula=formula, **counterexample(formula, domains, assumptions))
                            for label, formula in tests}
    else:
        if probe is None and 'smith' in words and (mixed or 'determinant' in words):
            probe = 'determinant_smith'
        if probe is None and 'determinant' in words and 'index' in words:
            probe = 'determinant_index'
        if probe is not None:
            report['scope'] = 'Fixed probe only. Prose and user restrictions are not applied. A collision need not refute the submitted claim.'
            report['search'] = {probe: matrix_probe(probe, rank)}
        else:
            report['search'] = {}
            duties.append('No search run. Supply integer formulas and bounds or construct a minimal example by hand. Try equal observations with different targets.')
    if any('witness' in test for test in report['search'].values()):
        report['action'] = 'Withhold the assertion. Check the witness and show which direction and hypotheses it actually addresses.'
    elif any(test.get('undefined') or not test['tested'] for test in report['search'].values()):
        report['action'] = 'Resolve undefined cases or empty admissible ranges before drawing conclusions.'
    else:
        report['action'] = 'Review missing fields and discharge proof obligations independently.'
    return report
