"""Propose the next free guide code from the numbering register (PG-Rules 5.2, D-112).

Claude picks the family (rule "Classify by process outcome"); this script picks the number.

  python3 tools/pg_number.py --families [STREAM]        list families and what is used in each
  python3 tools/pg_number.py --family 220               next free code in the family holding 220
  python3 tools/pg_number.py --family "Customer Payments"
  python3 tools/pg_number.py --other                    next O-number (documents that are not guides)
  python3 tools/pg_number.py --family 220 --record "Title" --area O2C
                                                        also writes it to the register as Provisional
  python3 tools/pg_number.py --qrg 340                  next free QRG code (Q-code) in the family holding 340
  python3 tools/pg_number.py --qrg 340 --record "Title" --area Procurement --source "SOP name"
                                                        also writes it to qrg_series.allocations as Provisional

A code is never proposed when it is assigned or provisional in the register, withdrawn, on hold,
a former code that has not been released, on the Training Hub, or used by a guide folder in streams/.
Planned families (for example the 100 series, D-102) are listed but never allocated from, except for QRG
codes in a family marked qrg_open (100-109, D-135).
A Q-code (PG-Rules 11.5, D-129) is Q, the family's first two digits and a running number from 01. It is never
proposed when it is in the register's QRG list or used by a QRG folder (streams/<stream>/q<code>-...).
The PG Admin confirms a Provisional code, which then becomes Assigned.
"""
import argparse, datetime, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REG = os.path.join(ROOT, 'standards', 'numbering', 'PG_Numbering_Master_Register.json')
HUB = os.path.join(ROOT, 'standards', 'training-hub', 'training-hub-pgs.json')
STREAMS = os.path.join(ROOT, 'streams')


def load():
    with open(REG, encoding='utf-8') as f:
        return json.load(f)


def used_codes(reg):
    """Every code that must not be proposed, with the reason."""
    used = {}
    for g in reg.get('guides', []):
        used[str(g['code'])] = '%s in the register: %s' % (g.get('numbering_status', 'Assigned'), g['title'])
    for w in reg.get('withdrawn_codes', []):
        used.setdefault(str(w['code']), 'withdrawn: %s' % w['title'])
    for h in reg.get('allocation_holds', []):
        used.setdefault(str(h.get('code')), 'on hold')
    released = {str(r.get('code')) for r in reg.get('released_codes', [])}
    for m in reg.get('historical_mappings', []):
        c = str(m['former_code'])
        if c not in released:
            used.setdefault(c, 'former code of %s, not released' % m['former_title'])
    if os.path.exists(HUB):
        with open(HUB, encoding='utf-8') as f:
            hub = json.load(f)
        for g in hub if isinstance(hub, list) else hub.get('guides', []):
            c = str(g.get('code', ''))
            if c:
                used.setdefault(c, 'on the Training Hub: %s' % g.get('title', ''))
    if os.path.isdir(STREAMS):
        for stream in os.listdir(STREAMS):
            p = os.path.join(STREAMS, stream)
            if os.path.isdir(p):
                for d in os.listdir(p):
                    m = re.match(r'(\d{3})-', d)
                    if m:
                        used.setdefault(m.group(1), 'guide folder streams/%s/%s' % (stream, d))
    return used


def find_family(reg, key):
    fams = reg['families']
    if re.fullmatch(r'\d{3}', key):
        n = int(key)
        hits = [f for f in fams if f['start'] <= n <= f['end']]
    else:
        hits = [f for f in fams if key.lower() in f['family'].lower()]
    if len(hits) != 1:
        sys.exit('No single family matches %r: %s' % (key, ', '.join('%d-%d %s' % (f['start'], f['end'], f['family']) for f in hits) or 'none'))
    return hits[0]


def label(f):
    return '%d-%d %s (%s)' % (f['start'], f['end'], f['family'], f['series'])


def next_code(reg, fam):
    if fam.get('status', '').lower().startswith('planned') or 'unallocated' in fam['family'].lower():
        sys.exit('No code is allocated from %s. %s Ask the PG Admin.' % (label(fam), fam.get('status') or 'The family is unallocated.'))
    used = used_codes(reg)
    for n in range(fam['start'], fam['end'] + 1):
        if str(n) not in used:
            return str(n), used
    sys.exit('%s is full. Ask the PG Admin to open or extend a family.' % label(fam))


def next_other(reg):
    taken = [int(a['code'].split('-')[1]) for a in reg.get('other_series', {}).get('allocations', [])]
    return 'O-%04d' % ((max(taken) if taken else 0) + 1)


def next_qrg(reg, fam):
    planned = fam.get('status', '').lower().startswith('planned') and not fam.get('qrg_open')
    if planned or 'unallocated' in fam['family'].lower():
        sys.exit('No QRG code is allocated from %s. Ask the PG Admin.' % label(fam))
    prefix = 'Q' + str(fam['start'])[:2]
    used = {a['code'].upper(): '%s in the register: %s' % (a.get('status', 'Assigned'), a['title'])
            for a in reg.get('qrg_series', {}).get('allocations', [])}
    if os.path.isdir(STREAMS):
        for stream in os.listdir(STREAMS):
            p = os.path.join(STREAMS, stream)
            if os.path.isdir(p):
                for d in os.listdir(p):
                    m = re.match(r'(q\d{4})-', d, re.I)
                    if m:
                        used.setdefault(m.group(1).upper(), 'QRG folder streams/%s/%s' % (stream, d))
    for n in range(1, 100):
        code = '%s%02d' % (prefix, n)
        if code not in used:
            return code, {c: w for c, w in used.items() if c.startswith(prefix) and c < code}
    sys.exit('%s has no free QRG number. Ask the PG Admin.' % label(fam))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--families', nargs='?', const='', metavar='STREAM')
    ap.add_argument('--family')
    ap.add_argument('--other', action='store_true')
    ap.add_argument('--qrg', metavar='FAMILY', help='a QRG code (Q-code) in this family')
    ap.add_argument('--source', help='the QRG source, for --qrg --record')
    ap.add_argument('--record', metavar='TITLE')
    ap.add_argument('--area', help='stream for --record, for example O2C')
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    reg = load()
    if a.families is not None:
        used = used_codes(reg)
        for f in reg['families']:
            if a.families and a.families.lower() not in f['series'].lower():
                continue
            codes = [c for c in sorted(used) if c.isdigit() and f['start'] <= int(c) <= f['end']]
            print('%-52s %s%s' % (label(f), ', '.join(codes) or '-', '  [%s]' % f['status'] if f.get('status') else ''))
        return
    if a.other:
        code = next_other(reg)
        print(json.dumps({'code': code, 'series': 'Other'}) if a.json else 'Next O-number: %s' % code)
        return
    if a.qrg:
        fam = find_family(reg, a.qrg)
        code, skipped = next_qrg(reg, fam)
        famname = '%d-%d %s' % (fam['start'], fam['end'], fam['family'])
        if a.json:
            print(json.dumps({'code': code, 'family': famname, 'skipped': skipped}))
        else:
            print('Next free QRG code in %s: %s' % (label(fam), code))
            for c, why in sorted(skipped.items()):
                print('  %s skipped: %s' % (c, why))
        if a.record:
            if not a.area:
                sys.exit('--record needs --area')
            entry = {'code': code, 'title': a.record, 'family': famname, 'area': a.area}
            if a.source:
                entry['source'] = a.source
            entry.update({'allocated': datetime.date.today().isoformat(), 'owner': reg.get('owner', ''),
                          'status': 'Provisional', 'note': 'Proposed by Claude; the PG Admin confirms it (D-129).'})
            reg.setdefault('qrg_series', {}).setdefault('allocations', []).append(entry)
            with open(REG, 'w', encoding='utf-8', newline='\r\n') as f:  # the register uses CRLF
                json.dump(reg, f, indent=2, ensure_ascii=False)
                f.write('\n')
            print('Recorded %s %s as Provisional in the register\'s QRG list. Add its row to the README table.' % (code, a.record))
        return
    if not a.family:
        ap.error('give --family, --other, --qrg or --families')
    fam = find_family(reg, a.family)
    code, used = next_code(reg, fam)
    skipped = {c: why for c, why in used.items() if c.isdigit() and fam['start'] <= int(c) < int(code)}
    if a.json:
        print(json.dumps({'code': code, 'family': label(fam), 'skipped': skipped}))
    else:
        print('Next free code in %s: %s' % (label(fam), code))
        for c, why in sorted(skipped.items()):
            print('  %s skipped: %s' % (c, why))
    if a.record:
        if not a.area:
            sys.exit('--record needs --area')
        reg['guides'].append({'code': code, 'title': a.record, 'area': a.area, 'numbering_status': 'Provisional',
                              'note': 'Proposed by tools/pg_number.py on %s; the PG Admin confirms it (D-112).' % datetime.date.today().isoformat()})
        reg['guides'].sort(key=lambda g: int(g['code']) if str(g['code']).isdigit() else 9999)
        with open(REG, 'w', encoding='utf-8', newline='\r\n') as f:  # the register uses CRLF
            json.dump(reg, f, indent=2, ensure_ascii=False)
            f.write('\n')
        print('Recorded %s %s as Provisional in the register.' % (code, a.record))


if __name__ == '__main__':
    main()
