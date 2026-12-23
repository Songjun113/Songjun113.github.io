"""Edit the paired entries here and run python _build.py to regenerate both homepages."""
from pathlib import Path
from html import escape

root = Path(__file__).parent
papers = [
    ('2026', 'JMIR Serious Games', '10.2196/83128',
     'Analysis of Spatiotemporal Features in a Virtual Navigation Game Across Different Age Groups: Quantitative Research',
     'Xiaofeng Qiao, Shan Tian, Min Tang, Shipei He, Jinghui Wang, Linyuan Fan, Yuanjie Zhu, Zhiyang Zhang, Songjun Du, Chaojie Dong, Yepu Chen, Xiaoyu Liu'),
    ('2025', 'Medicine in Novel Technology and Devices', '10.1016/j.medntd.2025.100408',
     'Mixed reality-based upper limb motor function assessment system: Feasibility and reliability study for PSCI rehabilitation',
     'Songjun Du, Zhuohang He, Chenyu Wu, Tong Lyu, Moyang Liu, Yijin Li, Lu Wen, Xiaoyu Liu'),
    ('2025', 'IEEE Journal of Biomedical and Health Informatics', '10.1109/JBHI.2025.3576248',
     'An Optimization Strategy Allowing a Tactile Glove With Minimal Tactile Sensors for Soft Object Identification',
     'Min Tang, Xiaoyu Liu, Xiaofeng Qiao, Yuanjie Zhu, Linyuan Fan, Songjun Du, Duo Chen, Jinghui Wang, Zhiyang Zhang, Wanxin Zhang, Yifang Xiang, Yepu Chen, Jieyi Guo, Yubo Fan'),
    ('2025', 'Chinese Journal of Stroke', '10.3969/j.issn.1673-5765.2025.04.003',
     'Construction of an Artificial Intelligence Upper Limb Multi-Joint Motion State Recognition System Based on IMU Signals—A Preliminary Study for the Development of an Artificial Intelligence Motor Function Assessment and Detection System after Stroke',
     'Xiangxin Cheng, Shuo Zhang, Songjun Du, Ziyang Liu, Hongyu Zhou, Weili Jia, Zixiao Li, Tao Liu'),
]

projects = [
    ('2025–26', '202510006131', '触觉神经信号编解码及其在卒中感觉运动康复中的应用', 'Encoding and decoding tactile neural signals for sensorimotor rehabilitation after stroke', '国家级大学生创新训练计划 · 负责人', 'National Undergraduate Innovation Training Program · Project lead'),
    ('2025–26', 'S202510006138', 'AI 融合混合现实干预卒中后认知障碍的机制探索与效果验证系统', 'Investigating AI-assisted mixed reality interventions for post-stroke cognitive impairment', '北京市大学生创新训练计划 · 项目成员', 'Beijing Undergraduate Innovation Training Program · Team member'),
    ('2024–25', 'QY24143', '面向卒中患者的多模态融合手功能个性化评估康复平台', 'Personalized multimodal hand assessment and rehabilitation after stroke', '北京市自然科学基金本科生“启研”计划 · 负责人', 'Beijing Natural Science Foundation · Undergraduate research grant · Project lead'),
]
ip = [
    ('2025', 'CN118787340B', '一种基于多模态数据融合的手部康复评估系统及方法', 'Hand rehabilitation assessment using multimodal data fusion', '发明专利授权 · 第一发明人', 'Granted patent · First inventor'),
    ('2026', 'CN121415024A', '一种体表三维温度靶点自动规划方法和相关装置', 'Automatic planning of 3D thermal targets on the body surface', '发明专利申请公开 · 第二发明人', 'Published patent application · Second inventor'),
    ('2025', 'CN121075644A', '一种基于混合现实技术的精细运动评估及康复系统及方法', 'Mixed reality for fine motor assessment and rehabilitation', '发明专利申请公开 · 第一发明人', 'Published patent application · First inventor'),
    ('2024', '2024SR0743523', '面向卒中患者的多模态融合手功能个性化评估平台 V1.0.0', 'Personalized multimodal hand assessment platform for stroke survivors V1.0.0', '软件著作权登记', 'Software copyright registration'),
]
awards = [
    ('2026','北京航空航天大学优秀毕业生、校级优秀本科毕业设计（论文）','Outstanding Graduate and Outstanding Undergraduate Thesis, Beihang University'),
    ('2025','中国生物医学工程大会暨创新医疗峰会优秀论文竞赛一等奖','First Prize, Outstanding Paper Competition, China Biomedical Engineering Conference'),
    ('2025','“北航榜样”大学生年度人物 · 创新表率之星','Beihang Student of the Year · Innovation Award'),
    ('2025','中国国际大学生创新大赛北京赛区一等奖、“京彩大创”北京市一等奖','First prizes, China International College Students’ Innovation Competition (Beijing) and Beijing College Student Innovation and Entrepreneurship Competition'),
    ('2025','第 35 届冯如杯主赛道、九洲“互联世界”专项竞赛一等奖','First prizes, 35th Fengru Cup, main and Connected World tracks'),
    ('2024','第 19 届“挑战杯”揭榜挂帅专项赛特等奖（擂主）','Grand Prize, 19th Challenge Cup, special competition'),
    ('2024','第九届全国大学生生物医学工程创新设计竞赛一等奖','First Prize, 9th National Undergraduate Biomedical Engineering Innovation Design Competition'),
    ('2023','第 33 届冯如杯创意赛道特等奖、冯如星创新创业之星','Grand Prize, 33rd Fengru Cup, Creative Track · Fengru Innovation and Entrepreneurship Star'),
]
archive = [
    ('p2.png','多模态手功能评估','Multimodal hand assessment','融合弯曲、惯性和表面肌电信号，控制气动康复手套。','Combined flex, inertial and surface EMG signals with a pneumatic rehabilitation glove.'),
    ('p3.png','冲击波治疗三维定位','3D targeting for shockwave therapy','结合红外热成像、目标检测与深度映射定位理疗区域。','Mapped thermal images to depth data to locate treatment regions.'),
    ('p6.png','近视风险评估','Myopia risk assessment','开发整合图像分割、三维建模与风险评分的桌面工具。','Built a desktop tool for image segmentation, 3D modeling and risk scoring.'),
    ('p5.png','轮足复合下肢外骨骼','Hybrid wheeled–legged exoskeleton','用 SolidWorks 设计轮足切换机构并模拟运动。','Designed and simulated a wheeled–legged mechanism in SolidWorks.'),
]

def build(cn):
    def t(zh, en):
        return zh if cn else en
    lang = t('zh-CN','en')
    name = t('杜松骏','Songjun Du')
    alt = t('index.html','index-cn.html')
    sections = [('papers','期刊论文','Publications'),('work','研究项目','Projects'),('patents','知识产权','Patents & software'),('honors','荣誉奖励','Honors')]
    nav = ''.join(f'<a href="#{key}">{t(a,b)}</a>' for key,a,b in sections)
    def heading(i):
        key,a,b = sections[i]
        return f'<section id="{key}"><h2>{t(a,b)}</h2>'
    def row(date, title, note=''):
        return f'<div class="row"><span>{date}</span><div>{title}<small>{note}</small></div></div>\n'
    page = f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{name} · {t('Songjun Du | 学术主页','杜松骏 | Research')}</title>
<meta name="description" content="{t('杜松骏的论文与研究项目，涵盖脑机接口、混合现实和神经康复。','Research and publications by Songjun Du on brain–computer interfaces, mixed reality and neurorehabilitation.')}">
<link rel="alternate" hreflang="zh-CN" href="https://songjun113.github.io/index-cn.html">
<link rel="alternate" hreflang="en" href="https://songjun113.github.io/">
<link rel="icon" href="me.png">
<link rel="stylesheet" href="academic.css">
</head>
<body id="top">
<header><a class="brand" href="#top">Songjun Du<span>.</span></a><nav>{nav}</nav><a class="switch" href="{alt}" lang="{t('en','zh-CN')}">{t('English','中文')} ↗</a></header>
<main>
<aside><div class="identity">
<img class="portrait" src="me.png" width="128" height="128" alt="{t('猫咪头像','Cat avatar')}">
<h1>{name}</h1><div class="other">{t('Songjun Du','杜松骏')}</div>
<p>{t('浙江大学 · 生物医学工程','Zhejiang University<br>Biomedical Engineering')}<br>{t('导师：','Advisor: ')}<a href="https://person.zju.edu.cn/HaitengJiang">{t('江海腾','Haiteng Jiang')}</a></p>
<div class="links"><a href="mailto:dsjzzn@zju.edu.cn">dsjzzn@zju.edu.cn</a><br><a href="https://orcid.org/0009-0006-4632-263X">ORCID ↗</a>　<a href="https://github.com/Songjun113">GitHub ↗</a></div>
</div><div class="history"><b>{t('教育与经历','Background')}</b>
<p>{t('北京航空航天大学<br>生物医学工程学士','B.Eng. in Biomedical Engineering<br>Beihang University')}<small>2022 – 2026</small></p>
<p>{t('联影集团 DTL 实验室<br>大模型研发实习','Large Language Model R&D Intern<br>DTL Lab, United Imaging')}<small>2025.06 – 2025.08</small></p></div>
</aside>
<div class="content">
<div class="intro"><div class="kicker">{t('研究方向','Research interests')}</div>
<h2>{t('脑机接口、<wbr>混合现实<wbr>与神经康复','Brain–computer interfaces, mixed reality and neurorehabilitation')}</h2>
<p>{t('我关注如何从脑电信号中解码视觉信息，以及如何用混合现实和可穿戴传感器评估卒中后的运动功能。','I study how visual information can be decoded from EEG and how mixed reality and wearable sensors can help assess motor function after stroke.')}</p></div>
<article class="feature">
<a href="p1.png"><img src="p1.png" alt="{t('混合现实上肢运动任务示意图','Illustration of mixed reality upper limb tasks')}"></a>
<div><div class="kicker">{t('代表工作 · 第一作者','Featured work · First author')}</div>
<h3>{t('混合现实中的上肢运动评估','Assessing upper limb movement in mixed reality')}</h3>
<p>{t('虚拟手示范 7 项动作，传感器记录参与者的运动轨迹。10 名健康参与者完成了测试，并在一周后复测。','A virtual hand demonstrated seven tasks while sensors tracked movement. Ten healthy volunteers completed the study and returned one week later for retesting.')}</p>
<a href="https://doi.org/10.1016/j.medntd.2025.100408">{t('阅读论文','Read paper')} ↗</a></div></article>
{heading(0)}
"""
    for year,venue,doi,title,authors in papers:
        if cn and venue == 'Chinese Journal of Stroke':
            title = '基于IMU信号的人工智能上肢多关节运动状态识别系统构建——卒中后人工智能运动功能评估与检测系统建设前导研究'
            authors = '程相鑫，张烁，杜松骏，刘子阳，周宏宇，贾伟丽，李子孝，刘涛'
            venue = '中国卒中杂志'
        authors = authors.replace('Songjun Du','<strong>Songjun Du</strong>').replace('杜松骏','<strong>杜松骏</strong>')
        page += f'<article class="paper"><div class="venue">{year} · {venue}</div><h3><a href="https://doi.org/{doi}">{escape(title)} ↗</a></h3><div class="authors">{authors}</div></article>\n'
    page += f"</section><section><h2>{t('会议口头报告','Oral presentations')}</h2>"
    page += row('2025',t('基于混合现实的低认知负荷脑卒中患者上肢运动评估系统','A Mixed Reality-Based System for Upper Limb Motor Assessment in Stroke Patients with Reduced Cognitive Load'),t('杜松骏，董英，刘笑宇，樊瑜波 · 中国生物医学工程大会暨创新医疗峰会','Songjun Du, Ying Dong, Xiaoyu Liu, Yubo Fan · China Biomedical Engineering Conference & Medical Innovation Summit'))
    page += row('2025',t('基于混合现实的降低认知负荷的卒中患者上肢运动评估系统','An MR-Based Upper Limb Motor Assessment System for Stroke Patients with Reduced Cognitive Load'),t('杜松骏，董英，刘笑宇 · 智能康复与人机工程学术会议','Songjun Du, Ying Dong, Xiaoyu Liu · International Conference on Intelligent Rehabilitation and Human Ergonomics'))
    page += '</section>'+heading(1)
    for date,code,a,b,c,d in projects:
        page += row(date,t(a,b),f"{t(c,d)} · {code} · {t('已结题','Completed')}")
    page += f"<details><summary>{t('更多研究与原型','More research and prototypes')}</summary>"
    page += row('2024',t('模拟飞行中的脑电与认知负荷','EEG and cognitive load in simulated flight'),t('分析 18 名飞行员的脑电频带功率，比较多种认知负荷估计模型。','Analyzed EEG band power from 18 pilots and compared models for cognitive load estimation.'))
    for img,a,b,c,d in archive:
        page += f'<div class="demo"><a href="{img}"><img loading="lazy" src="{img}" alt="{t(a,b)}"></a><div>{t(a,b)}<small>{t(c,d)}</small></div></div>'
    page += '</details></section>'+heading(2)
    for date,code,a,b,c,d in ip:
        link = f'<a href="https://patents.google.com/patent/{code}/{t("zh","en")}">{code} ↗</a>' if code.startswith('CN') else code
        page += row(date,t(a,b),t(c,d)+' · '+link)
    page += '</section>'+heading(3)
    for date,a,b in awards:
        page += row(date,t(a,b))
    page += f"""<details><summary>{t('其他荣誉与校园经历','Other honors and campus activities')}</summary>
{row('2025',t('北航创新创业特等奖学金、社会实践一等奖学金','Beihang scholarships for innovation and entrepreneurship (grand prize) and social practice (first prize)'))}
{row('2024',t('第 34 届冯如杯主赛道二等奖、首都大学生暑期社会实践优秀团队（北航 × 金山办公）','Second Prize, 34th Fengru Cup · Outstanding Summer Practice Team, Beijing (Beihang × Kingsoft Office)'))}
{row('2022–25',t('北航跑酷协会社长、医工学院足球队主力、就业指导中心媒体助理','President of the Beihang Parkour Association, biomedical engineering football team player and media assistant at the Career Development Center'))}
</details></section></div></main>
<footer>© Songjun Du <a href="#top">{t('返回顶部','Back to top')} ↑</a></footer>
</body></html>"""
    (root / t('index-cn.html','index.html')).write_text(page+'\n', encoding='utf-8')

if __name__ == '__main__':
    build(True)
    build(False)
