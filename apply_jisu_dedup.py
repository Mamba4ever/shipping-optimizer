#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
极速国际物流线路去重与清洗升级脚本
1. 完整备份当前数据库
2. 对极速国际 175 条线路执行精准去重（剔除 67 条历史过期旧版，保留 108 条权威正规版本）
3. 规范化渠道名称与服务商标识
4. 同步更新 initial_data.json 与 index.html (SEED_DATA)
5. 保持其余 735 条其他服务商线路 100% 毫发无损
"""

import os
import sys
import json
import shutil
import time
from collections import defaultdict

DIRECTORY = '/Users/a001/.gemini/antigravity/scratch/shipping-optimizer'
DATA_FILE = os.path.join(DIRECTORY, 'initial_data.json')
INDEX_FILE = os.path.join(DIRECTORY, 'index.html')
BACKUP_DIR = os.path.join(DIRECTORY, 'data_backups')

# 1. 安全快照备份
os.makedirs(BACKUP_DIR, exist_ok=True)
master_backup = os.path.join(BACKUP_DIR, f'backup_before_jisu_dedup_{time.strftime("%Y%m%d_%H%M%S")}.json')
shutil.copyfile(DATA_FILE, master_backup)
print(f'✅ [安全备份] 已生成去重前全量备份文件: {master_backup}')

# 2. 读取当前数据
with open(DATA_FILE, 'r', encoding='utf-8') as f:
    db = json.load(f)

routes = db.get('routes', [])
js_routes = [r for r in routes if '极速' in r.get('carrier', '') or 'JS' in r.get('carrier', '').upper() or 'JS' in r.get('code', '').upper()]
other_routes = [r for r in routes if r not in js_routes]

print(f'📊 原始全库线路: {len(routes)} 条 (极速国际: {len(js_routes)} 条, 其余服务商: {len(other_routes)} 条)')

def get_priority(r):
    rid = r.get('id', '')
    if rid.startswith('custom_1794915'):
        return (4, int(rid.split('_')[1])) # Batch 4: 2026-11-17 欧盟最新
    elif rid.startswith('custom_179360'):
        return (3, int(rid.split('_')[1])) # Batch 2: 2026-11-02 澳洲/欧洲补充
    elif rid.startswith('custom_179264'):
        return (2, int(rid.split('_')[1])) # Batch 1: 2026-10-22 dropshipping旧版
    else: # js_xx
        return (1, 0) # 早期静态补丁

def get_service_key(r):
    c = r.get('country')
    a = r.get('attribute')
    code = r.get('code', '')
    name = r.get('name', '')
    cov = r.get('coverage_type', '')
    
    if c == 'AU':
        if '标快' in name or '标快' in code:
            return (c, a, 'express')
        elif '1区' in name or '1区' in code:
            return (c, a, 'zone1')
        elif '2区' in name or '2区' in code:
            return (c, a, 'zone2')
        elif '3区' in name or '3区' in code:
            return (c, a, 'zone3')
        return (c, a, code)
    elif c == 'CA':
        if '标快' in name or '标快' in code:
            return (c, a, 'express')
        elif '特惠' in name or '特惠' in code:
            return (c, a, 'economy')
        return (c, a, code)
    elif c == 'US':
        if '邮编' in name or '邮编' in code or cov == 'commercial_zip':
            if '普货' in name or '普货' in code or a == 'general':
                return (c, 'general', 'commercial_zip')
            elif '带电' in name or '带电' in code or a == 'battery':
                return (c, 'battery', 'commercial_zip')
            else:
                return (c, 'sensitive', 'commercial_zip')
        else:
            if '普货' in name or '普货' in code or a == 'general':
                return (c, 'general', 'nationwide')
            elif '带电' in name or '带电' in code or a == 'battery':
                return (c, 'battery', 'nationwide')
            else:
                return (c, 'sensitive', 'nationwide')
    else:
        return (c, a, 'standard')

by_service = defaultdict(list)
for r in js_routes:
    k = get_service_key(r)
    by_service[k].append(r)

kept_js = []
removed_js = []

for k, rlist in sorted(by_service.items()):
    if k == ('US', 'sensitive', 'commercial_zip'):
        pref = [x for x in rlist if '邮编' in x.get('name', '')]
        winner = pref[0] if pref else rlist[0]
    elif k == ('US', 'sensitive', 'nationwide'):
        pref = [x for x in rlist if x.get('coverage_type') == 'nationwide']
        winner = pref[0] if pref else rlist[0]
    else:
        winner = sorted(rlist, key=get_priority, reverse=True)[0]
    
    kept_js.append(winner)
    for r in rlist:
        if r != winner:
            removed_js.append(r)

# 3. 规范化清洗：统一极速国际名称与格式
attr_map_zh = {
    'general': '普货',
    'battery': '带电',
    'cosmetics': '化妆品',
    'sensitive': '敏感货'
}

cleaned_js = []
for r in kept_js:
    rcopy = json.loads(json.dumps(r))
    rcopy['carrier'] = '极速国际'
    c = rcopy.get('country')
    a = rcopy.get('attribute')
    
    # 欧洲 24 国统一规范
    if c not in ['US', 'CA', 'AU']:
        rcopy['name'] = f'JS11-{attr_map_zh.get(a, a)}（欧盟BS）'
        rcopy['code'] = f'JS11-{attr_map_zh.get(a, a)}'
    elif c == 'AU':
        # 修正错别字 "急速" -> "极速"
        rcopy['name'] = rcopy['name'].replace('急速', '极速')
        rcopy['code'] = rcopy['code'].replace('急速', '极速')
    elif c == 'CA':
        rcopy['name'] = rcopy['name'].replace('急速', '极速')
        rcopy['code'] = rcopy['code'].replace('急速', '极速')
        
    cleaned_js.append(rcopy)

print(f'✨ [去重清洗完成] 极速国际保留 {len(cleaned_js)} 条精选线路，成功剔除 {len(removed_js)} 条旧版重复线路')

# 4. 合并全量库
final_routes = other_routes + cleaned_js
db['routes'] = final_routes

# 写入 initial_data.json
with open(DATA_FILE, 'w', encoding='utf-8') as f:
    json.dump(db, f, ensure_ascii=False, indent=2)
print(f'✅ [主数据库已更新] initial_data.json 总线路数更新为: {len(final_routes)} 条')

# 5. 同步更新 index.html 中的 SEED_DATA
with open(INDEX_FILE, 'r', encoding='utf-8') as f:
    index_content = f.read()

seed_start = index_content.find('const SEED_DATA = {')
if seed_start != -1:
    # 找到该语句结束的分号
    seed_end = index_content.find(';\n', seed_start)
    if seed_end != -1:
        new_seed_str = 'const SEED_DATA = ' + json.dumps(db, ensure_ascii=False)
        updated_index = index_content[:seed_start] + new_seed_str + index_content[seed_end:]
        with open(INDEX_FILE, 'w', encoding='utf-8') as f:
            f.write(updated_index)
        print(f'✅ [前端页面已更新] index.html SEED_DATA 已同步写入最新全量数据库')
    else:
        print('⚠️ 未能精确定位 SEED_DATA 结束位置')
else:
    print('⚠️ 未能在 index.html 中找到 SEED_DATA')

print('🎉 全部清洗去重与同步流程执行完毕！')
