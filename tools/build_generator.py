"""Build the PG Generator plugin from the repository (the Generator tier of the sharing plan).

  python3 tools/build_generator.py --out <folder>      build the plugin into <folder>/pg-generator
  python3 tools/build_generator.py --out <folder> --version 1.1.0
  python3 tools/build_generator.py --out <folder> --zip     also write <folder>/pg-generator-<version>.zip to upload

The plugin is never edited by hand: its commands live in generator/skills/, and everything else is copied
from the repository as it stands, so a rebuild always carries the current rules, template and links:

  generator/skills/*            -> skills/            the /pg-draft, /pg-check and /pg-promote commands
  generator/PLUGIN-README.md    -> README.md
  templates/ (template, guide)  -> templates/
  standards/rules/PG-Rules.md   -> standards/rules/
  standards/training-hub/       -> standards/training-hub/   (the link list, not the Excel export)
  standards/numbering/*.json    -> standards/numbering/
  stakeholder register          -> standards/stakeholders/   names only, for the people's-names check
  tools/pg_check.py, pg_links.py -> tools/

The tools keep the repository's folder layout inside the plugin, so they run unchanged. BUILD.json records
the commit, the PG Rules version and the template release. Publish the built folder with the PublishPlugin
tool, or upload the zip in Claude (Settings, Plugins, Upload a plugin); never commit the build. The zip is written
here, with forward slashes in its paths: Windows PowerShell 5.1's Compress-Archive writes backslashes, which
the uploader rejects as invalid characters.
"""
import argparse, datetime, json, os, re, shutil, subprocess, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = 'pg-generator'


def copy(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--out', required=True, help='folder to build into; the plugin goes in <out>/pg-generator')
    ap.add_argument('--version', default='1.0.0')
    ap.add_argument('--zip', action='store_true', help='also write <out>/pg-generator-<version>.zip, ready to upload')
    a = ap.parse_args()

    out = os.path.join(os.path.abspath(a.out), NAME)
    if os.path.commonpath([out, ROOT]) == ROOT:
        sys.exit('Build outside the repository (the build is never committed).')
    if os.path.exists(out):
        shutil.rmtree(out)
    R = lambda *p: os.path.join(ROOT, *p)
    O = lambda *p: os.path.join(out, *p)

    # Commands and readme
    shutil.copytree(R('generator', 'skills'), O('skills'))
    copy(R('generator', 'PLUGIN-README.md'), O('README.md'))

    # Template and authoring guide
    for f in os.listdir(R('templates')):
        if f.endswith('.docx'):
            copy(R('templates', f), O('templates', f.replace(' ', '_')))  # no spaces in the plugin's paths

    # Rules, links, numbering
    copy(R('standards', 'rules', 'PG-Rules.md'), O('standards', 'rules', 'PG-Rules.md'))
    for f in ('README.md', 'training-hub-pgs.json'):
        copy(R('standards', 'training-hub', f), O('standards', 'training-hub', f))
    copy(R('standards', 'numbering', 'PG_Numbering_Master_Register.json'), O('standards', 'numbering', 'PG_Numbering_Master_Register.json'))

    # Names only: the checker flags a registered person's name in reader-facing text (rule 4.1)
    reg = json.load(open(R('standards', 'stakeholders', 'PG_Stakeholder_Register.json'), encoding='utf-8'))
    names = {'note': 'Names only, for the people\'s-names check (PG-Rules 4.1). The full register is in the PG Builder repository.',
             'people': [{'name': p['name']} for p in reg.get('people', []) if p.get('name')]}
    os.makedirs(O('standards', 'stakeholders'))
    json.dump(names, open(O('standards', 'stakeholders', 'PG_Stakeholder_Register.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

    # Tools
    for f in ('pg_check.py', 'pg_links.py'):
        copy(R('tools', f), O('tools', f))

    # Manifest and build record
    rules = open(R('standards', 'rules', 'PG-Rules.md'), encoding='utf-8').read()
    rv = re.search(r'^\| Version \| ([\d.]+)', rules, re.M)
    tv = re.search(r'Current release: \*\*v([\d.]+)\*\*', open(R('templates', 'README.md'), encoding='utf-8').read())
    try:
        commit = subprocess.run(['git', '-C', ROOT, 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    except Exception:
        commit = ''
    build = {'plugin': NAME, 'version': a.version, 'built': datetime.date.today().isoformat(), 'commit': commit,
             'pg_rules': rv.group(1) if rv else '', 'template_release': tv.group(1) if tv else ''}
    os.makedirs(O('.claude-plugin'))
    json.dump({'name': NAME, 'version': a.version,
               'description': 'Draft a D365 procedure guide in the house template from your sources, following the PG Rules: /pg-draft, /pg-check, /pg-promote. Built from the PG Builder (PG Rules v%s, template v%s).' % (build['pg_rules'], build['template_release']),
               'author': {'name': 'PG Builder'}},
              open(O('.claude-plugin', 'plugin.json'), 'w', encoding='utf-8'), indent=2)
    json.dump(build, open(O('BUILD.json'), 'w', encoding='utf-8'), indent=1)

    files = sum(len(fs) for _, _, fs in os.walk(out))
    result = {'out': out, 'files': files, **build}
    if a.zip:
        zpath = os.path.join(os.path.dirname(out), '%s-%s.zip' % (NAME, a.version))
        with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
            for d, _, fs in os.walk(out):
                for f in sorted(fs):
                    full = os.path.join(d, f)
                    z.write(full, os.path.relpath(full, out).replace(os.sep, '/'))
        result['zip'] = zpath
    print(json.dumps(result, indent=1))


if __name__ == '__main__':
    main()
