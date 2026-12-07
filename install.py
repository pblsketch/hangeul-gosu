# -*- coding: utf-8 -*-
"""한글 고수 설치: 필요한 파이썬 꾸러미를 깔고, 내 컴퓨터의 AI 도구가 스킬을 찾는 폴더에 넣는다.

    python3 install.py              # 꾸러미 설치 + 스킬 폴더에 복사(Claude Code, Codex, Gemini CLI 등)
    python3 install.py --list       # 어디에 넣을지 보기만
    python3 install.py --only claude          # 한 곳만(claude, agents)
    python3 install.py --link       # 복사 대신 이 폴더를 가리키는 링크(이 폴더를 고치거나 git pull하면 바로 반영)
    python3 install.py --no-pip     # 꾸러미 설치를 건너뜀
    python3 install.py --uninstall  # 넣은 스킬 폴더를 지움

넣는 곳
    claude   ~/.claude/skills/hangeul-gosu   Claude Code(터미널, VS Code·JetBrains 확장, 데스크톱 앱의 Code)
    agents   ~/.agents/skills/hangeul-gosu   공개 표준(Agent Skills) 폴더: Codex(CLI·앱·IDE), Gemini CLI, 그 밖에 이 폴더를 읽는 에이전트

윈도·맥·리눅스 모두 같은 명령이다(윈도는 python 또는 py -3).
"""
import os, sys, shutil, subprocess

ROOT = os.path.dirname(os.path.abspath(__file__))
NAME = 'hangeul-gosu'
HOME = os.path.expanduser('~')
TARGETS = {
    'claude': (os.path.join(HOME, '.claude', 'skills', NAME), 'Claude Code'),
    'agents': (os.path.join(HOME, '.agents', 'skills', NAME), 'Codex · Gemini CLI · Agent Skills 표준 폴더를 읽는 에이전트'),
}
SKIP_DIRS = {'.git', 'dist', 'out', '__pycache__', '.github', 'node_modules'}
SKIP_PATHS = {os.path.join('docs', 'images'), os.path.join('samples', 'out')}


def say(*a):
    print(*a, flush=True)


def ignore(d, names):
    rel = os.path.relpath(d, ROOT)
    out = set()
    for n in names:
        p = os.path.normpath(os.path.join(rel, n))
        if n in SKIP_DIRS or p in SKIP_PATHS or n.endswith('.pyc') or n.endswith('.render'):
            out.add(n)
    return out


def pip_install():
    req = os.path.join(ROOT, 'requirements.txt')
    wheels = os.path.join(ROOT, 'wheels')
    base = [sys.executable, '-m', 'pip', 'install', '-q', '-r', req]
    tries = [base, base + ['--user']]
    if os.path.isdir(wheels):      # 인터넷이 막힌 곳: 오프라인 묶음의 wheel
        tries.insert(0, [sys.executable, '-m', 'pip', 'install', '-q', '--no-index', '--find-links', wheels, '-r', req])
    for cmd in tries:
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0:
            say('  꾸러미 설치 완료')
            return True
    say('  꾸러미를 설치하지 못했습니다. 다음 명령을 직접 실행해 주세요:')
    say(f'    {sys.executable} -m pip install -r "{req}"')
    say('  (가상 환경을 쓰거나, 리눅스에서 막히면 --user 또는 --break-system-packages를 붙입니다)')
    return False


def same(path):
    try:
        return os.path.samefile(path, ROOT)
    except OSError:
        return False


def remove(path):
    if os.path.islink(path) or os.path.isfile(path):
        os.remove(path)
    elif os.path.isdir(path):
        shutil.rmtree(path)


def place(path, link):
    if same(path):
        say(f'  {path}: 이 폴더 자체라서 그대로 둡니다')
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.lexists(path):
        remove(path)
    if link:
        try:
            os.symlink(ROOT, path, target_is_directory=True)
            say(f'  링크: {path} → {ROOT}')
            return
        except OSError:
            say('  링크를 만들 수 없어(윈도는 관리자 권한이나 개발자 모드가 필요) 복사합니다')
    shutil.copytree(ROOT, path, ignore=ignore)
    say(f'  복사: {path}')


def main(argv):
    only = None
    if '--only' in argv:
        only = [x.strip() for x in argv[argv.index('--only') + 1].split(',') if x.strip()]
        bad = [x for x in only if x not in TARGETS]
        if bad:
            sys.exit(f'--only에 쓸 수 있는 이름: {", ".join(TARGETS)} (받은 값: {", ".join(bad)})')
    keys = only or list(TARGETS)
    if '--list' in argv:
        for k in keys:
            p, who = TARGETS[k]
            say(f'{k:7s} {p}  ({who}){"  [있음]" if os.path.lexists(p) else ""}')
        return
    if '--uninstall' in argv:
        for k in keys:
            p, _ = TARGETS[k]
            if os.path.islink(p) or (os.path.lexists(p) and not same(p)):      # 링크는 지우고, 이 폴더 자체는 남긴다
                remove(p); say(f'지움: {p}')
        return
    say('한글 고수 설치')
    if sys.version_info < (3, 10):
        sys.exit('파이썬 3.10 이상이 필요합니다.')
    if '--no-pip' not in argv:
        say('1) 파이썬 꾸러미')
        pip_install()
    say('2) 스킬 폴더')
    for k in keys:
        place(TARGETS[k][0], '--link' in argv)
    say('')
    say('설치했습니다. 쓰는 AI에서 이렇게 부탁해 보세요.')
    say('  "이 자료로 2027년 사업 계획서를 한글 파일로 만들어 줘"')
    say('  "가정통신문 한 쪽으로, 회신서 붙여서"')
    say('  "이 보고서 hwpx 점검해 줘"')
    say('Claude Code는 새 대화부터, Codex·Gemini CLI는 다시 실행하면 스킬 목록(/skills)에 보입니다.')
    say('쪽을 아래까지 자동으로 채우려면 한 번만: bash tools/setup_renderer.sh (맥·리눅스, 크로미움을 받습니다)')


if __name__ == '__main__':
    main(sys.argv[1:])
