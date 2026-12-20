"""Synthetic repeated-symbol feedback exercise; no dictionaries, network or daily answers."""
from collections import Counter
from itertools import product
import unittest

def feedback(target, guess):
    if not target or len(target) != len(guess):
        raise ValueError('equal nonempty lengths required')
    result = ['.'] * len(target)
    remaining = Counter(t for t, g in zip(target, guess) if t != g)
    for i, (t, g) in enumerate(zip(target, guess)):
        if t == g:
            result[i] = 'G'
    for i, g in enumerate(guess):
        if result[i] != 'G' and remaining[g] > 0:
            result[i] = 'Y'
            remaining[g] -= 1
    return ''.join(result)

def assignment_oracle(target, guess):
    greens = {i for i, (t, g) in enumerate(zip(target, guess)) if t == g}
    positions = [i for i in range(len(target)) if i not in greens]
    def search(k, used, bits):
        if k == len(positions):
            return (sum(bits), tuple(bits))
        i = positions[k]
        candidates = [search(k+1, used, bits+[0])]
        for j in positions:
            if j not in used and target[j] == guess[i]:
                candidates.append(search(k+1, used | {j}, bits+[1]))
        return max(candidates)
    _, matched = search(0, set(), [])
    result = ['G' if i in greens else '.' for i in range(len(target))]
    for i, yes in zip(positions, matched):
        if yes:
            result[i] = 'Y'
    return ''.join(result)

def rows():
    words = [''.join(p) for p in product('AB', repeat=4)]
    for target in words:
        for guess in words:
            result = feedback(target, guess)
            yield dict(target=target, guess=guess, feedback=result,
                       green_count=result.count('G'), yellow_count=result.count('Y'),
                       absent_count=result.count('.'))

class FeedbackTests(unittest.TestCase):
    def test_oracle_all_binary_pairs_lengths_two_to_four(self):
        checked = 0
        for n in range(2,5):
            words = [''.join(p) for p in product('AB',repeat=n)]
            for target in words:
                for guess in words:
                    self.assertEqual(feedback(target,guess),assignment_oracle(target,guess))
                    checked += 1
        self.assertEqual(checked,336)
    def test_literal_and_inventory_invariants(self):
        self.assertEqual(feedback('ABBA','AAAA'),'G..G')
        self.assertEqual(feedback('ABBA','BAAA'),'YY.G')
        self.assertEqual(feedback('ABBA','BAAB'),'YYYY')
        for row in rows():
            target, guess, result = row['target'], row['guess'], row['feedback']
            for c in 'AB':
                matched = sum(g==c and r!='.' for g,r in zip(guess,result))
                self.assertEqual(matched,min(target.count(c),guess.count(c)))
            self.assertEqual(len(result),4)
    def test_invalid_lengths(self):
        for a,b in [('', ''), ('AB','A')]:
            with self.assertRaises(ValueError): feedback(a,b)

if __name__ == '__main__':
    unittest.main()
