"""ビルド済みの学生セッション PPTX の「増井 崇」スライドに写真を入れる。

使い方: python add_session_photo.py student-session-slides.pptx assets/masui.jpg
"""
import sys
from pptx import Presentation
from pptx.util import Inches

pptx_path, photo_path = sys.argv[1], sys.argv[2]
prs = Presentation(pptx_path)
slide = next(s for s in prs.slides if s.shapes.title and s.shapes.title.text == "増井 崇")

size = Inches(3.6)
right_edge = Inches(12.5)  # 本文・フッターの右端にそろえる
left = right_edge - size
top = Inches(3.5) - size // 2  # 縦の緑バー（2.0〜5.0in）の中央にそろえる

# タイトルと肩書きは写真の手前まで
for ph in slide.placeholders:
    if ph.placeholder_format.idx in (0, 1):
        # 継承した位置をスライド側に書き出してから幅だけ変える
        ph.left, ph.top, ph.height = ph.left, ph.top, ph.height
        ph.width = left - ph.left - Inches(0.3)

pic = slide.shapes.add_picture(photo_path, left, top, size, size)
# 後ろの人を外し、本人の顔を中心に正方形で切り抜く
pic.crop_left, pic.crop_right = 0.17, 0.17
pic.crop_top, pic.crop_bottom = 0.12, 0.23
pic.name = "ファシリテーターの写真"
prs.save(pptx_path)
print("photo added:", round(left / 914400, 2), round(top / 914400, 2))
