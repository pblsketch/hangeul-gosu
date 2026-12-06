# -*- coding: utf-8 -*-
"""그림 자리 관리: 문서에 넣을 외부 그림(이미지 생성 도구, 사진, 디자인 도구에서 만든 그림)을 그림 자리에 잇는다.

짓는 스크립트에서 b.slot('이름', 너비, 높이, brief='무슨 그림')이나 b.gallery([('이름', '설명'), …])로 자리를 만들면,
지을 때 <출력>.images.json에 자리 목록이 적힌다. 자리에 맞는 그림 파일이 images 폴더에 있으면 그 그림이 들어가고, 없으면 대신할 그림이 들어간다.

    python3 tools/images.py list  out.hwpx            # 빈 자리와 그림 주문서(크기·비율·주문 글)
    python3 tools/images.py place out.hwpx 자리이름 받은그림.png     # 받은 그림을 자리 이름으로 넣는다(그다음 문서를 다시 짓는다)
    python3 tools/images.py check out.hwpx            # 넣은 그림의 해상도와 잘리는 정도

그림을 만드는 일은 이 도구가 하지 않는다. 연결된 이미지 생성 도구(예: Canva의 이미지 생성, 그 밖의 이미지 생성 커넥터)가 있으면
에이전트가 list가 내준 주문 글로 그림을 만들어 place로 넣는다. 도구가 없으면 대신할 그림(내장 삽화)이 그대로 쓰인다.
"""
import sys, os, json, shutil


def load(out):
    p = out + '.images.json'
    if not os.path.exists(p):
        sys.exit('그림 자리 목록이 없습니다: ' + p + ' (문서에 b.slot()이나 b.gallery()의 그림 자리가 없거나 아직 짓지 않았습니다)')
    return json.load(open(p, encoding='utf8'))


def order(s, style):
    """그림 주문 글: 무엇을, 어떤 그림체로, 어떤 비율로."""
    w, h = s['w_mm'], s['h_mm']
    ratio = '가로로 긴' if w > h * 1.15 else ('세로로 긴' if h > w * 1.15 else '정사각형에 가까운')
    return (f'{s["brief"] or s["name"]}. {s.get("style") or style}. {ratio} 그림(가로 {w:g} : 세로 {h:g}). '
            '그림 안에 글자·숫자·로고·워터마크를 넣지 않는다. 중요한 것은 가운데에 두고 가장자리는 잘려도 되게 한다.')


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    cmd, out = sys.argv[1], sys.argv[2]
    m = load(out)
    slots = m['slots']
    if cmd == 'list':
        empty = [s for s in slots if s['status'] != 'filled']
        print(f'그림 자리 {len(slots)}개 가운데 빈 자리 {len(empty)}개. 그림 폴더: {m["image_dir"]}')
        for s in empty:
            print(f'\n■ {s["name"]}  {s["w_mm"]:g}×{s["h_mm"]:g}mm  (가장 작게 {s["min_px"][0]}×{s["min_px"][1]}px)')
            print('  주문:', order(s, m.get('style', '')))
            print('  넣을 파일:', s['file'])
        if not empty:
            print('모든 자리에 그림이 들어 있습니다.')
    elif cmd == 'place':
        name, src = sys.argv[3], sys.argv[4]
        s = next((x for x in slots if x['name'] == name), None)
        if not s:
            sys.exit(f'그림 자리 "{name}"이 없습니다: ' + ', '.join(x['name'] for x in slots))
        os.makedirs(m['image_dir'], exist_ok=True)
        ext = os.path.splitext(src)[1].lower() or '.png'
        for e in ('.png', '.jpg', '.jpeg', '.webp'):
            old = os.path.join(m['image_dir'], name + e)
            if os.path.exists(old):
                os.remove(old)
        dst = os.path.join(m['image_dir'], name + ext)
        shutil.copy(src, dst)
        print('넣음:', dst, '→ 문서를 다시 지으면 이 그림이 들어갑니다.')
    elif cmd == 'check':
        from PIL import Image
        bad = 0
        for s in slots:
            f = next((os.path.join(m['image_dir'], s['name'] + e) for e in ('.png', '.jpg', '.jpeg', '.webp')
                      if os.path.exists(os.path.join(m['image_dir'], s['name'] + e))), None)
            if not f:
                print(f'△ {s["name"]}: 빈 자리(대신할 그림이 들어가 있다)'); continue
            im = Image.open(f); w, h = im.size
            need = s['min_px']
            ar_slot, ar_img = s['w_mm'] / s['h_mm'], w / h
            cut = 1 - min(ar_slot / ar_img, ar_img / ar_slot)
            msg = []
            if w < need[0] * 0.75 or h < need[1] * 0.75:
                msg.append(f'해상도 부족 {w}×{h}px(권장 {need[0]}×{need[1]} 이상)'); bad += 1
            if cut > 0.30:
                msg.append(f'비율이 달라 {cut * 100:.0f}%가 잘린다(자리 {ar_slot:.2f}, 그림 {ar_img:.2f})')
            print(('✗ ' if msg else '✓ ') + f'{s["name"]}: ' + ('; '.join(msg) if msg else f'{w}×{h}px, 잘림 {cut * 100:.0f}%'))
        sys.exit(1 if bad else 0)
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main()
