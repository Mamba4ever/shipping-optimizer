import re
import json

COUNTRY_MAP = {
    '美国': {'code': 'US', 'name': '美国', 'flag': '🇺🇸', 'is_eu': False},
    '英国': {'code': 'UK', 'name': '英国', 'flag': '🇬🇧', 'is_eu': False},
    '德国': {'code': 'DE', 'name': '德国', 'flag': '🇩🇪', 'is_eu': True},
    '法国': {'code': 'FR', 'name': '法国', 'flag': '🇫🇷', 'is_eu': True},
    '意大利': {'code': 'IT', 'name': '意大利', 'flag': '🇮🇹', 'is_eu': True},
    '西班牙': {'code': 'ES', 'name': '西班牙', 'flag': '🇪🇸', 'is_eu': True},
    '加拿大': {'code': 'CA', 'name': '加拿大', 'flag': '🇨🇦', 'is_eu': False},
    '波兰': {'code': 'PL', 'name': '波兰', 'flag': '🇵🇱', 'is_eu': True},
    '葡萄牙': {'code': 'PT', 'name': '葡萄牙', 'flag': '🇵🇹', 'is_eu': True},
    '比利时': {'code': 'BE', 'name': '比利时', 'flag': '🇧🇪', 'is_eu': True},
    '荷兰': {'code': 'NL', 'name': '荷兰', 'flag': '🇳🇱', 'is_eu': True},
    '奥地利': {'code': 'AT', 'name': '奥地利', 'flag': '🇦🇹', 'is_eu': True},
    '捷克': {'code': 'CZ', 'name': '捷克', 'flag': '🇨🇿', 'is_eu': True},
    '斯洛伐克': {'code': 'SK', 'name': '斯洛伐克', 'flag': '🇸🇰', 'is_eu': True},
    '匈牙利': {'code': 'HU', 'name': '匈牙利', 'flag': '🇭🇺', 'is_eu': True},
    '芬兰': {'code': 'FI', 'name': '芬兰', 'flag': '🇫🇮', 'is_eu': True},
    '克罗地亚': {'code': 'HR', 'name': '克罗地亚', 'flag': '🇭🇷', 'is_eu': True},
    '立陶宛': {'code': 'LT', 'name': '立陶宛', 'flag': '🇱🇹', 'is_eu': True},
    '卢森堡': {'code': 'LU', 'name': '卢森堡', 'flag': '🇱🇺', 'is_eu': True},
    '拉脱维亚': {'code': 'LV', 'name': '拉脱维亚', 'flag': '🇱🇻', 'is_eu': True},
    '斯洛文尼亚': {'code': 'SI', 'name': '斯洛文尼亚', 'flag': '🇸🇮', 'is_eu': True},
    '保加利亚': {'code': 'BG', 'name': '保加利亚', 'flag': '🇧🇬', 'is_eu': True},
    '罗马尼亚': {'code': 'RO', 'name': '罗马尼亚', 'flag': '🇷🇴', 'is_eu': True},
    '丹麦': {'code': 'DK', 'name': '丹麦', 'flag': '🇩🇰', 'is_eu': True},
    '瑞典': {'code': 'SE', 'name': '瑞典', 'flag': '🇸🇪', 'is_eu': True},
    '爱尔兰': {'code': 'IE', 'name': '爱尔兰', 'flag': '🇮🇪', 'is_eu': True},
    '希腊': {'code': 'GR', 'name': '希腊', 'flag': '🇬🇷', 'is_eu': True},
    '瑞士': {'code': 'CH', 'name': '瑞士', 'flag': '🇨🇭', 'is_eu': False},
    '挪威': {'code': 'NO', 'name': '挪威', 'flag': '挪威', 'is_eu': False},
    '爱沙尼亚': {'code': 'EE', 'name': '爱沙尼亚', 'flag': '🇪🇪', 'is_eu': True},
    '马耳他': {'code': 'MT', 'name': '马耳他', 'flag': '🇲🇹', 'is_eu': True},
    '塞浦路斯': {'code': 'CY', 'name': '塞浦路斯', 'flag': '🇨🇾', 'is_eu': True},
    '冰岛': {'code': 'IS', 'name': '冰岛', 'flag': '🇮🇸', 'is_eu': False},
    '澳大利亚': {'code': 'AU', 'name': '澳大利亚', 'flag': '🇦🇺', 'is_eu': False},
    '墨西哥': {'code': 'MX', 'name': '墨西哥', 'flag': '🇲🇽', 'is_eu': False},
    '巴西': {'code': 'BR', 'name': '巴西', 'flag': '🇧🇷', 'is_eu': False},
    '新西兰': {'code': 'NZ', 'name': '新西兰', 'flag': '🇳🇿', 'is_eu': False},
}

with open('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/test_parse_wb.py', 'r', encoding='utf-8') as f:
    content = f.read()

# Extract raw_text
match = re.search(r'raw_text = """(.*?)"""', content, re.DOTALL)
if not match:
    print("Could not find raw_text")
    exit(1)

raw_text = match.group(1)

lines = raw_text.split('\n')
parsed_routes = []
current_route = None

# A stateful parser that tracks current country, product, code, transit, max_w, dims, zone
cur_country = ""
cur_product = ""
cur_code = ""
cur_transit = ""
cur_max_w = 30.0
cur_dims = ""
cur_zone = "" # for Australia zones
cur_tiers = []

def finish_current_route():
    global current_route, cur_country, cur_product, cur_code, cur_transit, cur_max_w, cur_dims, cur_zone, cur_tiers
    if cur_country and cur_tiers:
        c_info = COUNTRY_MAP.get(cur_country, {'code': cur_country, 'name': cur_country, 'flag': '🌐', 'is_eu': False})
        route_name = cur_product
        route_code = cur_code
        if cur_zone:
            route_name += f" ({cur_zone})"
            zone_num = re.search(r'\d+', cur_zone)
            if zone_num:
                route_code += f"-AU-Z{zone_num.group(0)}"
            else:
                route_code += f"-{cur_zone}"
        
        # Check if tax included
        is_tax = True if ("免税" in route_name or c_info['code'] in ['US', 'CA', 'AU', 'UK', 'CH', 'NO', 'MX', 'BR', 'NZ', 'IS']) else False
        
        parsed_routes.append({
            'carrier': '万邦速达',
            'name': route_name,
            'code': route_code,
            'country': c_info['code'],
            'country_name': cur_country,
            'attribute': 'battery',
            'coverage_type': 'nationwide',
            'is_tax_included': is_tax,
            'transit_days': cur_transit or '8-12工作日',
            'max_weight': cur_max_w,
            'max_dimensions': cur_dims or '60*40*40cm',
            'volumetric_factor': 6000,
            'tiers': list(cur_tiers)
        })
        cur_tiers = []

for line in lines:
    raw_l = line.rstrip()
    if not raw_l.strip():
        continue
    parts = raw_l.split('\t')
    # If the first non-empty column has a known country or looks like a country name
    # Let's inspect parts
    clean_parts = [p.strip() for p in parts]
    p0 = clean_parts[0] if len(clean_parts) > 0 else ""
    
    # Check if p0 is a country name
    if p0 in COUNTRY_MAP or (p0 and any(p0.startswith(c) for c in COUNTRY_MAP)):
        matched_c = p0
        for c in COUNTRY_MAP:
            if p0.startswith(c):
                matched_c = c
                break
        
        # If we already had a route going, finish it
        finish_current_route()
        cur_country = matched_c
        cur_product = clean_parts[1] if len(clean_parts) > 1 and clean_parts[1] else "万邦专线挂号含电"
        cur_code = clean_parts[2] if len(clean_parts) > 2 and clean_parts[2] else "EUSLR"
        cur_transit = clean_parts[3] if len(clean_parts) > 3 and clean_parts[3] else "8-12工作日"
        if '--' in cur_transit:
            cur_transit = cur_transit.replace('--', '-') + '工作日'
        elif '-' in cur_transit and not cur_transit.endswith('工作日'):
            cur_transit += '工作日'
            
        w_lim_str = clean_parts[4] if len(clean_parts) > 4 else "30"
        m_w = re.findall(r'(\d+(?:\.\d+)?)', w_lim_str)
        cur_max_w = float(m_w[-1]) if m_w else 30.0
        
        cur_dims = clean_parts[5] if len(clean_parts) > 5 else "60*40*40cm"
        cur_dims = cur_dims.replace('"', '').replace('\n', ' ')
        cur_zone = ""
        
        # Check tier in this row
        # Usually parts[6] is weight tier, parts[7] is rate, parts[8] is fee, parts[9] is remark
        weight_str = clean_parts[6] if len(clean_parts) > 6 else ""
        rate_str = clean_parts[7] if len(clean_parts) > 7 else ""
        fee_str = clean_parts[8] if len(clean_parts) > 8 else ""
        remark_str = clean_parts[9] if len(clean_parts) > 9 else ""
        
        # Check if remark has zone
        if "1区" in remark_str or "1区" in raw_l:
            cur_zone = "1区"
        elif "2区" in remark_str or "2区" in raw_l:
            cur_zone = "2区"
        elif "3区" in remark_str or "3区" in raw_l:
            cur_zone = "3区"
        elif "4区" in remark_str or "4区" in raw_l:
            cur_zone = "4区"
            
        w_match = re.search(r'([0-9.]+)[^0-9.]+([0-9.]+)', weight_str)
        if w_match and rate_str:
            try:
                min_w = float(w_match.group(1))
                max_w = float(w_match.group(2))
                rate = float(rate_str)
                fee = float(fee_str) if fee_str else 0.0
                cur_tiers.append({
                    'min_w': min_w,
                    'max_w': max_w,
                    'rate_per_kg': rate,
                    'fixed_fee': fee,
                    'min_bill_w': 0.05 if '50G' in remark_str or '50G' in raw_l else 0.03
                })
            except Exception as e:
                pass
    else:
        # Subsequent row (no country column, tab-indented)
        # Find weight, rate, fee in clean_parts
        # Check if zone change occurred in remark or anywhere
        zone_in_row = None
        for z in ["1区", "2区", "3区", "4区"]:
            if any(z in p for p in clean_parts):
                zone_in_row = z
                break
        
        if zone_in_row and zone_in_row != cur_zone:
            finish_current_route()
            cur_zone = zone_in_row
            
        # Look for weight match in any of the parts
        w_match = None
        rate = None
        fee = None
        min_bill_w = 0.03
        
        for idx, p in enumerate(clean_parts):
            if '50G' in p:
                min_bill_w = 0.05
            wm = re.search(r'^([0-9.]+)[^0-9.]+([0-9.]+)\s*K?G?$', p, re.IGNORECASE)
            if wm:
                w_match = wm
                # Following numeric parts are rate and fee
                for next_p in clean_parts[idx+1:]:
                    val_m = re.search(r'^([0-9]+(?:\.[0-9]+)?)$', next_p)
                    if val_m:
                        val = float(val_m.group(1))
                        if rate is None:
                            rate = val
                        elif fee is None:
                            fee = val
                            break
                break
                
        if w_match and rate is not None:
            min_w = float(w_match.group(1))
            max_w = float(w_match.group(2))
            cur_tiers.append({
                'min_w': min_w,
                'max_w': max_w,
                'rate_per_kg': rate,
                'fixed_fee': fee if fee is not None else 0.0,
                'min_bill_w': min_bill_w
            })

finish_current_route()

print(f"Total parsed routes: {len(parsed_routes)}")
for r in parsed_routes:
    print(f"[{r['country']}] {r['carrier']} - {r['name']} ({r['code']}): {len(r['tiers'])} tiers, transit: {r['transit_days']}, max_w: {r['max_weight']}")
