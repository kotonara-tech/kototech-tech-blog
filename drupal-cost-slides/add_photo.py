"""ビルド済み PPTX の「自己紹介」スライドに発表者の写真を入れる。

使い方: python add_photo.py drupal-cost-slides.pptx assets/speaker.jpg
"""
import sys
from pptx import Presentation
from pptx.util import Inches

pptx_path, photo_path = sys.argv[1], sys.argv[2]
prs = Presentation(pptx_path)
slide = next(s for s in prs.slides if s.shapes.title and s.shapes.title.text == "自己紹介")

body = next(sh for sh in slide.placeholders if sh.placeholder_format.idx == 1)
size = Inches(3.6)
right_margin = prs.slide_width - (body.left + body.width)
left = prs.slide_width - right_margin - size
top = body.top
# 本文は写真の手前まで
body.width = left - body.left - Inches(0.3)

pic = slide.shapes.add_picture(photo_path, left, top, size, size)
# 両端に写り込んだ人を外し、本人を中心に正方形で切り抜く
pic.crop_left, pic.crop_right = 0.17, 0.17
pic.crop_top, pic.crop_bottom = 0.08, 0.26
pic.name = "発表者の写真"
prs.save(pptx_path)
print("photo added:", round(left / 914400, 2), round(top / 914400, 2))
