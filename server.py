# -*- coding: utf-8 -*-
"""
「辩响校园 · 思辨青春」校园辩论公开赛 — 报名问卷服务器

启动方式：
    python server.py

然后浏览器访问：http://localhost:5000

所有报名数据保存在 registrations.json 中。
访问 http://localhost:5000/admin 可查看所有报名数据。
"""

import json
import os
from datetime import datetime
from flask import Flask, request, jsonify, send_from_directory, render_template_string

app = Flask(__name__, static_folder=".", static_url_path="")

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "registrations.json")
FORM_FILE = "registration_form.html"

# 报名截止日期（北京时间）
DEADLINE = datetime(2026, 5, 25, 17, 0, 0)

# ========================
# 数据读写
# ========================
def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_data(data_list):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data_list, f, ensure_ascii=False, indent=2)


# ========================
# 路由
# ========================

@app.route("/")
def index():
    """返回报名表单页面"""
    return send_from_directory(".", FORM_FILE)


@app.route("/api/submit", methods=["POST"])
def submit():
    """接收报名提交"""
    # ---- 截止日期校验 ----
    if datetime.now() > DEADLINE:
        return jsonify({"success": False, "message": "报名已截止（截止时间：2026年5月25日17:00）"}), 400

    try:
        data = request.get_json(force=True)
    except Exception:
        return jsonify({"success": False, "message": "请求数据格式错误"}), 400

    # ---- 基本校验 ----
    # 校验队员信息
    m1 = data.get("member1", {})
    m2 = data.get("member2", {})
    if not m1.get("name") or not m1.get("studentId"):
        return jsonify({"success": False, "message": "队员一信息不完整"}), 400
    if not m2.get("name") or not m2.get("studentId"):
        return jsonify({"success": False, "message": "队员二信息不完整"}), 400
    if m1["studentId"] == m2["studentId"]:
        return jsonify({"success": False, "message": "两名队员学号不能相同"}), 400

    # 校验意向辩题 >= 3
    prefer = data.get("preferTopics", [])
    if len(prefer) < 3:
        return jsonify({"success": False, "message": "意向辩题至少选3个"}), 400

    # 校验时间
    time_slots = data.get("timeSlots", [])
    if len(time_slots) == 0:
        return jsonify({"success": False, "message": "请至少选择一个有空时间段"}), 400

    # ---- 查重：学号不能重复报名 ----
    existing = load_data()
    all_ids = set()
    for rec in existing:
        all_ids.add(rec["member1"]["studentId"])
        all_ids.add(rec["member2"]["studentId"])
    if m1["studentId"] in all_ids:
        return jsonify({"success": False, "message": f"学号 {m1['studentId']}（{m1['name']}）已报名，请勿重复提交"}), 400
    if m2["studentId"] in all_ids:
        return jsonify({"success": False, "message": f"学号 {m2['studentId']}（{m2['name']}）已报名，请勿重复提交"}), 400

    # ---- 记录提交时间（用于辩题调剂优先级判断） ----
    record = {
        "id": len(existing) + 1,
        "submitTime": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "member1": {
            "name": m1["name"].strip(),
            "studentId": m1["studentId"].strip(),
        },
        "member2": {
            "name": m2["name"].strip(),
            "studentId": m2["studentId"].strip(),
        },
        "preferTopics": prefer,
        "avoidTopics": data.get("avoidTopics", []),
        "timeSlots": time_slots,
    }

    existing.append(record)
    save_data(existing)

    print(f"[✓] 新报名 #{record['id']}: {m1['name']} & {m2['name']} — {datetime.now().strftime('%H:%M:%S')}")

    return jsonify({"success": True, "message": "报名成功！", "id": record["id"]})


# ========================
# 管理页面：查看所有报名
# ========================
ADMIN_TEMPLATE = r"""
<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>报名数据管理 — 辩响校园</title>
<style>
    :root {
        --primary: #1A3C6E;
        --bg: #f0f4f8;
        --card-bg: #fff;
        --text: #2c3e50;
        --border: #dce3ea;
        --accent: #E8A838;
    }
    * { margin:0; padding:0; box-sizing:border-box; }
    body { font-family: "PingFang SC","Microsoft YaHei",sans-serif; background:var(--bg); color:var(--text); }
    .header {
        background: linear-gradient(135deg, #1A3C6E, #2B5EA7);
        color: #fff; padding: 28px 32px; text-align: center;
    }
    .header h1 { font-size: 1.6em; letter-spacing: 2px; }
    .header p { opacity: 0.85; margin-top: 6px; }
    .container { max-width:1100px; margin:0 auto; padding:24px 20px; }
    .toolbar {
        display: flex; gap:12px; align-items:center; flex-wrap:wrap;
        margin-bottom: 20px; justify-content: space-between;
    }
    .btn {
        padding: 10px 20px; border:none; border-radius:6px; cursor:pointer;
        font-size:0.9em; font-weight:600; transition:all .15s;
    }
    .btn-primary { background:var(--primary); color:#fff; }
    .btn-primary:hover { background:#2B5EA7; }
    .btn-outline { background:#fff; border:2px solid var(--border); color:var(--text); }
    .btn-outline:hover { background:#f0f2f5; }
    .btn-danger { background:#e74c3c; color:#fff; }
    .btn-danger:hover { background:#c0392b; }
    .stats { display:flex; gap:16px; flex-wrap:wrap; margin-bottom:20px; }
    .stat-card {
        background:var(--card-bg); border-radius:10px; padding:18px 22px;
        box-shadow:0 2px 12px rgba(0,0,0,0.06); min-width:120px; text-align:center;
    }
    .stat-card .num { font-size:2em; font-weight:700; color:var(--primary); }
    .stat-card .label { font-size:0.85em; color:#7f8c8d; margin-top:4px; }
    table {
        width:100%; border-collapse:collapse; background:var(--card-bg);
        border-radius:10px; overflow:hidden; box-shadow:0 2px 12px rgba(0,0,0,0.06);
    }
    th, td { padding:12px 14px; text-align:left; border-bottom:1px solid var(--border); font-size:0.9em; }
    th { background:#f8fafc; color:var(--primary); font-weight:700; position:sticky; top:0; }
    tr:hover { background:#f8fbff; }
    .topic-tag {
        display:inline-block; background:#e8f0fe; color:#1A3C6E;
        padding:3px 8px; border-radius:4px; font-size:0.8em; margin:2px 2px;
    }
    .avoid-tag {
        display:inline-block; background:#fde8e8; color:#c0392b;
        padding:3px 8px; border-radius:4px; font-size:0.8em; margin:2px 2px;
    }
    .time-tag {
        display:inline-block; background:#e8f8e8; color:#27ae60;
        padding:3px 8px; border-radius:4px; font-size:0.8em; margin:2px 2px;
    }
    .badge {
        display:inline-block; padding:2px 8px; border-radius:10px;
        font-size:0.75em; font-weight:600;
    }
    .badge-order { background:#fff9e6; color:#b8860b; }
    .empty { text-align:center; padding:60px; color:#999; }
    .footer { text-align:center; padding:24px; color:#999; font-size:0.85em; }
</style>
</head>
<body>

<div class="header">
    <h1>📊 报名数据管理</h1>
    <p>「辩响校园 · 思辨青春」2026年5月校园辩论公开赛</p>
</div>

<div class="container">
    <!-- 分享区域 -->
    <div style="background:linear-gradient(135deg,#e8f0fe,#f0e6ff);border-radius:12px;padding:20px 24px;margin-bottom:20px;display:flex;align-items:center;gap:20px;flex-wrap:wrap;">
        <div style="flex-shrink:0;">
            <img id="qrcodeImg" src="" alt="报名二维码" style="width:140px;height:140px;border-radius:8px;border:3px solid #fff;box-shadow:0 2px 8px rgba(0,0,0,0.1);">
        </div>
        <div style="flex:1;min-width:200px;">
            <h3 style="margin:0 0 8px;color:#1A3C6E;">📱 手机扫码报名</h3>
            <p style="margin:0 0 4px;color:#555;font-size:0.9em;">公网链接（无需同一WiFi，用流量也能打开）：</p>
            <code id="publicUrlDisplay" style="background:#fff;padding:6px 12px;border-radius:6px;word-break:break-all;font-size:0.85em;display:block;">检测中...</code>
            <p style="margin:8px 0 0;font-size:0.8em;color:#888;">⚠️ 此电脑不要关机，否则链接失效 | 截止：5月25日17:00</p>
        </div>
    </div>

    <div class="stats">
        <div class="stat-card">
            <div class="num">{{ total }}</div>
            <div class="label">报名队伍数</div>
        </div>
        <div class="stat-card">
            <div class="num">{{ total * 2 }}</div>
            <div class="label">参赛总人数</div>
        </div>
        <div class="stat-card">
            <div class="num">{{ topic_stats|length }}</div>
            <div class="label">被选择辩题数</div>
        </div>
    </div>

    <div class="toolbar">
        <div>
            <a href="/" class="btn btn-outline">📝 返回报名页</a>
            <button class="btn btn-primary" onclick="location.reload()">🔄 刷新数据</button>
        </div>
        <div>
            <button class="btn btn-outline" onclick="exportCSV()">📥 导出CSV</button>
            <button class="btn btn-danger" onclick="clearData()">🗑 清空数据</button>
        </div>
    </div>

    {% if registrations %}
    <div style="overflow-x:auto;">
    <table>
        <thead>
            <tr>
                <th>#</th>
                <th>提交时间</th>
                <th>队员一</th>
                <th>学号1</th>
                <th>队员二</th>
                <th>学号2</th>
                <th>意向辩题</th>
                <th>避雷辩题</th>
                <th>有空时间</th>
            </tr>
        </thead>
        <tbody>
            {% for r in registrations %}
            <tr>
                <td><span class="badge badge-order">{{ r.id }}</span></td>
                <td>{{ r.submitTime }}</td>
                <td><strong>{{ r.member1.name }}</strong></td>
                <td>{{ r.member1.studentId }}</td>
                <td><strong>{{ r.member2.name }}</strong></td>
                <td>{{ r.member2.studentId }}</td>
                <td>
                    {% for t in r.preferTopics %}
                    <span class="topic-tag">{{ t.id }} {{ t.topic[:20] }}...</span>
                    {% endfor %}
                </td>
                <td>
                    {% for t in r.avoidTopics %}
                    <span class="avoid-tag">{{ t.id }}</span>
                    {% endfor %}
                    {% if not r.avoidTopics %}<span style="color:#999;">—</span>{% endif %}
                </td>
                <td>
                    {% for ts in r.timeSlots %}
                    <span class="time-tag">{{ ts }}</span>
                    {% endfor %}
                </td>
            </tr>
            {% endfor %}
        </tbody>
    </table>
    </div>
    {% else %}
    <div class="empty">
        <p style="font-size:3em;">📭</p>
        <p>暂无报名数据</p>
    </div>
    {% endif %}
</div>

<div class="footer">
    🏛 迷因辩论社 · 报名数据实时更新
</div>

<script>
// 检测公网URL并生成二维码
(async function() {
    const urlDisplay = document.getElementById('publicUrlDisplay');
    const qrImg = document.getElementById('qrcodeImg');

    // 检测当前访问URL：如果是bore.pub说明是公网访问
    const hostname = window.location.hostname;
    const currentUrl = window.location.origin;

    if (hostname.includes('bore.pub') || hostname.includes('ngrok') || hostname.includes('loca.lt')) {
        // 已经是公网URL
        urlDisplay.textContent = currentUrl;
        qrImg.src = 'https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=' + encodeURIComponent(currentUrl);
    } else {
        // 本地访问，尝试从API获取公网URL
        try {
            // 这里需要后端提供公网URL，先显示本地地址
            urlDisplay.textContent = currentUrl + ' （本地访问）';
            urlDisplay.style.color = '#888';
            qrImg.src = 'https://api.qrserver.com/v1/create-qr-code/?size=200x200&data=' + encodeURIComponent(currentUrl);
        } catch(e) {
            urlDisplay.textContent = '请通过公网链接访问';
        }
    }
})();

// 导出CSV
function exportCSV() {
    const rows = [['序号','提交时间','队员一','学号1','队员二','学号2','意向辩题','避雷辩题','有空时间']];
    const rawData = {{ registrations_json|safe }};
    rawData.forEach(r => {
        rows.push([
            r.id,
            r.submitTime,
            r.member1.name,
            r.member1.studentId,
            r.member2.name,
            r.member2.studentId,
            r.preferTopics.map(t => t.id + ' ' + t.topic).join('; '),
            r.avoidTopics.map(t => t.id + ' ' + t.topic).join('; ') || '无',
            r.timeSlots.join('; '),
        ]);
    });
    const csv = rows.map(row => row.map(c => '"' + String(c).replace(/"/g,'""') + '"').join(',')).join('\n');
    const blob = new Blob(['\uFEFF' + csv], {type:'text/csv;charset=utf-8'});
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = '辩论赛报名数据_' + new Date().toISOString().slice(0,10) + '.csv';
    a.click();
    URL.revokeObjectURL(url);
}

// 清空数据
function clearData() {
    if (confirm('⚠️ 确定要清空所有报名数据吗？\n\n此操作不可恢复！建议先导出CSV备份。')) {
        if (confirm('再次确认：真的要删除全部报名记录吗？')) {
            fetch('/api/clear', {method:'POST'})
                .then(r => r.json())
                .then(d => { alert(d.message); location.reload(); })
                .catch(e => alert('操作失败: ' + e));
        }
    }
}
</script>

</body>
</html>
"""


@app.route("/admin")
def admin():
    """管理页面"""
    registrations = load_data()

    # 统计每个辩题被选为意向的次数
    topic_stats = {}
    for rec in registrations:
        for t in rec.get("preferTopics", []):
            tid = t.get("id", "?")
            topic_stats[tid] = topic_stats.get(tid, 0) + 1
    topic_stats = sorted(topic_stats.items(), key=lambda x: -x[1])

    return render_template_string(
        ADMIN_TEMPLATE,
        registrations=registrations,
        total=len(registrations),
        topic_stats=topic_stats,
        registrations_json=json.dumps(registrations, ensure_ascii=False),
    )


@app.route("/api/deadline")
def api_deadline():
    """返回截止日期信息"""
    now = datetime.now()
    remaining = DEADLINE - now
    return jsonify({
        "deadline": DEADLINE.strftime("%Y-%m-%d %H:%M:%S"),
        "passed": now > DEADLINE,
        "remaining_seconds": max(0, int(remaining.total_seconds())),
    })


@app.route("/api/registrations")
def api_registrations():
    """JSON API：获取所有报名数据"""
    return jsonify(load_data())


@app.route("/api/clear", methods=["POST"])
def api_clear():
    """清空报名数据（谨慎使用）"""
    save_data([])
    print("[!] 所有报名数据已清空")
    return jsonify({"success": True, "message": "所有报名数据已清空"})


# ========================
# 启动
# ========================
if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=None, help="服务器端口")
    args = parser.parse_args()

    # 优先使用命令行参数，其次环境变量 $PORT（云平台），最后默认5000
    port = args.port or int(os.environ.get("PORT", 5000))
    debug = os.environ.get("RENDER") is None  # 云平台上关闭debug模式

    print("=" * 56)
    print("  🎤  辩响校园 · 思辨青春  —  报名问卷服务器")
    print("=" * 56)
    print()
    print(f"  📝 报名表单：http://0.0.0.0:{port}")
    print(f"  📊 管理页面：http://0.0.0.0:{port}/admin")
    print(f"  💾 数据文件：{DATA_FILE}")
    print()
    print("  按 Ctrl+C 停止服务器")
    print("=" * 56)
    app.run(host="0.0.0.0", port=port, debug=debug)
