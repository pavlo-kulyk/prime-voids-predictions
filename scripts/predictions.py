"""Predictions written down before the search reached the numbers they are about, and their check.

  python3 scripts/predictions.py make                     -> data/predictions_2026-12-07.json (made once, do not repeat)
  python3 scripts/predictions.py check results/search     -> compares the search results with that file

Only quadrillions 67-1000 count: ChatGPT had already searched up to 65.3e15. Counts use the Hardy-Littlewood
forecast (results/hl); colours use a fair coin, because both spirals have the same 24-number pattern.
"""
import collections, csv, glob, json, math, os, re, sys
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
FILE = os.path.join(ROOT, 'data', 'predictions_2026-12-07.json')
Q0, Q1 = 67, 1000


def quantile(lam, p):
    k, term = 0, math.exp(-lam); c = term
    while c < p: k += 1; term *= lam / k; c += term
    return k


def stay(lo, hi, n):
    """Chance that a fair +-1 walk of n steps from 0 never leaves lo..hi."""
    v = np.zeros(hi - lo + 1); v[-lo] = 1
    for _ in range(n): v = (np.append(v[1:], 0) + np.append(0, v[:-1])) / 2
    return float(v.sum())


def range_cdf(w, n):
    """Chance that (highest point - lowest point) of the walk is at most w."""
    return sum(stay(-a, w - a, n) for a in range(w + 1)) - sum(stay(-a, w - 1 - a, n) for a in range(w))


def combo_shares():
    """Expected shares of the splits of 18 primes over the three cells (leading order)."""
    import hl_prediction as hl
    masks = hl.subset_masks(18); logg = np.zeros(len(masks)); ok = np.ones(len(masks), bool)
    for p in hl.collision_primes():
        groups = {}
        for i, h in enumerate(hl.H): groups[h % p] = groups.get(h % p, 0) | 1 << i
        f = 1 - sum(((masks & g) != 0).astype(int) for g in groups.values()) / p
        ok &= f > 0; logg += np.log(np.where(f > 0, f, 1))
    g = np.where(ok, np.exp(logg - logg[ok].max()), 0); out = collections.Counter()
    z = np.sort(np.stack([sum((masks >> (8 * j + i)) & 1 for i in range(8)) for j in range(3)], 1), axis=1)
    for key in {tuple(r) for r in z.tolist()}: out['+'.join(map(str, key))] = float(g[(z == key).all(1)].sum() / g.sum())
    return dict(out.most_common())


def balance_rule(per_q):
    """'After a tie comes a pair': [pink, cyan] per quadrillion -> [(quadrillion of the tie, next non-empty one, has both colours)]."""
    out, p, c, tie = [], 0, 0, None
    for q, (a, b) in enumerate(per_q, 1):
        if not a and not b: continue
        if tie: out.append((tie, q, bool(a and b)))
        p += a; c += b; tie = q if p == c else None
    return out


def make():
    if os.path.exists(FILE): sys.exit('already written: ' + FILE)
    hl = list(csv.DictReader(open(os.path.join(ROOT, 'results/hl/hl_expected_by_quadrillion.csv'), encoding='utf-8-sig')))[Q0 - 1:Q1]
    e18, e19 = [float(r['at_least_18']) for r in hl], [float(r['at_least_19']) for r in hl]
    e20 = sum(float(r[f'exact_{k}']) for r in hl for k in range(20, 24)); L, M = sum(e18), sum(e19)
    half = next(Q0 + i for i in range(len(e19)) if sum(e19[:i + 1]) >= math.log(2))
    # how often a tie is followed by a pair if colours and places are random
    rng, hit, n = np.random.default_rng(1), 0, 0
    for _ in range(4000):
        pq = rng.poisson(np.array(e18) / 2, (2, len(e18))).T
        r = balance_rule([(1, 1)] + [tuple(x) for x in pq.tolist()]); n += len(r); hit += sum(x[2] for x in r)
    d = {'written': '2026-12-07', 'quadrillions': [Q0, Q1],
         'clusters': {'expected': round(L, 1), 'interval_90': [quantile(L, .05), quantile(L, .95)]},
         'at_least_19': {'expected': round(M, 2), 'probability_of_one_or_more': round(1 - math.exp(-M), 3), 'even_chance_by_quadrillion': half},
         'at_least_20': {'expected': round(e20, 3), 'probability_of_one_or_more': round(1 - math.exp(-e20), 3)},
         'balance': {'statistic': 'highest minus lowest point of (pink - cyan) over the new clusters only, starting from 0',
                     'supported_if_chance_at_most': .05,
                     'limit_by_number_of_clusters': {n: max((w for w in range(1, 40) if range_cdf(w, n) <= .05), default=0) for n in range(60, 161, 10)},
                     'median_by_number_of_clusters': {n: next(w for w in range(1, 90) if range_cdf(w, n) >= .5) for n in range(60, 161, 10)}},
         'pair_after_tie': {'rule_predicts': 1, 'chance_predicts': round(hit / n, 3)},
         'combinations_of_18': {k: round(v, 3) for k, v in combo_shares().items()}}
    json.dump(d, open(FILE, 'w'), indent=1); print(json.dumps(d, indent=1))


def check(folder):
    d = json.load(open(FILE)); done, hits = set(), []
    for f in glob.glob(os.path.join(folder, 'q*.csv')):
        s = open(f).read()
        if '\nsummary' in s: done.add(int(re.search(r'q(\d+)\.csv$', f)[1]) + 1)
        hits += [(int(x), c, int(k), int(m)) for c, x, k, m in re.findall(r'^hit,(\w+),(\d+),\d+,(\d+),(\d+)', s, re.M)]
    last = 0
    while last + 1 in done: last += 1
    if last < Q0: return print(f'searched to {last}; the predictions start at quadrillion {Q0}')
    quad = lambda x: (x + 7107) // 10 ** 15 + 1
    new = sorted(h for h in hits if Q0 <= quad(h[0]) <= min(last, Q1)); n = len(new)
    if last < Q1: print(f'UNFINISHED: quadrillions {Q0}-{last} of {Q0}-{Q1}')
    print(f"clusters: {n}; predicted {d['clusters']}")
    print(f"19 or more: {sum(h[2] >= 19 for h in new)}; predicted {d['at_least_19']}")
    print(f"20 or more: {sum(h[2] >= 20 for h in new)}; predicted {d['at_least_20']}")
    pink = sum(h[1] == 'pink' for h in new); tail = sum(math.comb(n, k) for k in range(0, min(pink, n - pink) + 1)) / 2 ** n
    print(f'pink {pink}, cyan {n - pink}; chance of a split this uneven or more: {min(1, 2 * tail):.3f}')
    w = [0]
    for h in new: w.append(w[-1] + (1 if h[1] == 'pink' else -1))
    r = max(w) - min(w); print(f"balance: range {r} (lowest {min(w)}, highest {max(w)}); chance of a range this narrow: {range_cdf(r, n):.3f} (the idea is supported if at most 0.05)")
    per = [[0, 0] for _ in range(last)]
    for h in hits:
        if quad(h[0]) <= last: per[quad(h[0]) - 1][h[1] == 'cyan'] += 1
    t = [x for x in balance_rule(per) if x[1] >= Q0]; print(f"pair after a tie: {sum(x[2] for x in t)} of {len(t)}; predicted {d['pair_after_tie']}")
    for c in ('pink', 'cyan'):
        s = collections.Counter('+'.join(map(str, sorted(bin(h[3] >> 8 * j & 255).count('1') for j in range(3)))) for h in new if h[1] == c and h[2] == 18)
        print(c, dict(s.most_common()))
    print('combinations predicted for both spirals:', d['combinations_of_18'])


if __name__ == '__main__':
    make() if sys.argv[1:] == ['make'] else check(sys.argv[2]) if sys.argv[1:2] == ['check'] and len(sys.argv) == 3 else sys.exit(__doc__)
