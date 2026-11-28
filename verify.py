#!/usr/bin/env python3
"""Reproduce the allocation from the precommitted rules and a verified beacon seed.
This checks the allocation, not the BLS signature. Obtain the seed from a trusted
signature-verifying drand client. No dependencies beyond Python 3.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

rules_path = Path(__file__).with_name('draw-rules.json')
raw = rules_path.read_bytes()
rules = json.loads(raw)
if len(sys.argv) != 2 or not re.fullmatch(r'[0-9a-fA-F]{64}', sys.argv[1]):
    sys.exit('Usage: python3 verify.py <64-character verified drand randomness>')
seed = sys.argv[1].lower()
ranking = sorted((hashlib.sha256(f'{seed}:{t}'.encode('utf-8')).hexdigest(), t) for t in rules['teams'])
print('Rules SHA-256:', hashlib.sha256(raw).hexdigest())
print('Round:', rules['round'])
print('Randomness:', seed)
for i, session in enumerate(rules['sessions']):
    print(f'\nSession {i+1} - {session["date"]}')
    for j, (digest, team) in enumerate(ranking[i*5:(i+1)*5], 1):
        print(f'  {j}. {team}  {digest}')
