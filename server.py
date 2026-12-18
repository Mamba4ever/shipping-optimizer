#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
跨境物流智能比价与决策系统 v10.0 - 云端协作、Excel确定性解析与报价存档服务器
支持：
1. 静态网页服务 (index.html, JS, CSS, 图片)
2. 云端全员实时同步 API (/api/data, /api/save, /api/status)
3. 标准 Excel 导出与零幻觉确定性导入 API (/api/export-excel, /api/export-excel-template, /api/import-excel)
4. 客户英文报价历史存档与配置 (/api/quotes, /api/quotes/save, /api/config)
5. Google Sheets Webhook 代理同步 (/api/sync-gsheet)
"""
import base64
import gzip
import http.server
import io
import json
import os
import re
import secrets
import shutil
import string
import socketserver
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser

PORT = int(os.environ.get("PORT", 8088))
DIRECTORY = os.path.dirname(os.path.abspath(__file__))
DATA_FILE = os.path.join(DIRECTORY, "initial_data.json")
QUOTES_FILE = os.path.join(DIRECTORY, "quotes_history.json")
CONFIG_FILE = os.path.join(DIRECTORY, "app_config.json")
CLIENTS_FILE = os.path.join(DIRECTORY, "clients.json")
CLIENTS_ACCESS_FILE = os.path.join(DIRECTORY, "clients_access.txt")


def _load_clients_password():
    env_pw = (os.environ.get("CLIENTS_PASSWORD") or "").strip()
    if env_pw:
        return env_pw
    try:
        if os.path.exists(CLIENTS_ACCESS_FILE):
            with open(CLIENTS_ACCESS_FILE, "r", encoding="utf-8") as f:
                saved = f.read().strip()
            if saved:
                return saved
    except Exception:
        pass
    pw = "".join(secrets.choice(string.ascii_letters + string.digits) for _ in range(10))
    try:
        with open(CLIENTS_ACCESS_FILE, "w", encoding="utf-8") as f:
            f.write(pw)
    except Exception:
        pass
    return pw


CLIENTS_PASSWORD = _load_clients_password()

ATTR_CN_TO_ID = {
    "普货": "general",
    "普通": "general",
    "general": "general",
    "带电": "battery",
    "含电": "battery",
    "battery": "battery",
    "敏感品": "sensitive",
    "敏感": "sensitive",
    "敏感货": "sensitive",
    "特敏": "sensitive",
    "微敏感": "sensitive",
    "sensitive": "sensitive",
    "special_sensitive": "special_sensitive",
    "化妆品": "cosmetics",
    "膏体": "cosmetics",
    "液体": "cosmetics",
    "cosmetics": "cosmetics",
    "服装类": "clothing",
    "服装": "clothing",
    "纺织品": "clothing",
    "clothing": "clothing",
    "apparel": "clothing",
    "仿牌": "imitation",
    "imitation": "imitation",
}

ATTR_ID_TO_CN = {
    "general": "普货",
    "battery": "带电",
    "sensitive": "敏感品",
    "special_sensitive": "特敏(敏感)",
    "cosmetics": "化妆品",
    "clothing": "服装类",
    "apparel": "服装类",
    "imitation": "仿牌",
}

EXCEL_HEADERS = [
    "货代公司",
    "线路名称",
    "渠道代码",
    "国家代码",
    "走货属性",
    "覆盖范围",
    "欧盟包税(Y/N)",
    "计抛系数",
    "参考时效",
    "尺寸限制",
    "最小重(KG)",
    "最大重(KG)",
    "公斤单价(RMB)",
    "操作费(RMB)",
    "最低计费重(KG)",
    "是否启用(Y/N)",
    "主力常用(Y/N)",
    "更新日期",
    "备注",
]


def _normalize_carrier(c):
    if not c:
        return ""
    s = str(c).strip()
    low = s.lower()
    if "云途" in s or "yunexpress" in low or "ytu" in low:
        return "云途物流"
    if "万邦" in s or "wanb" in low:
        return "万邦速达"
    if "急速" in s or "极速" in s:
        return "极速国际"
    if "顺丰" in s or low == "sf":
        return "顺丰速运"
    if "华翰" in s:
        return "华翰速递"
    if "守务" in s:
        return "守务国际"
    if "优时达" in s:
        return "优时达"
    return s


def _parse_bool(val, default=True):
    if val is None or str(val).strip() == "":
        return default
    s = str(val).strip().lower()
    if s in ("y", "yes", "true", "1", "是", "包税", "启用"):
        return True
    if s in ("n", "no", "false", "0", "否", "不包税", "未包税", "停用"):
        return False
    return default


def _safe_float(val, default=None):
    if val is None or str(val).strip() == "":
        return default
    try:
        return float(val)
    except (TypeError, ValueError):
        return default


def _build_excel_bytes(routes_list, is_template=False):
    import openpyxl
    from openpyxl.styles import Alignment, Font, PatternFill

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Routes_Master"

    header_fill = PatternFill(start_color="312E81", end_color="312E81", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True, size=10)

    ws.append(EXCEL_HEADERS)
    for col_idx in range(1, len(EXCEL_HEADERS) + 1):
        cell = ws.cell(row=1, column=col_idx)
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center", vertical="center")

    if is_template:
        sample_rows = [
            ["万邦速达", "欧洲优选专线普货", "EUSLPH-P", "DE", "普货/带电", "nationwide", "Y", 8000, "6-9工作日", "60*40*40cm", 0, 0.3, 45, 16, 0.05, "Y", "Y", time.strftime("%Y-%m-%d"), "尺寸限制：60*40*40cm（走货属性用 / 分隔可填多个）"],
            ["万邦速达", "欧洲优选专线普货", "EUSLPH-P", "DE", "普货/带电", "nationwide", "Y", 8000, "6-9工作日", "60*40*40cm", 0.3, 2.0, 42, 16, 0.05, "Y", "Y", time.strftime("%Y-%m-%d"), "模板示例行2：同一线路多重量段分多行"],
        ]
        for sr in sample_rows:
            ws.append(sr)
    else:
        for r in routes_list:
            tiers = r.get("tiers") or []
            carrier = r.get("carrier", "")
            name = r.get("name", "")
            code = r.get("code", "")
            country = r.get("country", "")
            attr_ids = r.get("attributes") or ([r.get("attribute")] if r.get("attribute") else ["general"])
            attr_cn = "/".join(ATTR_ID_TO_CN.get(a, a) for a in attr_ids)
            dims = r.get("max_dimensions", "")
            cov = r.get("coverage_type", "nationwide")
            tax = "Y" if r.get("is_tax_included") else "N"
            factor = r.get("volumetric_factor", 8000)
            transit = r.get("transit_days", "")
            active = "N" if r.get("is_active") is False else "Y"
            core = "Y" if r.get("is_core") else "N"
            updated_at = r.get("updated_at", "")
            remark = r.get("remark") or r.get("notes") or ""

            for t in tiers:
                ws.append([
                    carrier,
                    name,
                    code,
                    country,
                    attr_cn,
                    cov,
                    tax,
                    factor,
                    transit,
                    dims,
                    t.get("min_w", 0),
                    t.get("max_w", 0),
                    t.get("rate_per_kg", 0),
                    t.get("fixed_fee", 0),
                    t.get("min_bill_w", 0),
                    active,
                    core,
                    updated_at,
                    remark,
                ])

    ws.freeze_panes = "A2"
    col_widths = [14, 28, 18, 10, 12, 16, 14, 10, 14, 18, 12, 12, 14, 13, 14, 13, 13, 13, 36]
    for idx, w in enumerate(col_widths, start=1):
        col_letter = openpyxl.utils.get_column_letter(idx)
        ws.column_dimensions[col_letter].width = w

    ws_guide = wb.create_sheet("填写说明")
    guide_rows = [
        ["字段名", "说明", "示例/可选值"],
        ["货代公司", "承运商名称（系统会自动标准化云途/万邦/极速/华翰等）", "云途物流 / 万邦速达 / 华翰速递"],
        ["线路名称", "渠道名称", "欧洲优选专线普货 / 华速通-经济"],
        ["渠道代码", "货代产品代码（如有）", "EUSLPH-P / THPHR"],
        ["国家代码", "ISO两位国家代码或系统内国家中文名", "US / DE / UK / FR / ES"],
        ["走货属性", "可多选：同一线路支持多种属性时用 / 分隔（如 普货/带电）", "普货 / 带电 / 敏感品 / 化妆品 / 服装类 / 仿牌"],
        ["覆盖范围", "美国专线覆盖类型，其他国家填 nationwide", "nationwide / commercial_zip / commercial_plus"],
        ["欧盟包税(Y/N)", "欧盟成员国是否包税（N则自动加5欧关税）", "Y 或 N"],
        ["计抛系数", "材积除数", "8000 或 6000 或 12000"],
        ["尺寸限制", "报价单明确写出的尺寸限制；没有就留空（系统会把明确尺寸写入备注提醒）", "60*40*40cm / L<=55cm,L+W+H<=90cm"],
        ["备注", "只写尺寸限制与派送限制，不要写走货属性或计费规则（计抛/起重/附加费/包税）", "尺寸限制：55*40*40cm；不服务附属岛屿"],
        ["最小重/最大重(KG)", "每个重量阶梯占一行，要求连续无断层", "0 ~ 0.3, 0.3 ~ 0.5"],
        ["公斤单价/操作费", "纯数字（RMB）", "45 / 16"],
        ["是否启用/主力常用", "控制历史旧线隔离与主力标记", "Y 或 N"],
    ]
    for gr in guide_rows:
        ws_guide.append(gr)
    ws_guide.column_dimensions["A"].width = 22
    ws_guide.column_dimensions["B"].width = 48
    ws_guide.column_dimensions["C"].width = 42

    buf = io.BytesIO()
    wb.save(buf)
    return buf.getvalue()


def _parse_excel_payload(raw_bytes, countries_list):
    import openpyxl

    wb = openpyxl.load_workbook(io.BytesIO(raw_bytes), data_only=True)
    ws = wb["Routes_Master"] if "Routes_Master" in wb.sheetnames else wb.active

    rows = list(ws.iter_rows(values_only=True))
    if not rows:
        return [], ["Excel 表格为空"]

    header_row = [str(c).strip() if c is not None else "" for c in rows[0]]
    col_idx = {}
    aliases = {
        "carrier": ["货代公司", "货代", "承运商", "服务商"],
        "name": ["线路名称", "产品名称", "渠道名称", "线路"],
        "code": ["渠道代码", "产品代码", "代码", "编号"],
        "country": ["国家代码", "国家", "目的地", "国家/地区"],
        "attribute": ["走货属性", "商品属性", "属性"],
        "coverage_type": ["覆盖范围", "美国覆盖范围", "派送范围"],
        "is_tax_included": ["欧盟包税(Y/N)", "欧盟包税", "包税", "是否包税"],
        "volumetric_factor": ["计抛系数", "计抛", "材积比"],
        "transit_days": ["参考时效", "时效"],
        "max_dimensions": ["尺寸限制", "尺寸", "长宽高", "max_dimensions"],
        "min_w": ["最小重(KG)", "最小重", "起始重", "min_w"],
        "max_w": ["最大重(KG)", "最大重", "截止重", "max_w"],
        "rate_per_kg": ["公斤单价(RMB)", "公斤单价", "单价", "运费", "rate_per_kg"],
        "fixed_fee": ["操作费(RMB)", "操作费", "挂号费", "固定费", "fixed_fee"],
        "min_bill_w": ["最低计费重(KG)", "最低计费重", "起重", "min_bill_w"],
        "is_active": ["是否启用(Y/N)", "是否启用", "启用状态"],
        "is_core": ["主力常用(Y/N)", "主力常用", "是否主力"],
        "updated_at": ["更新日期", "生效时间", "生效日期"],
        "remark": ["备注", "说明", "走货提醒"],
    }

    for key, names in aliases.items():
        for i, h in enumerate(header_row):
            if any(h == n or n in h for n in names):
                col_idx[key] = i
                break

    required = ["carrier", "country", "min_w", "max_w", "rate_per_kg"]
    missing_cols = [r for r in required if r not in col_idx]
    if missing_cols:
        return [], [f"表头缺少必要列：{', '.join(missing_cols)}。请先下载标准 Excel 模板对照列名。"]

    country_name_to_obj = {}
    country_code_to_obj = {}
    for c in countries_list:
        country_code_to_obj[str(c.get("code", "")).upper()] = c
        country_name_to_obj[str(c.get("name", "")).strip()] = c

    grouped = {}
    warnings = []

    def get_cell(row, key, default=""):
        idx = col_idx.get(key)
        if idx is None or idx >= len(row):
            return default
        v = row[idx]
        return default if v is None else v

    for r_num, row in enumerate(rows[1:], start=2):
        if not row or all(c is None or str(c).strip() == "" for c in row):
            continue

        carrier_raw = str(get_cell(row, "carrier", "")).strip()
        if not carrier_raw or carrier_raw.startswith("模板示例"):
            continue
        carrier = _normalize_carrier(carrier_raw)

        name = str(get_cell(row, "name", "")).strip()
        code = str(get_cell(row, "code", "")).strip()
        country_raw = str(get_cell(row, "country", "")).strip()

        c_obj = country_code_to_obj.get(country_raw.upper()) or country_name_to_obj.get(country_raw)
        if c_obj:
            country_code = c_obj["code"]
            country_name = c_obj["name"]
            flag = c_obj.get("flag", "🌐")
            is_eu = bool(c_obj.get("is_eu", False))
        else:
            country_code = country_raw.upper()
            country_name = country_raw
            flag = "🌐"
            is_eu = False
            warnings.append(f"第 {r_num} 行：国家【{country_raw}】未在系统国家库找到，将按代码 {country_code} 导入")

        attr_raw = str(get_cell(row, "attribute", "普货")).strip()
        attr_ids = []
        for part in re.split(r"[/、,，;；|+]+", attr_raw):
            part = part.strip()
            if not part:
                continue
            aid = ATTR_CN_TO_ID.get(part.lower(), ATTR_CN_TO_ID.get(part, ""))
            if aid and aid not in attr_ids:
                attr_ids.append(aid)
        if not attr_ids:
            attr_ids = ["general"]
        attribute = attr_ids[0]

        cov = str(get_cell(row, "coverage_type", "nationwide")).strip() or "nationwide"
        is_tax = _parse_bool(get_cell(row, "is_tax_included", ""), default=(not is_eu))
        vol_factor = int(_safe_float(get_cell(row, "volumetric_factor", 8000), 8000))
        transit = str(get_cell(row, "transit_days", "6-12工作日")).strip() or "6-12工作日"
        max_dims = str(get_cell(row, "max_dimensions", "")).strip()

        min_w = _safe_float(get_cell(row, "min_w"))
        max_w = _safe_float(get_cell(row, "max_w"))
        rate = _safe_float(get_cell(row, "rate_per_kg"))
        fee = _safe_float(get_cell(row, "fixed_fee", 0), 0.0)
        min_bill = _safe_float(get_cell(row, "min_bill_w", 0.03), 0.03)

        if min_w is None or max_w is None or rate is None:
            warnings.append(f"第 {r_num} 行（{carrier}-{name or code}-{country_code}）：重量或单价为空/非数字，已跳过")
            continue
        if rate < 0 or fee < 0 or max_w <= min_w:
            warnings.append(f"第 {r_num} 行（{carrier}-{name or code}-{country_code}）：数值异常（单价={rate}, 操作费={fee}, 重量={min_w}~{max_w}），请核对！")

        is_active = _parse_bool(get_cell(row, "is_active", "Y"), default=True)
        is_core = _parse_bool(get_cell(row, "is_core", "N"), default=False)
        updated_at = str(get_cell(row, "updated_at", "")).strip() or time.strftime("%Y-%m-%d")
        remark = str(get_cell(row, "remark", "")).strip()

        if not name:
            name = f"{carrier}-{code}" if code else f"{carrier}标准专线"

        gkey = (carrier, name, code, country_code, tuple(attr_ids), cov, is_tax)
        if gkey not in grouped:
            grouped[gkey] = {
                "carrier": carrier,
                "name": name,
                "code": code,
                "country": country_code,
                "country_name": country_name,
                "flag": flag,
                "is_eu": is_eu,
                "attribute": attribute,
                "attributes": list(attr_ids),
                "coverage_type": cov,
                "is_tax_included": is_tax,
                "volumetric_factor": vol_factor,
                "transit_days": transit,
                "max_weight": max_w,
                "max_dimensions": max_dims or "标准尺寸",
                "dims_explicit": bool(max_dims),
                "is_active": is_active,
                "is_core": is_core,
                "updated_at": updated_at,
                "remark": remark,
                "notes": remark,
                "tiers": [],
            }

        grouped[gkey]["tiers"].append({
            "min_w": min_w,
            "max_w": max_w,
            "rate_per_kg": rate,
            "fixed_fee": fee,
            "min_bill_w": min_bill,
        })
        grouped[gkey]["max_weight"] = max(grouped[gkey]["max_weight"], max_w)

    routes_out = []
    for route in grouped.values():
        route["tiers"].sort(key=lambda t: (t["min_w"], t["max_w"]))
        for i in range(len(route["tiers"]) - 1):
            gap = round(route["tiers"][i + 1]["min_w"] - route["tiers"][i]["max_w"], 4)
            if abs(gap) > 0.0001:
                warnings.append(
                    f"【{route['carrier']} - {route['name']} ({route['country']})】阶梯 {i+1}→{i+2} 不连续 ({route['tiers'][i]['max_w']} → {route['tiers'][i+1]['min_w']})"
                )
        routes_out.append(route)

    return routes_out, warnings


class CloudSyncHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def end_headers(self):
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type, X-Team-Password, X-Clients-Password')
        super().end_headers()

    def _send_json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode('utf-8')
        self.send_response(code)
        self.send_header('Content-Type', 'application/json; charset=utf-8')
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.end_headers()
        self.wfile.write(body)

    def _send_body(self, body, content_type):
        """发送响应体；客户端支持 gzip 时压缩（大文件公网传输提速约 8-20 倍）。"""
        accept_enc = (self.headers.get('Accept-Encoding') or '').lower()
        use_gzip = 'gzip' in accept_enc and len(body) > 1024
        if use_gzip:
            body = gzip.compress(body, 6)
        self.send_response(200)
        self.send_header('Content-Type', content_type)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        if use_gzip:
            self.send_header('Content-Encoding', 'gzip')
            self.send_header('Vary', 'Accept-Encoding')
        self.end_headers()
        self.wfile.write(body)

    def _read_json_body(self):
        content_length = int(self.headers.get('Content-Length', 0))
        if content_length <= 0:
            return None
        post_body = self.rfile.read(content_length).decode('utf-8')
        return json.loads(post_body)

    def do_OPTIONS(self):
        self.send_response(200)
        self.end_headers()

    def do_GET(self):
        # 0. 首页静态文件（gzip 压缩，公网访问更快）
        if self.path.split('?', 1)[0] in ('/', '/index.html'):
            try:
                with open(os.path.join(DIRECTORY, 'index.html'), 'rb') as f:
                    self._send_body(f.read(), 'text/html; charset=utf-8')
            except Exception as e:
                self.send_error(500, f"Error reading index: {e}")
            return

        # 0.1 客户报价库页面（显式 UTF-8 + 禁止缓存，避免浏览器按错误编码渲染）
        if self.path.split('?', 1)[0] == '/clients.html':
            try:
                with open(os.path.join(DIRECTORY, 'clients.html'), 'rb') as f:
                    self._send_body(f.read(), 'text/html; charset=utf-8')
            except Exception as e:
                self.send_error(500, f"Error reading clients page: {e}")
            return

        # 1. 状态探测 API
        if self.path.startswith('/api/status'):
            count = 0
            if os.path.exists(DATA_FILE):
                try:
                    with open(DATA_FILE, 'r', encoding='utf-8') as f:
                        d = json.load(f)
                        count = len(d.get('routes', []))
                except Exception:
                    pass
            self._send_json({
                "status": "ok",
                "cloud_sync": True,
                "version": 10,
                "routes_count": count
            })
            return

        # 2. 全量拉取中央数据库 API
        if self.path.startswith('/api/data'):
            if not os.path.exists(DATA_FILE):
                self.send_error(404, "Data file not found")
                return
            try:
                with open(DATA_FILE, 'rb') as f:
                    content = f.read()
                self._send_body(content, 'application/json; charset=utf-8')
            except Exception as e:
                self.send_error(500, f"Error reading data: {e}")
            return

        # 3. 导出全库标准 Excel 或空白模板
        if self.path.startswith('/api/export-excel-template') or self.path.startswith('/api/export-excel'):
            is_template = self.path.startswith('/api/export-excel-template')
            try:
                routes_list = []
                if not is_template and os.path.exists(DATA_FILE):
                    with open(DATA_FILE, 'r', encoding='utf-8') as f:
                        routes_list = json.load(f).get('routes', [])
                xlsx_bytes = _build_excel_bytes(routes_list, is_template=is_template)
                fname = "shipping_standard_template.xlsx" if is_template else f"shipping_routes_master_{time.strftime('%Y%m%d')}.xlsx"
                self.send_response(200)
                self.send_header('Content-Type', 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet')
                self.send_header('Content-Disposition', f'attachment; filename="{fname}"')
                self.send_header('Cache-Control', 'no-cache')
                self.end_headers()
                self.wfile.write(xlsx_bytes)
            except Exception as e:
                self.send_error(500, f"Excel export error: {e}")
            return

        # 4. 读取客户报价历史存档
        if self.path.startswith('/api/quotes'):
            if not os.path.exists(QUOTES_FILE):
                self._send_json({"quotes": []})
                return
            try:
                with open(QUOTES_FILE, 'r', encoding='utf-8') as f:
                    self._send_json(json.load(f))
            except Exception as e:
                self.send_error(500, f"Error reading quotes: {e}")
            return

        # 5. 客户报价库（客户 / 产品总库 / 历史报价）
        if self.path.startswith('/api/clients'):
            if (self.headers.get('X-Clients-Password') or '') != CLIENTS_PASSWORD:
                self._send_json({"status": "error", "message": "客户报价库需要访问密码"}, 401)
                return
            if not os.path.exists(CLIENTS_FILE):
                self._send_json({"version": 1, "clients": [], "products": []})
                return
            try:
                with open(CLIENTS_FILE, 'r', encoding='utf-8') as f:
                    self._send_json(json.load(f))
            except Exception as e:
                self.send_error(500, f"Error reading clients: {e}")
            return

        # 6. 读取系统配置（汇率、利润率、Google Sheet Webhook）
        if self.path.startswith('/api/config'):
            if not os.path.exists(CONFIG_FILE):
                self._send_json({
                    "eur_rate": 7.0,
                    "usd_rate": 6.5,
                    "gbp_rate": 9.0,
                    "default_markup": 30,
                    "default_processing_time": "1-3 Business Days",
                    "gsheet_webhook_url": ""
                })
                return
            try:
                with open(CONFIG_FILE, 'r', encoding='utf-8') as f:
                    self._send_json(json.load(f))
            except Exception as e:
                self.send_error(500, f"Error reading config: {e}")
            return

        # 静态资源白名单：只允许看板/客户页与 vendor 资源，杜绝 .git、clients.json、
        # data_backups、配置文件等被公网直接下载（这些数据只能走带鉴权的 /api/*）。
        safe_path = urllib.parse.unquote(self.path.split('?', 1)[0])
        allowed_static = (
            safe_path in ('/', '/index.html', '/clients.html', '/favicon.ico')
            or safe_path.startswith('/vendor/')
        )
        if not allowed_static:
            self.send_error(404, "Not found")
            return
        return super().do_GET()

    def do_POST(self):
        # 1. 提交并同步保存至中央数据库 API
        if self.path.startswith('/api/save'):
            try:
                data = self._read_json_body()
                if not isinstance(data, dict) or 'routes' not in data:
                    self.send_error(400, "Invalid data format: 'routes' key required")
                    return

                tmp_file = DATA_FILE + ".tmp"
                with open(tmp_file, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                os.replace(tmp_file, DATA_FILE)

                try:
                    backup_dir = os.path.join(DIRECTORY, "data_backups")
                    os.makedirs(backup_dir, exist_ok=True)
                    ts = time.strftime("%Y%m%d_%H%M%S")
                    backup_file = os.path.join(backup_dir, f"backup_{ts}.json")
                    shutil.copyfile(DATA_FILE, backup_file)
                    all_backups = sorted([
                        os.path.join(backup_dir, f)
                        for f in os.listdir(backup_dir)
                        if f.startswith("backup_") and f.endswith(".json")
                    ])
                    if len(all_backups) > 50:
                        for old_b in all_backups[:-50]:
                            try:
                                os.remove(old_b)
                            except Exception:
                                pass
                except Exception as b_err:
                    print(f"⚠️ [自动备份警告] {b_err}")

                print(f"✅ [云端中央库更新] 成功同步保存 {len(data['routes'])} 条线路至 initial_data.json 并已完成自动历史快照备份")
                self._send_json({
                    "status": "ok",
                    "message": "云端数据同步成功",
                    "routes_count": len(data['routes'])
                })
            except Exception as e:
                print(f"❌ [云端中央库保存失败] {e}")
                self.send_error(500, f"Save error: {e}")
            return

        # 2. 保存客户报价库（客户 / 产品总库 / 历史报价）
        if self.path.startswith('/api/clients/save'):
            if (self.headers.get('X-Clients-Password') or '') != CLIENTS_PASSWORD:
                self._send_json({"status": "error", "message": "客户报价库需要访问密码"}, 401)
                return
            try:
                data = self._read_json_body()
                if not isinstance(data, dict) or not isinstance(data.get("clients"), list):
                    self.send_error(400, "Invalid clients payload: 'clients' list required")
                    return

                tmp_file = CLIENTS_FILE + ".tmp"
                with open(tmp_file, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                os.replace(tmp_file, CLIENTS_FILE)

                try:
                    backup_dir = os.path.join(DIRECTORY, "data_backups")
                    os.makedirs(backup_dir, exist_ok=True)
                    ts = time.strftime("%Y%m%d_%H%M%S")
                    shutil.copyfile(CLIENTS_FILE, os.path.join(backup_dir, f"clients_{ts}.json"))
                    all_backups = sorted([
                        os.path.join(backup_dir, f)
                        for f in os.listdir(backup_dir)
                        if f.startswith("clients_") and f.endswith(".json")
                    ])
                    if len(all_backups) > 30:
                        for old_b in all_backups[:-30]:
                            try:
                                os.remove(old_b)
                            except Exception:
                                pass
                except Exception as b_err:
                    print(f"⚠️ [客户库备份警告] {b_err}")

                print(f"✅ [客户报价库] 已保存 {len(data.get('clients', []))} 个客户 / {len(data.get('products', []))} 个产品")
                self._send_json({
                    "status": "ok",
                    "clients": len(data.get("clients", [])),
                    "products": len(data.get("products", [])),
                })
            except Exception as e:
                print(f"❌ [客户报价库保存失败] {e}")
                self.send_error(500, f"Clients save error: {e}")
            return

        # 3. 解析上传的标准 Excel (.xlsx) 文件（确定性解析，0幻觉）
        if self.path.startswith('/api/import-excel'):
            try:
                payload = self._read_json_body()
                if not payload or not payload.get("data_base64"):
                    self._send_json({"status": "error", "message": "缺少文件内容"}, 400)
                    return
                raw_b64 = payload["data_base64"]
                if "," in raw_b64:
                    raw_b64 = raw_b64.split(",", 1)[1]
                raw_bytes = base64.b64decode(raw_b64)

                countries_list = []
                if os.path.exists(DATA_FILE):
                    with open(DATA_FILE, 'r', encoding='utf-8') as f:
                        countries_list = json.load(f).get("countries", [])

                routes_out, warnings = _parse_excel_payload(raw_bytes, countries_list)
                self._send_json({
                    "status": "ok",
                    "routes": routes_out,
                    "warnings": warnings,
                })
            except Exception as e:
                self._send_json({"status": "error", "message": f"Excel 解析失败: {e}"}, 500)
            return

        # 3. 保存客户报价历史存档
        if self.path.startswith('/api/quotes/save'):
            try:
                data = self._read_json_body()
                if not isinstance(data, dict) or "quotes" not in data:
                    self.send_error(400, "Invalid quotes payload")
                    return
                tmp_file = QUOTES_FILE + ".tmp"
                with open(tmp_file, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                os.replace(tmp_file, QUOTES_FILE)
                self._send_json({"status": "ok", "count": len(data["quotes"])})
            except Exception as e:
                self.send_error(500, f"Quotes save error: {e}")
            return

        # 4. 保存系统配置
        if self.path.startswith('/api/config'):
            try:
                data = self._read_json_body()
                if not isinstance(data, dict):
                    self.send_error(400, "Invalid config payload")
                    return
                tmp_file = CONFIG_FILE + ".tmp"
                with open(tmp_file, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
                os.replace(tmp_file, CONFIG_FILE)
                self._send_json({"status": "ok"})
            except Exception as e:
                self.send_error(500, f"Config save error: {e}")
            return

        # 5. 代理同步推送到 Google Sheets Apps Script Webhook（方案A）
        if self.path.startswith('/api/sync-gsheet'):
            try:
                payload = self._read_json_body()
                webhook_url = (payload or {}).get("webhook_url", "").strip()
                record = (payload or {}).get("record", {})
                if not webhook_url or not webhook_url.startswith("https://script.google.com/"):
                    self._send_json({"status": "error", "message": "请填入有效的 Google Apps Script Web App 链接 (https://script.google.com/...)"}, 400)
                    return

                req_data = json.dumps(record, ensure_ascii=False).encode("utf-8")
                req = urllib.request.Request(
                    webhook_url,
                    data=req_data,
                    headers={"Content-Type": "application/json; charset=utf-8"},
                    method="POST",
                )
                with urllib.request.urlopen(req, timeout=25) as resp:
                    resp_text = resp.read().decode("utf-8", errors="ignore")
                try:
                    result = json.loads(resp_text)
                except Exception:
                    result = None
                if not isinstance(result, dict):
                    self._send_json({
                        "status": "error",
                        "message": "Apps Script 没有返回 JSON。通常是部署权限不是“任何人 (Anyone)”，或链接用了 /dev 而不是 /exec。",
                        "response": resp_text[:300],
                    }, 502)
                    return
                if str(result.get("status", "")).lower() == "error":
                    self._send_json({
                        "status": "error",
                        "message": "Apps Script 返回错误：" + str(result.get("message") or "未知错误"),
                    }, 502)
                    return
                self._send_json({"status": "ok", "message": "已成功同步写入 Google Sheet", "response": result})
            except urllib.error.HTTPError as he:
                self._send_json({"status": "error", "message": f"Google Sheet 返回 HTTP {he.code}: {he.reason}"}, 502)
            except Exception as e:
                self._send_json({"status": "error", "message": f"同步失败: {e}"}, 502)
            return

        self.send_error(404, "API endpoint not found")


class ReusableTCPServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = True
    daemon_threads = True


def run():
    os.chdir(DIRECTORY)
    server_address = ("0.0.0.0", PORT)
    with ReusableTCPServer(server_address, CloudSyncHandler) as httpd:
        url = f"http://localhost:{PORT}"
        print("=" * 60)
        print("  🚀 跨境物流智能比价系统 v10.0 服务已启动!")
        print("  ----------------------------------------------------------")
        print(f"  • 本地访问地址: {url}")
        print(f"  • 监听网络端口: 0.0.0.0:{PORT}")
        print("  • 云端协作与报价存档: 已开启 (/api/data, /api/save, /api/quotes)")
        print("  • Excel 确定性导入导出: 已开启 (/api/import-excel, /api/export-excel)")
        print("  • 客户报价库: 已开启 (/api/clients, /api/clients/save)")
        print(f"  • 客户报价库访问密码: {CLIENTS_PASSWORD}")
        print(f"    （已写入 {CLIENTS_ACCESS_FILE}，可用环境变量 CLIENTS_PASSWORD 修改）")
        print(f"  • 数据存储文件: {DATA_FILE}")
        print("  ----------------------------------------------------------")
        print("  按 Ctrl+C 停止服务")
        print("=" * 60)
        sys.stdout.flush()

        if "PORT" not in os.environ and os.environ.get("AUTO_OPEN", "1") == "1":
            try:
                webbrowser.open(url)
            except Exception:
                pass

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n服务已停止")


if __name__ == "__main__":
    run()
