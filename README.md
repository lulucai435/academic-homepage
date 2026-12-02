# Lulu Cai · 蔡璐璐

Lulu Cai’s bilingual academic homepage presents her research, publications and academic service at the University of Hong Kong. [Visit the homepage](https://lulu-cai-research.frankmoat33.chatgpt.site).

## Run locally

From the repository root, run the following with Python 3.7 or later. The generator uses only the Python standard library.

```sh
python3 render.py
python3 -m http.server 8000 --bind 127.0.0.1 --directory dist
```

Open [the local homepage](http://127.0.0.1:8000/). The top navigation switches between Chinese and English. To change the biography, news or papers, edit `render.py` and run it again. For static hosting, publish the contents of `dist/`.

## Credits and reuse

The original website code, including the generator, HTML templates, CSS and JavaScript, is available under the [MIT License](LICENSE). The portrait, monogram, personal profile and research content are separate from the code license. Replace the personal materials when adapting the site.

The two Noto CJK font subsets are distributed under the SIL Open Font License 1.1. [Bundled notice](dist/assets/Noto-license.txt) · [Noto CJK](https://github.com/notofonts/noto-cjk)

The research thumbnails illustrate the corresponding papers. Rights remain with the respective authors and rights holders.

| Asset | Figure source |
| --- | --- |
| Hyper-INRs | Qualitative comparison from [Scaling Optimization-Oriented Hypernetworks for Implicit Neural Representations](https://arxiv.org/abs/2611.10509) |
| PROFusion | [Paper](https://arxiv.org/abs/2509.24236) · [Figure on Siyan Dong’s homepage](https://siyandong.github.io/files/2026_ICRA_PROFusion.gif) |
| Reloc3r | [Paper](https://arxiv.org/abs/2412.08376) · [Figure on Siyan Dong’s homepage](https://siyandong.github.io/files/2025_CVPR_Reloc3r.png) |
| SG-NeRF | [Paper](https://arxiv.org/abs/2407.12667) · [Figure on Siyan Dong’s homepage](https://siyandong.github.io/files/2024_ECCV_SG-NeRF.png) |

The layout takes inspiration from [Yuhao Shen’s academic homepage](https://sylvan820.github.io/).
