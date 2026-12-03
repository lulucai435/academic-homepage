"""Build the Chinese and English static pages. Run with python3 render.py."""
from html import escape
from pathlib import Path

DIST = Path(__file__).resolve().parent / 'dist'
HOMEPAGE = 'https://lulucai435.github.io/'
ENGLISH_PAGE = HOMEPAGE + 'en.html'
ELEC3544 = 'https://yangliu.mit.edu/course/elec3544_fall2026/'
EMAIL = 'lulu01cai@connect.hku.hk'
ADVISOR = 'https://yanchaoyang.github.io/'
SCHOLAR = 'https://scholar.google.com/citations?user=ezNJlh4AAAAJ'
GITHUB = 'https://github.com/lulucai435'
OPENREVIEW = 'https://openreview.net/profile?id=~Lulu_Cai1'
LINKEDIN = 'https://www.linkedin.com/in/lulu-cai-hku'
PAPERS = [
    {
        'slug': 'hyper-inrs', 'alt_zh': '不同方法生成的人脸图像和三维椅子与真实样本的对比',
        'alt_en': 'Generated faces and 3D chairs compared with baselines and ground truth',
        'venue': 'NeurIPS 2026',
        'title': 'Scaling Optimization-Oriented Hypernetworks for Implicit Neural Representations',
        'authors': 'Lulu Cai, Hanxiang Ren, Siyan Dong, Li Sun, Jiefeng Wu, Youyi Zheng, Yi Ma, Yanchao Yang',
        'zh': '超网络将每个输出神经元的权重编码为一个 token，用交叉注意力更新权重，一次前向传播即可从观测生成完整的隐式神经表示。',
        'en': 'A hypernetwork represents each output neuron’s weights with a token and updates the tokens through cross-attention, generating a full implicit neural representation in one forward pass.',
        'links': [('arXiv', 'https://arxiv.org/abs/2611.10509'), ('Code', 'https://github.com/lulucai435/hyper-inrs')],
    }, {
        'slug': 'profusion', 'alt_zh': '根据 RGB-D 视频重建的室内三维地图',
        'alt_en': 'An indoor 3D map reconstructed from RGB-D video',
        'venue': 'ICRA 2026',
        'title': 'PROFusion: Robust and Accurate Dense Reconstruction via Camera Pose Regression and Optimization',
        'authors': 'Siyan Dong, Zijun Wang, Lulu Cai, Yi Ma, Yanchao Yang',
        'zh': '相机快速转动时，系统先从相邻 RGB-D 帧回归相对位姿，再用深度观测细化估计，逐帧更新稠密三维地图。',
        'en': 'To reconstruct scenes during fast camera motion, PROFusion predicts relative poses from consecutive RGB-D frames and refines them against the evolving 3D map.',
        'links': [('arXiv', 'https://arxiv.org/abs/2509.24236'), ('Code', 'https://github.com/siyandong/PROFusion')],
    }, {
        'slug': 'reloc3r', 'alt_zh': '从不同视角拍摄的地标图像及其相对相机位姿',
        'alt_en': 'Landmark image pairs and their relative camera poses',
        'venue': 'CVPR 2025',
        'title': 'Reloc3r: Large-Scale Training of Relative Camera Pose Regression for Generalizable, Fast, and Accurate Visual Localization',
        'authors': 'Siyan Dong, Shuzhe Wang, Shaohui Liu, Lulu Cai, Qingnan Fan, Juho Kannala, Yanchao Yang',
        'zh': '在约 800 万对图像上训练相对位姿回归模型，再融合多个参考视角的预测，在新场景中确定查询相机的位置与朝向。',
        'en': 'Trained on roughly eight million image pairs, Reloc3r estimates relative camera poses and combines predictions from multiple reference views to localize a camera in a new scene.',
        'links': [('Paper', 'https://openaccess.thecvf.com/content/CVPR2025/html/Dong_Reloc3r_Large-Scale_Training_of_Relative_Camera_Pose_Regression_for_Generalizable_CVPR_2025_paper.html'), ('arXiv', 'https://arxiv.org/abs/2412.08376'), ('Code','https://github.com/ffrivera0/reloc3r')],
    }, {
        'slug': 'sg-nerf', 'alt_zh': '七种方法重建的雕像表面及局部放大图',
        'alt_en': 'Statue surfaces from seven reconstruction methods with magnified details',
        'venue': 'ECCV 2024',
        'title': 'SG-NeRF: Neural Surface Reconstruction with Scene Graph Optimization',
        'authors': 'Yiyang Chen, Siyan Dong, Xulong Wang, Lulu Cai, Youyi Zheng, Yanchao Yang',
        'zh': '当初始相机位姿存在误差时，利用场景图估计各视角的可靠性，再联合优化相机位姿和表面几何。',
        'en': 'When initial camera poses are unreliable, a scene graph estimates confidence across views and guides joint optimization of camera poses and surface geometry.',
        'links': [('Paper', 'https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/8870_ECCV_2024_paper.php'), ('arXiv', 'https://arxiv.org/abs/2407.12667'), ('Code', 'https://github.com/Iris-cyy/SG-NeRF')],
    },
]


def link(text, url):
    return f'<a href="{escape(url, quote=True)}">{escape(text)}</a>'


def publication(paper, lang):
    title = escape(paper['title'])
    authors = ', '.join('<strong>Lulu Cai</strong>' if name == 'Lulu Cai' else escape(name)
                        for name in paper['authors'].split(', '))
    labels = {'Paper': '会议论文', 'Code': '代码'} if lang == 'zh' else {}
    links = ' '.join(link(labels.get(label, label), url) for label, url in paper['links'])
    return f'''<article class="publication" id="{paper['slug']}">
      <div class="figure"><img width="560" height="338" src="assets/{paper['slug']}.webp" alt="{escape(paper['alt_'+lang], quote=True)}" loading="lazy"></div>
      <div class="paper-body"><p class="venue" lang="en">{paper['venue']}</p>
        <h3 lang="en">{link(paper['title'],paper['links'][0][1])}</h3>
        <p class="authors" lang="en">{authors}</p>
        <p class="summary">{escape(paper[lang])}</p>
        <div class="paper-links" aria-label="{title}">{links}</div>
      </div></article>'''


def render(lang):
    en = lang == 'en'
    def local(zh, english):
        return english if en else zh
    title = local('蔡璐璐（Lulu Cai）｜香港大学电机与计算机工程系博士生',
                  'Lulu Cai | PhD Student at the University of Hong Kong')
    canonical = ENGLISH_PAGE if en else HOMEPAGE
    cv_files = [
        ('zh-CN', 'Lulu_Cai_CV_CN.pdf', local('下载中文简历（PDF）', 'Download Chinese CV (PDF)')),
        ('en', 'Lulu_Cai_CV_EN.pdf', local('下载英文简历（PDF）', 'Download English CV (PDF)')),
    ]
    if en:
        cv_files.reverse()
    cv_links = ' '.join(
        f'<a href="cv/{filename}" download="{filename}" type="application/pdf" hreflang="{code}">{label}</a>'
        for code, filename, label in cv_files
    )
    name = local('蔡璐璐', 'Lulu Cai')
    other_name = local('Lulu Cai', '蔡璐璐')
    headings = [local('研究论文','Publications'),local('教育背景','Education'),local('学术服务','Academic Service')]
    ids = ['publications', 'education', 'service']
    news_heading = local('近期动态', 'Recent News')
    nav = link(local('动态', 'News'), '#news') + ''.join(
        link(label, '#' + key) for label, key in zip(headings, ids))
    languages = []
    for code, url, label in [('zh-CN', 'index.html', '中文'), ('en', 'en.html', 'English')]:
        selected = ' aria-current="page"' if code == local('zh-CN', 'en') else ''
        languages.append(f'<a href="{url}" lang="{code}" hreflang="{code}"{selected}>{label}</a>')
    advisor = link('Yanchao Yang', ADVISOR)
    bio = local(f'我是香港大学电机与计算机工程系博士生，导师是 {advisor} 教授。本科毕业于浙江大学，主修 CSE。',
                f'I am a PhD student in the Department of Electrical and Computer Engineering at the University of Hong Kong, advised by {advisor}. I received my bachelor’s degree in CSE from Zhejiang University.')
    research = local('我的研究兴趣包括机器人操作与三维视觉。过去的工作涉及从图像估计相机位姿、重建三维场景，以及用超网络生成隐式神经表示。',
                     'My research interests include robot manipulation and 3D vision. My work explores how to estimate camera poses from images, reconstruct 3D scenes, and generate implicit neural representations with hypernetworks.')
    desc = local('蔡璐璐（Lulu Cai）是香港大学电机与计算机工程系博士生，研究方向包括机器人操作、三维视觉与隐式神经表示。',
                 'Lulu Cai is a PhD student in Electrical and Computer Engineering at the University of Hong Kong. Her research interests include robot manipulation, 3D vision, and implicit neural representations.')
    course = link('ELEC3544 · Data Science with Foundation Models', ELEC3544)
    hyper = link('Hyper-INRs', 'https://arxiv.org/abs/2611.10509')
    award = link('ICML 2026 Gold Reviewer', 'https://icml.cc/Conferences/2026/ProgramCommittee')
    profusion = link('PROFusion', '#profusion')
    reloc3r = link('Reloc3r', '#reloc3r')
    news = [
        ('2026-11', 'Nov 2026', local(f'我们在 NeurIPS 2026 的论文 {hyper} 已上线 arXiv。',
                                      f'Our NeurIPS 2026 paper {hyper} is now on arXiv.')),
        ('2026-05', 'May 2026', local(f'我获评 {award}。', f'I was named an {award}.')),
        ('2026-01', 'Jan 2026', local(f'我们的稠密三维重建工作 {profusion} 被 ICRA 2026 录用。',
                                      f'Our paper on dense 3D reconstruction, {profusion}, was accepted to ICRA 2026.')),
        ('2025-02', 'Feb 2025', local(f'我们的视觉定位工作 {reloc3r} 被 CVPR 2025 录用。',
                                      f'Our visual localization paper {reloc3r} was accepted to CVPR 2025.')),
    ]
    news_rows = ''.join(
        f'<li><time datetime="{date}">{local(date.replace("-", "."), month)}</time><span>{item}</span></li>'
        for date, month, item in news
    )
    publications = '\n'.join(publication(p, lang) for p in PAPERS)
    dates = local('2024.09 至今','Sep 2024 – present'),local('2020.09 – 2024.06','Sep 2020 – Jun 2024')
    schools = local('香港大学','The University of Hong Kong'),local('浙江大学','Zhejiang University')
    degrees = local('电机与计算机工程 · 博士在读','PhD in Electrical and Computer Engineering, in progress'),local('CSE · 工学学士','BEng in CSE')
    degree_rows = ''.join(f'<div class="edu-row"><dt>{school}</dt><dd>{degree}</dd><dd class="dates">{date}</dd></div>' for school, degree, date in zip(schools,degrees,dates))
    return f'''<!doctype html>
<html lang="{local('zh-CN','en')}"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="theme-color" content="#f9fafb">
<link rel="canonical" href="{canonical}">
<link rel="alternate" hreflang="zh-CN" href="{HOMEPAGE}"><link rel="alternate" hreflang="en" href="{ENGLISH_PAGE}">
<link rel="alternate" hreflang="x-default" href="{HOMEPAGE}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{canonical}">
<link rel="icon" href="assets/monogram.png"><link rel="stylesheet" href="style.css">
<script src="language.js" defer></script>
</head><body id="top"><a class="skip" href="#main">{local('跳到正文','Skip to content')}</a>
<header class="top"><div class="wrap nav"><a href="#top" class="brand" lang="en">Lulu Cai</a>
<nav class="section-nav" aria-label="{local('主导航','Primary navigation')}">{nav}</nav>
<nav class="language-switch" aria-label="{local('切换语言', 'Language')}">{''.join(languages)}</nav></div></header>
<main class="wrap" id="main">
<section class="profile" aria-labelledby="name"><img class="portrait" src="assets/lulu-cai.webp" width="1200" height="1200" fetchpriority="high" alt="{local('蔡璐璐的肖像','Portrait of Lulu Cai')}">
<div class="bio"><h1 id="name">{name} <span lang="{local('en','zh-CN')}">{other_name}</span></h1>
<p>{bio}</p><p>{research}</p>
<div class="contact">{link(EMAIL,'mailto:'+EMAIL)}{link('Google Scholar', SCHOLAR)}{link('GitHub', GITHUB)}{link('OpenReview', OPENREVIEW)}{link('LinkedIn', LINKEDIN)}</div>
<div class="contact">{cv_links}</div></div></section>
<section class="section" id="news" aria-labelledby="news-title"><h2 id="news-title">{news_heading}</h2>
<ul class="news-list">{news_rows}</ul></section>
<section class="section" id="publications"><h2>{headings[0]}</h2><div class="papers">{publications}</div></section>
<section class="section" id="education"><h2>{headings[1]}</h2><dl>{degree_rows}</dl></section>
<section class="section service" id="service"><h2>{headings[2]}</h2>
<p><strong>{local('课程助教','Teaching Assistant')}</strong><span>{course}{local('，香港大学，2026 年秋季', ', HKU, Fall 2026')}</span></p>
<p><strong>{local('会议审稿','Conference reviewer')}</strong><span>ICML, AAAI, ICRA, CVPR</span></p>
<p><strong>{local('审稿荣誉','Recognition')}</strong><span lang="en">ICML 2026 Gold Reviewer</span></p></section>
</main></body></html>
'''


if __name__ == '__main__':
    for lang, name in [('zh', 'index.html'), ('en', 'en.html')]:
        (DIST / name).write_text(render(lang), encoding='utf-8')
