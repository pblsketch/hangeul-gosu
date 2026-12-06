# -*- coding: utf-8 -*-
"""자체 시험: 견본을 새로 짓고 점검 도구가 제 일을 하는지 본다. 고친 뒤나 새 환경에서 한 번 돌린다.
    python3 tools/selftest.py [--render]
--render: 렌더러가 준비되어 있으면 쪽수, 쪽 채움, 차례 쪽 번호까지 시험한다(몇 분 걸린다)."""
import sys, os, re, json, subprocess, tempfile, shutil
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = lambda *a: os.path.join(ROOT, 'tools', *a)
S = lambda *a: os.path.join(ROOT, 'samples', *a)
tmp = tempfile.mkdtemp(prefix='gosu_selftest_')
res = []


def run(*cmd, env=None):
    r = subprocess.run([sys.executable] + list(cmd), capture_output=True, text=True, env=dict(os.environ, **(env or {})))
    return (r.stdout + r.stderr).strip(), r.returncode


def last_num(out, key):
    m = re.search(re.escape(key) + r'\s*(\d+)', out.split('\n')[-1] if out else '')
    return int(m.group(1)) if m else None


def check(name, ok, detail=''):
    res.append(ok)
    print(f'  {"통과" if ok else "실패"}  {name}' + (f'  ({detail})' if detail and not ok else ''))


print('1. 견본 짓기')
o, rc = run(S('make_samples.py'), tmp)
files = [os.path.join(tmp, f'sample_{p}.hwpx') for p in ('formal', 'refined', 'casual')]
check('프리셋 견본 3종', rc == 0 and all(os.path.exists(f) for f in files), o[-300:])
for name, script, out in (('쪽 구성 견본', 'make_paged.py', 'paged.hwpx'), ('보고서 견본(차례·그래프·조직도·각주)', 'make_report.py', 'report.hwpx'),
                          ('가정통신문 견본', 'make_letter.py', 'letter.hwpx'), ('기능 시험 문서(각주·겹선·캡션·제목 줄 반복)', 'make_feature_test.py', 'feature.hwpx'),
                          ('행사 안내 견본(표지·제호·삽화·연표·회신서)', 'make_guide.py', 'guide.hwpx'),
                          ('양식 견본', 'make_form.py', 'form.hwpx'), ('높이 맞춤용 문서', 'make_calibration.py', 'calib.hwpx'),
                          ('이음새 맞춤용 문서', 'make_junctions.py', 'junc.hwpx')):
    o, rc = run(S(script), os.path.join(tmp, out))
    check(name, rc == 0 and os.path.exists(os.path.join(tmp, out)), o[-300:])
    files.append(os.path.join(tmp, out))

parts = []
for preset in ('formal', 'refined', 'casual'):
    out = os.path.join(tmp, f'parts_{preset}.hwpx')
    o, rc = run(S('make_parts.py'), preset, out)
    check(f'부품 견본 {preset}', rc == 0 and os.path.exists(out), o[-300:])
    parts.append(out)

print('2. 지은 문서가 점검을 통과하는가')
for f in parts + [os.path.join(tmp, 'guide.hwpx'), os.path.join(tmp, 'letter.hwpx'), os.path.join(tmp, 'report.hwpx')]:
    b = os.path.basename(f)
    o, rc = run(T('check_design.py'), f); check(f'디자인(그림 비율·해상도·칸 바탕) {b}', rc == 0 and last_num(o, '고칠 것') == 0, o[-300:])
o, rc = run(T('lint_hwpx.py'), os.path.join(tmp, 'guide.hwpx')); check('구조 guide.hwpx', o.endswith('OK'), o[-200:])
o, rc = run(T('check_print.py'), os.path.join(tmp, 'guide.hwpx')); check('대비 guide.hwpx(그림 바탕 위 글 포함)', last_num(o, '대비 고칠 것') == 0, o[-300:])
for f in files[:6]:
    b = os.path.basename(f)
    o, rc = run(T('lint_hwpx.py'), f); check(f'구조 {b}', o.endswith('OK'), o[-200:])
    o, rc = run(T('lint_lines.py'), f, '4.0'); check(f'표 선 {b}', last_num(o, 'near-miss') == 0, o[-200:])
    o, rc = run(T('lint_style.py'), f, '--kind', 'letter' if 'letter' in b else 'plan'); check(f'문장 {b}', last_num(o, '반드시 고침') == 0, o[-300:])
    o, rc = run(T('check_print.py'), f); check(f'대비 {b}', last_num(o, '대비 고칠 것') == 0, o[-300:])

print('3. 심어 둔 오류를 잡는가')
o, rc = run(T('lint_style.py'), S('seeded_errors.txt'), T('style_rules.json'), S('seeded_terms.json'))
check('문장: 반드시 고침 11, 살펴봄 4, 용어 흔들림 1', (last_num(o, '반드시 고침'), last_num(o, '살펴봄'), last_num(o, '용어 흔들림')) == (11, 4, 1), o.split('\n')[-1])
o, rc = run(T('check_numbers.py'), S('seeded_numbers.txt'))
check('수치: 다시 볼 수치 3, 채우지 않은 자리 2', (last_num(o, '다시 볼 수치'), last_num(o, '채우지 않은 자리')) == (3, 2), o.split('\n')[-1])
o, rc = run(T('check_official.py'), S('seeded_official.txt'), '--letter')
check('공문서 표기: 항목 1, 날짜 4, 시간 1, 금액·붙임·끝 3',
      (last_num(o, '항목 기호'), last_num(o, '날짜'), last_num(o, '시간'), last_num(o, '금액·붙임·끝')) == (1, 4, 1, 3), o.split('\n')[-1])
p = os.path.join(tmp, 'priv.txt')
open(p, 'w', encoding='utf8').write('담당 010-1234-5678\n3학년 2반 5번 김가람 학생\n번호 900101-1234567\n전 학년 24학급 학생\n')
o, rc = run(T('check_privacy.py'), p)
check('개인정보: 반드시 지움 1, 살펴봄 2', (last_num(o, '반드시 지움'), last_num(o, '살펴봄')) == (1, 2) and rc == 1, o.split('\n')[-1])

print('3-2. 그림 자리(외부 그림 연결)')
gd = os.path.join(tmp, 'guide.hwpx')
o, rc = run(T('images.py'), 'list', gd); check('그림 자리 목록: 빈 자리 4개', '빈 자리 4개' in o, o[:200])
imgdir = os.path.join(tmp, 'ext_images'); os.makedirs(imgdir, exist_ok=True)
from PIL import Image as _I
src = os.path.join(tmp, 'gen.png'); _I.new('RGB', (900, 1200), '#DDE8E1').save(src)
gd2 = os.path.join(tmp, 'guide2.hwpx')
o, rc = run(S('make_guide.py'), gd2, env={'GOSU_IMAGES': imgdir})
o, rc = run(T('images.py'), 'place', gd2, 'festival-day', src)
o, rc = run(S('make_guide.py'), gd2, env={'GOSU_IMAGES': imgdir})
o, rc = run(T('images.py'), 'list', gd2); check('받은 그림을 자리에 넣고 다시 지으면 빈 자리 3개', '빈 자리 3개' in o, o[:200])
o, rc = run(T('images.py'), 'check', gd2); check('넣은 그림의 해상도·잘림 확인', '✓ festival-day' in o, o[-300:])
o, rc = run(T('check_design.py'), gd2); check('외부 그림을 넣은 문서의 디자인 점검', rc == 0, o[-300:])

print('4. 확정 문구, 전후 목록, 인용, 양식 채우기')
rep = os.path.join(tmp, 'report.hwpx')
txt, _ = run(T('dumptext.py'), rep)
para = next(l for l in txt.split('\n') if l.startswith('학급 문고를 정비하고'))
lock = os.path.join(tmp, 'locked.txt'); open(lock, 'w', encoding='utf8').write(para + '\n')
o, rc = run(T('check_locked.py'), rep, lock); check('확정 문구가 그대로면 통과', rc == 0, o[-200:])
alt = os.path.join(tmp, 'altered.txt'); open(alt, 'w', encoding='utf8').write(txt.replace('한 해 동안 운영하였다', '일 년 동안 운영하였다'))
o, rc = run(T('check_locked.py'), alt, lock); check('확정 문구가 바뀌면 잡음', rc == 1 and '바뀐 것 1' in o, o[-200:])
base = os.path.join(tmp, 'base.txt'); open(base, 'w', encoding='utf8').write(txt)
o, rc = run(T('difftext.py'), base, alt); check('전후 목록: 바뀐 문단 1', '바뀐 문단 1 · 새 문단 0 · 없어진 문단 0' in o, o[:200])
o, rc = run(T('check_refs.py'), rep); check('인용: 참고문헌 2건, 확인 표시 1', '참고문헌 2건' in o and last_num(o, '확인 표시') == 1, o[-200:])
o, rc = run(T('fill_form.py'), os.path.join(tmp, 'form.hwpx'), os.path.join(tmp, 'form_filled.hwpx'), S('form_data.json'))
check('양식 채우기: 못 찾음 0', rc == 0 and '못 찾음 0종' in o, o[-200:])
o, rc = run(T('lint_hwpx.py'), os.path.join(tmp, 'form_filled.hwpx')); check('채운 양식의 구조', o.endswith('OK'), o[-200:])
cfg = os.path.join(tmp, 'doc.json')
json.dump({'max_pages': 4, 'locked': 'locked.txt', 'required': ['운영 목적', '참고문헌'], 'criteria': [{'name': '결과 분석', 'find': ['운영 결과', '다음 해 운영 방향']},
                                                                                              {'name': '없는 기준', 'find': ['국제 교류']}]},
          open(cfg, 'w', encoding='utf8'), ensure_ascii=False)
o, rc = run(T('check_all.py'), rep, cfg, '--no-render')
check('한 번에 점검: 고칠 것 0, 빠진 심사 기준 1', '고칠 것 0' in o and '대응이 빈 기준: 없는 기준' in o, o[-400:])

if '--render' in sys.argv:
    print('5. 렌더러')
    www = os.environ.get('RHWP_WWW', T('rhwp_www'))
    if not os.path.exists(os.path.join(www, 'rhwp.js')):
        check('렌더러 준비(bash tools/setup_renderer.sh)', False, 'rhwp.js 없음')
    else:
        o, rc = run(T('render.py'), files[0], os.path.join(tmp, 'r')); check('견본 그리기', bool(re.search(r'pages \d+', o)), o[-200:])
        o, rc = run(T('autofit.py'), S('make_paged.py'), os.path.join(tmp, 'fit', 'paged.hwpx'), '--tails')
        check('쪽 채움: 2쪽으로 끝남', bool(re.findall(r'쪽수 2\(넓힌 판 2\)', o)) and '?' not in o.split('\n')[-2], o[-300:])
        o, rc = run(T('autofit.py'), S('make_report.py'), os.path.join(tmp, 'fit', 'report.hwpx'))
        o, rc = run(T('toc.py'), S('make_report.py'), os.path.join(tmp, 'fit', 'report.hwpx'))
        check('차례 쪽 번호: 01장 1쪽, 02장 2쪽', bool(re.search(r'01\. 운영 요약\s+1\b', o)) and bool(re.search(r'02\. 운영 결과\s+2\b', o)), o[-400:])
        o, rc = run(T('autofit.py'), S('make_letter.py'), os.path.join(tmp, 'fit', 'letter.hwpx'))
        check('가정통신문 쪽 채움(늘림 자리): 1쪽으로 끝남', bool(re.findall(r'쪽수 1\(넓힌 판 1\)', o)) and '?' not in o.split('\n')[-2], o[-300:])
        rd = os.path.join(tmp, 'rb')
        o, rc = run(T('render.py'), os.path.join(tmp, 'fit', 'letter.hwpx'), rd, env={'PNG': '1'})
        o, rc = run(T('check_blank.py'), rd); check('빈 자리 점검이 돈다', '빈 자리 점검' in o, o[-200:])

shutil.rmtree(tmp, ignore_errors=True)
print(f'\n{sum(res)}/{len(res)} 통과' + ('' if all(res) else ' · 실패한 항목을 고친 뒤 다시 돌린다'))
sys.exit(0 if all(res) else 1)
