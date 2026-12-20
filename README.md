# ことテク テックブログ

ことならテックプロジェクトの発表スライドとブログ記事を置くリポジトリです。
1つの記事（スライド）につき1つのディレクトリを作ります。ディレクトリ名がそのまま記事名になります。

| ディレクトリ | 内容 |
| --- | --- |
| `drupal-cost-slides/` | Drupalを使ってHPをデプロイしようとしたが、コストの面から運用を断念した話 |
| `student-session-slides/` | ことならテックカンファレンス 学生セッション |

## スライドの作り方

スライドは [kotonara-tech/slide-template](https://github.com/kotonara-tech/slide-template) で md から PPTX にします。
初回は `pip install python-pptx` が必要です。

```
python <slide-template>/scripts/build_kotonara_theme_pptx.py 原稿.md -o 出力.pptx
```

写真を入れているスライドは、ビルドのあとに各ディレクトリのスクリプトを流します。

```
cd drupal-cost-slides && python add_photo.py drupal-cost-slides.pptx assets/speaker.jpg
cd student-session-slides && python add_session_photo.py student-session-slides.pptx assets/masui.jpg
```
