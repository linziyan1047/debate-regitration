# -*- coding: utf-8 -*-
"""
生成"辩响校园·思辨青春"校园辩论活动策划案（Word）及辩题库（Excel）
"""

import os
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
import openpyxl
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill

BASE = r"c:\Users\Lenovo\Desktop\学生工作\迷因辩论社\外赛报名"

# ========================
# 辩题数据
# ========================
debate_topics = [
    {
        "topic": "人工智能的发展对人类利大于弊 / 弊大于利",
        "category": "科技与社会",
        "source": "辩论社出题",
        "balance_note": "正方强调效率提升、医疗突破；反方强调就业冲击、伦理风险",
    },
    {
        "topic": "大学生应该 / 不应该把兴趣作为职业选择的首要因素",
        "category": "人生选择",
        "source": "辩论社出题",
        "balance_note": "正方强调内驱力与长期发展；反方强调现实压力与市场需求",
    },
    {
        "topic": "社交媒体拉近了 / 疏远了人与人之间的距离",
        "category": "社交与人际",
        "source": "辩论社出题",
        "balance_note": "正方强调即时连接、打破地域；反方强调浅层社交、替代真实互动",
    },
    {
        "topic": "当代社会，学历比能力更重要 / 能力比学历更重要",
        "category": "教育与发展",
        "source": "辩论社出题",
        "balance_note": "正方强调学历的筛选信号功能；反方强调实际产出与终身学习",
    },
    {
        "topic": "碎片化阅读有利于 / 不利于知识积累",
        "category": "文化学习",
        "source": "辩论社出题",
        "balance_note": "正方强调效率与覆盖面；反方强调深度思考的缺失",
    },
    {
        "topic": "大学教育应该更注重通识教育 / 专业教育",
        "category": "教育改革",
        "source": "辩论社出题",
        "balance_note": "正方强调综合素养与跨学科；反方强调就业竞争力与专业深度",
    },
    {
        "topic": "内卷对大学生成长利大于弊 / 弊大于利",
        "category": "校园生活",
        "source": "辩论社出题",
        "balance_note": "正方强调竞争激励、提升标准；反方强调焦虑、身心健康损害",
    },
    {
        "topic": "短视频平台的兴起对青少年利大于弊 / 弊大于利",
        "category": "科技与社会",
        "source": "面向学生征集",
        "balance_note": "正方强调知识传播、表达窗口；反方强调成瘾性、注意力碎片化",
    },
    {
        "topic": "应该 / 不应该取消大学英语四六级与学位挂钩",
        "category": "教育改革",
        "source": "面向学生征集",
        "balance_note": "正方强调减轻负担、多元评价；反方强调统一标准、国际竞争力",
    },
    {
        "topic": "MBTI等性格测试让年轻人更认识自己 / 更局限自己",
        "category": "社会心理",
        "source": "面向学生征集",
        "balance_note": "正方强调自我认知启蒙；反方强调标签化、自我设限",
    },
    {
        "topic": "知识付费能 / 不能缓解当代人的焦虑",
        "category": "社会现象",
        "source": "面向学生征集",
        "balance_note": "正方强调系统学习、降低门槛；反方强调贩卖焦虑、碎片无用",
    },
    {
        "topic": "熬夜是当代年轻人的病 / 药",
        "category": "生活态度",
        "source": "面向学生征集",
        "balance_note": "正方强调健康损害、效率陷阱；反方强调自由时间、精神补偿",
    },
]

# ========================
# PART 1: Word 策划案
# ========================
doc = Document()

# -- 全局样式 --
style = doc.styles["Normal"]
font = style.font
font.name = "宋体"
font.size = Pt(12)
style.element.rPr.rFonts.set(qn("w:eastAsia"), "宋体")
style.paragraph_format.line_spacing = 1.5

# 标题样式
for i in range(1, 4):
    hs = doc.styles[f"Heading {i}"]
    hf = hs.font
    hf.name = "黑体"
    hs.element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")
    hf.color.rgb = RGBColor(0x1A, 0x3C, 0x6E)
    if i == 1:
        hf.size = Pt(22)
    elif i == 2:
        hf.size = Pt(16)
    else:
        hf.size = Pt(13)

# ---- 封面区域 ----
doc.add_paragraph()
title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run("""
╔══════════════════════════════╗
║                                            ║
║     🎤  辩响校园 · 思辨青春  🎤      ║
║                                            ║
║     2026年5月校园辩论活动           ║
║              策  划  案                    ║
║                                            ║
╚══════════════════════════════╝
""")
run.font.size = Pt(14)
run.font.name = "黑体"
run.element.rPr.rFonts.set(qn("w:eastAsia"), "黑体")

doc.add_paragraph()
info_lines = [
    "主办单位：迷因辩论社",
    "策划日期：2026年5月",
    "活动时间：2026年5月30日—31日",
    "活动地点：校内报告厅 / 阶梯教室（待定）",
]
for line in info_lines:
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(line)
    r.font.size = Pt(13)

doc.add_page_break()

# ---- 目录 ----
doc.add_heading("目  录", level=1)
toc_items = [
    "一、活动背景",
    "二、活动目的与意义",
    "三、活动主题",
    "四、活动对象",
    "五、活动时间与地点",
    "六、活动流程",
    "七、赛制说明（2v2 长赛制）",
    "八、胜负判定规则",
    "九、辩题征集方案",
    "十、辩题库（部分）",
    "十一、奖项设置",
    "十二、预算明细",
    "十三、应急预案",
    "十四、附件清单",
]
for item in toc_items:
    p = doc.add_paragraph(item)
    p.paragraph_format.space_after = Pt(6)

doc.add_page_break()

# ===== 正文内容 =====

# 一、活动背景
doc.add_heading("一、活动背景", level=1)
doc.add_paragraph(
    "辩论作为一种集思维训练、语言表达、逻辑推理于一体的综合性活动，"
    "在高校中一直拥有广泛的群众基础。2025—2026学年即将进入尾声，"
    "为丰富同学们的课余文化生活，营造勤于思考、敢于表达的校园氛围，"
    "迷因辩论社拟于2026年5月下旬举办一场面向全体在校生的校园辩论活动。"
)
doc.add_paragraph(
    "本次活动区别于传统的大型辩论赛，采用\"轻量级、高参与\"的设计理念："
    "一赛一组的2v2短平快模式，观众现场投票定胜负，"
    "最大程度降低参赛门槛、提升观赛体验，让更多\"想说但不敢说\"的同学站上辩论舞台。"
)

# 二、活动目的与意义
doc.add_heading("二、活动目的与意义", level=1)
objectives = [
    "搭建校园辩论平台，鼓励学生独立思考、理性表达，提升逻辑思维与口头表达能力；",
    "丰富校园文化生活，在紧张的期末备考前为同学们提供一次高质量的思维碰撞盛宴；",
    "降低辩论参与门槛，通过2v2轻量赛制和观众投票制，吸引更多\"辩论小白\"参与其中；",
    "通过辩题征集环节，激发学生对热点社会议题的关注与思考，拓宽视野。",
]
for i, obj in enumerate(objectives, 1):
    doc.add_paragraph(f"{i}. {obj}")

# 三、活动主题
doc.add_heading("三、活动主题", level=1)
doc.add_paragraph("主题：「辩响校园 · 思辨青春」")
doc.add_paragraph("副标题：——2026年校园辩论公开赛")
doc.add_paragraph(
    "口号：\"你说的每一句话，都值得被听见。\""
)

# 四、活动对象
doc.add_heading("四、活动对象", level=1)
doc.add_paragraph("本校全体在校学生（含本科生、研究生），不限年级、不限专业。")
doc.add_paragraph("预计招募参赛队伍：16—24组（32—48人）。")

# 五、活动时间与地点
doc.add_heading("五、活动时间与地点", level=1)

doc.add_heading("5.1 时间安排", level=2)
time_table = doc.add_table(rows=7, cols=3, style="Light Grid Accent 1")
time_table.alignment = WD_TABLE_ALIGNMENT.CENTER
headers = ["阶段", "日期", "内容"]
for i, h in enumerate(headers):
    cell = time_table.rows[0].cells[i]
    cell.text = h
    for p in cell.paragraphs:
        for r in p.runs:
            r.font.bold = True
            r.font.size = Pt(11)

data = [
    ["宣传期", "5月18日—5月21日", "线上推文+线下海报+班级群转发"],
    ["报名期", "5月18日—5月23日", "线上扫码报名（2人一组）"],
    ["辩题征集", "5月18日—5月23日", "同步征集学生辩题"],
    ["对阵抽签", "5月25日", "线上直播抽签+公布辩题"],
    ["比赛日", "5月30日（周六）", "上午场+下午场，各8—12组"],
    ["比赛日", "5月31日（周日）", "上午场+下午场（含颁奖）"],
]
for r, row_data in enumerate(data, 1):
    for c, val in enumerate(row_data):
        time_table.rows[r].cells[c].text = val

doc.add_paragraph()
doc.add_heading("5.2 地点", level=2)
doc.add_paragraph("校内报告厅 / 大型阶梯教室（具体地点待审批后确定）。")

# 六、活动流程
doc.add_heading("六、活动流程", level=1)

doc.add_heading("6.1 宣传与报名阶段（5月18日—5月23日）", level=2)
promo = [
    "线上宣传：通过辩论社公众号、校园墙、各年级群发布活动推文与海报；",
    "线下宣传：在食堂门口、教学楼大厅设置宣传展板与扫码报名点（5月19—20日中午）；",
    "报名方式：填写在线报名表（每组2人，可自行组队或由社团随机匹配）；",
    "辩题征集：报名表中设置\"辩题投稿\"栏，面向全体学生征集辩题创意，优秀辩题一经采纳，投稿者可获精美礼品。",
]
for item in promo:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("6.2 备赛阶段（5月25日—5月29日）", level=2)
prep = [
    "5月25日晚：线上直播抽签，确定各组对阵及辩题，全程公开透明；",
    "5月25—29日：参赛队伍自行备赛，辩论社提供线上备赛指导（可选）；",
    "辩题库由\"辩论社出题（约50%）+ 学生征集精选（约50%）\"组成，抽签时随机从题库中抽取。",
]
for item in prep:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("6.3 比赛阶段（5月30日—5月31日）", level=2)
doc.add_paragraph("每个比赛日安排如下：")

schedule = doc.add_table(rows=5, cols=4, style="Light Grid Accent 1")
schedule.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, h in enumerate(["时段", "时间", "内容", "备注"]):
    schedule.rows[0].cells[i].text = h
    for p in schedule.rows[0].cells[i].paragraphs:
        for r in p.runs:
            r.font.bold = True

sdata = [
    ["上午场", "09:00—12:00", "4—6场比赛", "每场约40分钟"],
    ["午休", "12:00—14:00", "休息", ""],
    ["下午场", "14:00—17:30", "4—6场比赛", "每场约40分钟"],
    ["颁奖", "17:30—18:00", "公布结果+颁奖", "5月31日下午"],
]
for r, row_data in enumerate(sdata, 1):
    for c, val in enumerate(row_data):
        schedule.rows[r].cells[c].text = val

# 七、赛制说明
doc.add_heading("七、赛制说明（2v2 长赛制）", level=1)

doc.add_paragraph(
    "本次比赛采用改良版2v2长赛制，在保留经典2v2框架的基础上适当延长各环节发言时间，"
    "给予辩手充分的论证与交锋空间。每场比赛总时长约40分钟。"
)

doc.add_heading("7.1 队伍构成", level=2)
doc.add_paragraph("每队2人，分为正方一辩、正方二辩 / 反方一辩、反方二辩。")

doc.add_heading("7.2 比赛环节", level=2)

rounds = doc.add_table(rows=10, cols=4, style="Light Grid Accent 1")
rounds.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, h in enumerate(["环节", "发言人", "时长", "说明"]):
    rounds.rows[0].cells[i].text = h
    for p in rounds.rows[0].cells[i].paragraphs:
        for r in p.runs:
            r.font.bold = True

rdata = [
    ["立论陈词", "正方一辩", "4分钟", "系统阐述正方观点与论证框架"],
    ["立论陈词", "反方一辩", "4分钟", "系统阐述反方观点与论证框架"],
    ["攻辩", "正方二辩 → 反方一辩", "3分钟", "一对一质询，被质询方不可反问"],
    ["攻辩", "反方二辩 → 正方一辩", "3分钟", "一对一质询，被质询方不可反问"],
    ["自由辩论", "双方交替发言", "各4分钟", "正方先发言，双方交替进行，单次发言不超过1分钟"],
    ["总结陈词", "反方二辩", "4分钟", "梳理全场交锋，总结反方核心论点"],
    ["总结陈词", "正方二辩", "4分钟", "梳理全场交锋，总结正方核心论点"],
    ["观众提问", "观众 → 双方辩手", "5分钟", "现场观众向双方提问（不计入胜负）"],
    ["投票与点评", "—", "5分钟", "观众投票 + 评委简短点评"],
]
for r, row_data in enumerate(rdata, 1):
    for c, val in enumerate(row_data):
        rounds.rows[r].cells[c].text = val

doc.add_paragraph()
doc.add_heading("7.3 赛制特点", level=2)
features = [
    "长赛制：各环节发言时间较常规2v2延长1—2分钟，保障论证深度；",
    "单轮淘汰：每组仅比一轮，无需晋级压力，聚焦于本场比赛的精彩表现；",
    "观众投票制：以观众现场投票决定胜负（详见第八部分），增强互动性与参与感。",
]
for f in features:
    doc.add_paragraph(f, style="List Bullet")

# 八、胜负判定规则
doc.add_heading("八、胜负判定规则", level=1)
doc.add_paragraph(
    "每场比赛结束后，由现场观众进行投票，票数多的一方获胜。具体规则如下："
)
rules = [
    "每位入场观众在签到时领取投票卡一张，每场比赛限投一票；",
    "比赛结束后，观众通过举牌/扫码等方式进行现场投票（二选一：支持正方/支持反方）；"
    "投票时间1分钟，由工作人员现场计票并公示；",
    "得票多者为本场比赛胜方，若票数相同，由评委（辩论社骨干3人）合议裁定；",
    "评委同时对各场比赛进行评分（满分100分），用于评选\"最佳辩手\"等个人奖项。",
]
for i, rule in enumerate(rules, 1):
    doc.add_paragraph(f"{i}. {rule}")

# 九、辩题征集方案
doc.add_heading("九、辩题征集方案", level=1)

doc.add_heading("9.1 征集方式", level=2)
collection = [
    "线上征集：在报名表中设置「辩题投稿」栏，每位报名者可提交1—2个辩题建议；",
    "线下征集：在宣传摊位设置\"辩题征集箱\"，路过的同学均可投稿；",
    "社团内部出题：辩论社骨干成员根据经验拟定高质量辩题，确保辩题库的专业性与平衡性。",
]
for item in collection:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("9.2 选题标准", level=2)
criteria = [
    "平衡性：辩题正反双方均有充分的论证空间，无明显倾向性；",
    "可辩性：存在明确的争议焦点，双方均有话可说、有理可论；",
    "贴近性：贴近大学生活与社会热点，让辩手与观众均有代入感；",
    "安全合规：符合社会主义核心价值观，不涉及敏感议题。",
]
for item in criteria:
    doc.add_paragraph(item, style="List Bullet")

doc.add_heading("9.3 辩题使用流程", level=2)
doc.add_paragraph(
    "征集截止后，辩论社骨干对所有投稿辩题进行筛选，择优纳入辩题库。"
    "最终辩题库由\"社团出题 + 征集精选\"共同构成。"
    "5月25日抽签直播中，由工作人员从题库中随机抽取各场比赛的辩题与持方，全程公开透明。"
)

# 十、辩题库
doc.add_heading("十、辩题库（拟）", level=1)
doc.add_paragraph(
    "以下为拟定的辩题库，实际使用题库将在此基础上结合学生投稿扩充至20题左右："
)

for i, t in enumerate(debate_topics, 1):
    p = doc.add_paragraph()
    r = p.add_run(f"{i}. {t['topic']}")
    r.font.bold = True
    r.font.size = Pt(12)
    doc.add_paragraph(f"   类别：{t['category']}　|　来源：{t['source']}")
    doc.add_paragraph(f"   平衡性说明：{t['balance_note']}")
    doc.add_paragraph()

# 十一、奖项设置
doc.add_heading("十一、奖项设置", level=1)

awards_table = doc.add_table(rows=7, cols=3, style="Light Grid Accent 1")
awards_table.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, h in enumerate(["奖项", "数量", "奖品"]):
    awards_table.rows[0].cells[i].text = h
    for p in awards_table.rows[0].cells[i].paragraphs:
        for r in p.runs:
            r.font.bold = True

awards = [
    ["冠军组", "1组", "奖杯 + 证书 + 价值200元奖品"],
    ["亚军组", "1组", "奖杯 + 证书 + 价值150元奖品"],
    ["季军组（2组并列）", "2组", "证书 + 价值100元奖品"],
    ["最佳辩手", "2名", "证书 + 精美礼品"],
    ["最佳风采奖", "2名", "证书 + 纪念品"],
    ["优秀辩题投稿奖", "3—5名", "辩论社定制文创礼品"],
]
for r, row_data in enumerate(awards, 1):
    for c, val in enumerate(row_data):
        awards_table.rows[r].cells[c].text = val

# 十二、预算明细
doc.add_heading("十二、预算明细", level=1)

budget = doc.add_table(rows=9, cols=4, style="Light Grid Accent 1")
budget.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, h in enumerate(["项目", "明细", "预估金额（元）", "备注"]):
    budget.rows[0].cells[i].text = h
    for p in budget.rows[0].cells[i].paragraphs:
        for r in p.runs:
            r.font.bold = True

bdata = [
    ["宣传物料", "海报、展板、横幅、传单", "300", "设计+印刷"],
    ["投票物料", "投票卡、计分板、扫码系统", "150", ""],
    ["奖品费用", "奖杯、证书、礼品", "1200", "含定制文创"],
    ["场地布置", "背景板、桌布、计时器", "200", ""],
    ["茶歇饮品", "比赛日饮用水、茶歇", "200", "两天"],
    ["应急机动", "不可预见支出", "150", ""],
    ["合  计", "", "2200", ""],
    ["", "（具体金额以实际审批为准）", "", ""],
]
for r, row_data in enumerate(bdata, 1):
    for c, val in enumerate(row_data):
        budget.rows[r].cells[c].text = val

# 十三、应急预案
doc.add_heading("十三、应急预案", level=1)
emergency = [
    "参赛队伍不足：若报名队伍少于12组，适当延长宣传期1—2天，或调整为单日活动；",
    "参赛队伍过多：若报名队伍超过24组，采用\"先到先得\"原则，后续报名队伍进入候补名单；",
    "场地冲突：提前预定2个备选场地，若主场地无法使用，及时启用备选方案；",
    "设备故障：准备备用计时器（手机App）、备用麦克风（至少2支）；",
    "突发天气/疫情等不可抗力：活动延期举办，具体日期另行通知，已报名队伍资格保留；",
    "投票争议：如出现计票争议，由评委（辩论社骨干3人）合议裁决，结果立即公示。",
]
for item in emergency:
    doc.add_paragraph(item, style="List Bullet")

# 十四、附件
doc.add_heading("十四、附件清单", level=1)
attachments = [
    "附件一：2v2长赛制详细规则说明",
    "附件二：辩题库完整版（见配套Excel文件）",
    "附件三：在线报名表模板",
    "附件四：投票卡设计稿",
    "附件五：评分表模板",
]
for item in attachments:
    doc.add_paragraph(item, style="List Bullet")

# 落款
doc.add_paragraph()
doc.add_paragraph()
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p.add_run("迷因辩论社").font.bold = True
p2 = doc.add_paragraph()
p2.alignment = WD_ALIGN_PARAGRAPH.RIGHT
p2.add_run("2026年5月15日")

# 保存 Word
word_path = os.path.join(BASE, "辩响校园·思辨青春——2026年5月校园辩论活动策划案.docx")
doc.save(word_path)
print(f"✅ Word 策划案已保存：{word_path}")

# ========================
# PART 2: Excel 辩题库
# ========================
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "辩题库"

# 样式
header_font = Font(name="微软雅黑", size=12, bold=True, color="FFFFFF")
header_fill = PatternFill(start_color="1A3C6E", end_color="1A3C6E", fill_type="solid")
header_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
cell_font = Font(name="微软雅黑", size=11)
cell_alignment = Alignment(horizontal="left", vertical="center", wrap_text=True)
center_alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
thin_border = Border(
    left=Side(style="thin"),
    right=Side(style="thin"),
    top=Side(style="thin"),
    bottom=Side(style="thin"),
)

# 列宽
ws.column_dimensions["A"].width = 6
ws.column_dimensions["B"].width = 50
ws.column_dimensions["C"].width = 16
ws.column_dimensions["D"].width = 16
ws.column_dimensions["E"].width = 55

# 标题行
ws.merge_cells("A1:E1")
title_cell = ws["A1"]
title_cell.value = "「辩响校园 · 思辨青春」辩题库"
title_cell.font = Font(name="微软雅黑", size=16, bold=True, color="1A3C6E")
title_cell.alignment = Alignment(horizontal="center", vertical="center")
ws.row_dimensions[1].height = 40

# 副标题
ws.merge_cells("A2:E2")
sub_cell = ws["A2"]
sub_cell.value = "2026年5月校园辩论活动 | 迷因辩论社 | 更新日期：2026年5月15日"
sub_cell.font = Font(name="微软雅黑", size=10, color="888888")
sub_cell.alignment = Alignment(horizontal="center", vertical="center")
ws.row_dimensions[2].height = 25

# 表头
headers = ["序号", "辩题", "类别", "来源", "平衡性说明"]
for col, h in enumerate(headers, 1):
    cell = ws.cell(row=4, column=col, value=h)
    cell.font = header_font
    cell.fill = header_fill
    cell.alignment = header_alignment
    cell.border = thin_border
ws.row_dimensions[4].height = 30

# 数据
# 交替行颜色
even_fill = PatternFill(start_color="E8EDF5", end_color="E8EDF5", fill_type="solid")

for i, t in enumerate(debate_topics):
    row = 5 + i
    ws.row_dimensions[row].height = 30
    values = [i + 1, t["topic"], t["category"], t["source"], t["balance_note"]]
    for col, val in enumerate(values, 1):
        cell = ws.cell(row=row, column=col, value=val)
        cell.font = cell_font
        cell.border = thin_border
        if col in (1, 3, 4):
            cell.alignment = center_alignment
        else:
            cell.alignment = cell_alignment
        if i % 2 == 1:
            cell.fill = even_fill

# 底部统计
last_data_row = 4 + len(debate_topics)
stat_row = last_data_row + 2
ws.merge_cells(f"A{stat_row}:E{stat_row}")
stat_cell = ws.cell(row=stat_row, column=1)
stat_cell.value = (
    f"共 {len(debate_topics)} 道辩题 | "
    f"辩论社出题：{sum(1 for t in debate_topics if '辩论社出题' in t['source'])} 道 | "
    f"学生征集：{sum(1 for t in debate_topics if '征集' in t['source'])} 道"
)
stat_cell.font = Font(name="微软雅黑", size=10, italic=True, color="666666")
stat_cell.alignment = Alignment(horizontal="center", vertical="center")

# 冻结窗格
ws.freeze_panes = "A5"

# 自动筛选
ws.auto_filter.ref = f"A4:E{last_data_row}"

# 保存 Excel
excel_path = os.path.join(BASE, "辩题库——2026年5月校园辩论活动.xlsx")
wb.save(excel_path)
print(f"✅ Excel 辩题库已保存：{excel_path}")

print("\n🎉 全部文件生成完毕！")
