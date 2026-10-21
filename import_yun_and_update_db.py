import re
import json

# 1. Load initial_data.json
with open('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/initial_data.json', 'r', encoding='utf-8') as f:
    db = json.load(f)

countries = db['countries']
country_by_name = {c['name']: c for c in countries}
country_by_code = {c['code']: c for c in countries}

# 2. Universal Parser
def normalize_w(s):
    if not s: return None
    clean = s.replace('＜', '<').replace('≤', '<=').replace('KG', '').replace('kg', '').strip()
    m = re.search(r'([0-9.]+)\s*<\s*W?\s*<=\s*([0-9.]+)', clean, re.I)
    if m: return float(m.group(1)), float(m.group(2))
    m = re.search(r'([0-9.]+)\s*[-~至到]\s*([0-9.]+)', clean)
    if m: return float(m.group(1)), float(m.group(2))
    m = re.search(r'<=\s*([0-9.]+)', clean)
    if m: return 0.0, float(m.group(1))
    return None

def parse_universal(text, default_carrier='云途物流', default_attr='general', tax_mode='not_tax_included'):
    lines = text.strip().split('\n')
    header_map = {}
    
    for line in lines[:15]:
        p_line = line.replace('"', '').strip()
        parts = [p.strip() for p in p_line.split('\t')]
        p_str = ' '.join(parts)
        if ('国家' in p_str or '地区' in p_str) and ('运费' in p_str or '公斤重' in p_str or '重量' in p_str or '价格' in p_str):
            for i, col in enumerate(parts):
                if ('国家' in col or '地区' in col) and 'country' not in header_map: header_map['country'] = i
                elif '时效' in col and 'transit' not in header_map: header_map['transit'] = i
                elif '分区' in col and 'zone' not in header_map: header_map['zone'] = i
                elif ('运费' in col or '公斤重' in col) and 'rate' not in header_map: header_map['rate'] = i
                elif ('挂号' in col or '操作费' in col) and 'fee' not in header_map: header_map['fee'] = i
                elif ('最低' in col or '起重' in col) and 'min_bill' not in header_map: header_map['min_bill'] = i
                elif '重量' in col and ('段' in col or 'KG' in col or 'kg' in col):
                    if 'weight' not in header_map or '段' in col: header_map['weight'] = i
                elif '产品代码' in col or '代码' in col: header_map['code'] = i
                elif '产品名称' in col or '产品' in col: header_map['product'] = i
                elif '备注' in col: header_map['remark'] = i
            break
            
    if not header_map:
        header_map = {'country': 0, 'transit': 1, 'zone': 2, 'weight': 3, 'min_bill': 5, 'rate': 6, 'fee': 7, 'remark': 8}

    routes = []
    cur_c_name = ""
    cur_zone = ""
    cur_transit = "6-12工作日"
    cur_code = "THPHR"
    cur_product = "云途全球专线挂号（特惠普货）"
    cur_tiers = []
    
    def finish():
        nonlocal cur_c_name, cur_zone, cur_transit, cur_code, cur_product, cur_tiers
        if cur_c_name and cur_tiers:
            c_info = country_by_name.get(cur_c_name)
            if not c_info:
                c_info = {'code': cur_c_name[:3].upper(), 'name': cur_c_name, 'flag': '🌐', 'is_eu': False}
                countries.append(c_info)
                country_by_name[cur_c_name] = c_info
            
            is_eu = c_info.get('is_eu', False)
            if not is_eu:
                is_tax = True # 非欧盟
            else:
                if tax_mode == 'tax_included': is_tax = True
                elif tax_mode == 'not_tax_included': is_tax = False
                else:
                    low = (cur_product + ' ' + cur_code).lower()
                    tax_keywords = ['包税', '免税', '含税', '包关税', '包3欧', 'ddp', '双清', '优选', '保税', '-p', 'plus']
                    is_tax = any(k in low for k in tax_keywords) or ('包' in low and ('税' in low or '关税' in low))

            r_name = cur_product
            r_code = cur_code
            if cur_zone:
                r_name += f" ({cur_zone})"
                zm = re.search(r'\d+', cur_zone)
                r_code += f"-Z{zm.group(0)}" if zm else f"-{cur_zone}"
                
            calc_max_w = max([t['max_w'] for t in cur_tiers])
            routes.append({
                'carrier': default_carrier,
                'name': r_name,
                'code': r_code,
                'country': c_info['code'],
                'country_name': cur_c_name,
                'flag': c_info.get('flag', '🌐'),
                'is_eu': is_eu,
                'is_tax_included': is_tax,
                'transit_days': cur_transit,
                'max_weight': calc_max_w,
                'attribute': default_attr,
                'coverage_type': 'nationwide',
                'max_dimensions': '60*40*40cm',
                'volumetric_factor': 6000,
                'tiers': list(cur_tiers)
            })
            cur_tiers = []

    for line in lines:
        raw_l = line.strip()
        if not raw_l or '国家/地区' in raw_l or '进位制' in raw_l or '产品代码' in raw_l or '生效时间' in raw_l:
            pm = re.search(r'产品代码[：:]\s*([A-Za-z0-9_-]+)', raw_l)
            if pm: cur_code = pm.group(1)
            pnm = re.search(r'(云途[^\t\n"]+|万邦[^\t\n"]+|[^\t\n"]+专线[^\t\n"]+)', raw_l)
            if pnm: cur_product = pnm.group(0).strip()
            continue
            
        parts = [p.strip().replace('"', '') for p in line.split('\t')]
        p0 = parts[header_map.get('country', 0)] if len(parts) > header_map.get('country', 0) else ""
        row_country = None
        if p0:
            if p0 in country_by_name:
                row_country = p0
            else:
                for cn in country_by_name:
                    if p0 == cn or p0.startswith(cn):
                        row_country = cn
                        break
            if not row_country and len(p0) >= 2 and not any(ch in p0 for ch in ['0','1','2','3','4','5','6','7','8','9','<','=','>','≤','-']):
                row_country = p0
                
        row_zone = ""
        z_col = header_map.get('zone', -1)
        if z_col != -1 and len(parts) > z_col:
            row_zone = parts[z_col]
        elif len(parts) > 2 and parts[2] in ['西马', '东马', '1区', '2区', '3区', '4区', '5区', '6区']:
            row_zone = parts[2]
            
        if row_country and (row_country != cur_c_name or (row_zone and row_zone != cur_zone)):
            finish()
            cur_c_name = row_country
            cur_zone = row_zone
            t_col = header_map.get('transit', -1)
            if t_col != -1 and len(parts) > t_col and parts[t_col]:
                cur_transit = parts[t_col]
            elif len(parts) > 1 and '工作日' in parts[1]:
                cur_transit = parts[1]
                
        w_val = None
        w_col = header_map.get('weight', -1)
        if w_col != -1 and len(parts) > w_col:
            w_val = normalize_w(parts[w_col])
            
        rate_val = None
        r_col = header_map.get('rate', -1)
        if r_col != -1 and len(parts) > r_col:
            try: rate_val = float(parts[r_col])
            except: pass
            
        fee_val = None
        f_col = header_map.get('fee', -1)
        if f_col != -1 and len(parts) > f_col:
            try: fee_val = float(parts[f_col])
            except: pass
            
        min_b_val = 0.03
        mb_col = header_map.get('min_bill', -1)
        if mb_col != -1 and len(parts) > mb_col and parts[mb_col]:
            try: min_b_val = float(parts[mb_col])
            except: pass

        if w_val and rate_val is not None:
            cur_tiers.append({
                'min_w': w_val[0],
                'max_w': w_val[1],
                'rate_per_kg': rate_val,
                'fixed_fee': fee_val if fee_val is not None else 0.0,
                'min_bill_w': min_b_val
            })

    finish()
    return routes

# Read YunExpress table
with open('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/test_parse_yun途.py', 'r', encoding='utf-8') as f:
    yun_t = re.search(r'yun_text = """(.*?)"""', f.read(), re.DOTALL).group(1)

yun_routes = parse_universal(yun_t, '云途物流', 'general', 'not_tax_included')
print(f"Extracted {len(yun_routes)} routes from YunExpress sheet.")

# Merge into database
existing_routes = db['routes']
for r in yun_routes:
    matched_idx = -1
    for i, ex in enumerate(existing_routes):
        if ex.get('carrier') == r['carrier'] and ex.get('country') == r['country'] and ex.get('attribute') == r['attribute']:
            if ex.get('code', '').lower() == r.get('code', '').lower() or ex.get('name') == r.get('name'):
                matched_idx = i
                break
                
    route_obj = {
        'id': f"yt_{r['country'].lower()}_{r['code'].lower().replace('-', '_')}",
        'carrier': r['carrier'],
        'name': r['name'],
        'code': r['code'],
        'country': r['country'],
        'attribute': r['attribute'],
        'coverage_type': r['coverage_type'],
        'is_tax_included': r['is_tax_included'],
        'transit_days': r['transit_days'],
        'max_weight': r['max_weight'],
        'max_dimensions': r['max_dimensions'],
        'volumetric_factor': r['volumetric_factor'],
        'tiers': r['tiers']
    }
    
    if matched_idx != -1:
        existing_routes[matched_idx] = route_obj
    else:
        existing_routes.append(route_obj)

db['routes'] = existing_routes
db['countries'] = countries

with open('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/initial_data.json', 'w', encoding='utf-8') as f:
    json.dump(db, f, ensure_ascii=False, indent=2)

print(f"Updated initial_data.json: {len(db['countries'])} countries, {len(db['routes'])} routes.")
