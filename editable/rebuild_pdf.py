"""Build the screen PDF, print interior and cover from the editable sources."""
from pathlib import Path
import argparse, hashlib, json, os, re, shutil, subprocess

def build(source, destination):
    root = Path(__file__).resolve().parent
    destination = destination.resolve()
    if destination.exists() or destination.is_relative_to(root):
        raise SystemExit('Choose a new output directory outside this folder.')
    info = json.loads((source / 'ASSEMBLY.json').read_bytes())
    language = info['locale']
    tree = destination / 'source'
    shutil.copytree(source, tree)
    for extra in (root / 'print').glob('*'):
        path = tree / 'assets' / 'logos' / extra.name
        if not path.is_file():
            shutil.copyfile(extra, path)
        elif path.read_bytes() != extra.read_bytes():
            raise ValueError('Different logo with the same name')
    folder = tree / info['book_directory']
    env = dict(os.environ)
    for variable in ['BIBINPUTS', 'BSTINPUTS']:
        env[variable] = str(tree / 'bib') + os.pathsep + env.get(variable, '')
    env.update(MIKTEX_ENABLE_INSTALLER='0', MIKTEX_DISABLE_INSTALLER='1', max_print_line='360')
    for kind in ['slc-screen', 'slc-print', 'slc-print-cover']:
        name = kind + '-' + language
        def file(suffix):
            return folder / (name + suffix)
        def run(*cmd):
            print(name, cmd[0], flush=True)
            subprocess.run(cmd, check=True, env=env, cwd=folder)
        def state():
            return {ext: hashlib.sha256(file(ext).read_bytes()).digest()
                    for ext in ['.aux', '.glo', '.toc', '.pcr', '.out'] if file(ext).is_file()}
        def citations():
            return sorted(set(re.findall(rb'\\citation\{(.*?)\}', file('.aux').read_bytes())))
        args = ['-no-shell-escape', '-halt-on-error', '-interaction=nonstopmode',
                '-file-line-error', '-synctex=0', '-jobname=' + name, kind + '.tex']
        if kind == 'slc-print-cover':
            run('xelatex', '-recorder', *args)
        else:
            trial = ['xelatex', '-recorder', '-no-pdf', *args]
            run(*trial)
            run('bibtex', name)
            cites = citations()
            previous = None
            for _ in range(7):
                old = state()
                if previous != old['.glo']:
                    run('makeglossaries', name)
                    previous = old['.glo']
                run(*trial)
                if citations() != cites:
                    cites = citations()
                    run('bibtex', name)
                elif state() == old:
                    break
            else:
                raise RuntimeError('Unstable references in ' + name)
            run('xdvipdfmx', '-q', '-o', name + '.pdf', name + '.xdv')
        shutil.copyfile(file('.pdf'), destination / (name + '.pdf'))
        print('PDF', destination / (name + '.pdf'), flush=True)

if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--out', type=Path, required=True)
    build(Path(__file__).resolve().parent / 'source', cli.parse_args().out)

