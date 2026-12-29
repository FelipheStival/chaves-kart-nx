#!/usr/bin/env python3
"""Chaves Kart setup: acrescenta em variants.txt os shaders que o console teve de compilar durante o jogo.

    python chaves_variants_from_logs.py --logs <pasta ou arquivo> --glsl <glsl_opt> --variants data/variants.txt

O console anota cada um nos logs (switch/chaves-nx/logs/chaves_*.log):
    uam: ... run-time variant (stage S, N bytes, base M bytes HASH): id valor;...
HASH e M identificam o shader (FNV-1a 64 e tamanho do GLSL); o resto são as constantes da variante. O resultado é o
formato de variants.txt ("<vs|ps>_<HASH> id=valor,..."), só hashes e números, sem dados do jogo.
"""
import argparse
import os
import re

LINE = re.compile(r'run-time variant \(stage \d+, \d+ bytes, base (\d+) bytes ([0-9a-f]{16})\): (.*)$')
SHADER = re.compile(r'((?:vs|ps)_[0-9A-F]{16})\.glsl')
ITEM = re.compile(r'(\d+) (\d+)u?')


def fnv1a64(data):
    h = 0xcbf29ce484222325
    for b in data:
        h = ((h ^ b) * 0x100000001b3) & 0xFFFFFFFFFFFFFFFF
    return h


def log_files(paths):
    for path in paths:
        if os.path.isfile(path):
            yield path
            continue
        if not os.path.isdir(path):
            raise SystemExit(f'não encontrei {path}')
        for root, _, names in os.walk(path):
            for name in sorted(names):
                if name.endswith('.log'):
                    yield os.path.join(root, name)


def constants(text):
    """As constantes que o renderizador inseriu: os ids em ordem crescente no começo da lista."""
    pairs, last = [], -1
    for item in filter(None, (x.strip() for x in text.split(';'))):
        m = ITEM.fullmatch(item)
        if not m or int(m.group(1)) <= last:
            break
        last = int(m.group(1))
        pairs.append(f'{m.group(1)}={m.group(2)}')
    return ','.join(pairs)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('--logs', nargs='+', required=True, help='logs do console: arquivos ou pastas')
    ap.add_argument('--glsl', required=True, help='pasta glsl_opt gerada pelo setup')
    ap.add_argument('--variants', required=True, help='variants.txt a completar')
    a = ap.parse_args()

    by_size = {}
    for name in os.listdir(a.glsl):
        m = SHADER.fullmatch(name)
        if m:
            by_size.setdefault(os.path.getsize(os.path.join(a.glsl, name)), []).append(m.group(1))

    with open(a.variants, encoding='ascii') as f:
        lines = [line.strip() for line in f if line.strip()]
    known = set(lines)
    hashes, added, already, unmatched = {}, [], set(), set()
    for path in log_files(a.logs):
        with open(path, encoding='utf-8', errors='replace') as f:
            for line in f:
                m = LINE.search(line.rstrip())
                if not m:
                    continue
                size, want, text = int(m.group(1)), int(m.group(2), 16), m.group(3)
                for stem in by_size.get(size, []):
                    if stem not in hashes:
                        with open(os.path.join(a.glsl, stem + '.glsl'), 'rb') as g:
                            hashes[stem] = fnv1a64(g.read())
                    if hashes[stem] == want:
                        entry = f'{stem} {constants(text)}'.strip()
                        if entry in known:
                            already.add(entry)
                        else:
                            known.add(entry)
                            added.append(entry)
                        break
                else:
                    unmatched.add((size, want))

    if added:
        with open(a.variants, 'w', encoding='ascii', newline='\n') as f:
            f.write('\n'.join(lines + added) + '\n')
    print(f'{len(added)} variantes novas em {a.variants}, {len(already)} já estavam, '
          f'{len(unmatched)} de shaders que este pacote não tem')


if __name__ == '__main__':
    main()
