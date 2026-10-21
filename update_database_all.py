import json
import re

# Load existing initial_data.json
with open('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/initial_data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Comprehensive Country List
ALL_COUNTRIES = [
    # Top Cross-border Markets
    {"code": "US", "name": "美国", "flag": "🇺🇸", "is_eu": False},
    {"code": "UK", "name": "英国", "flag": "🇬🇧", "is_eu": False},
    {"code": "CA", "name": "加拿大", "flag": "🇨🇦", "is_eu": False},
    {"code": "AU", "name": "澳大利亚", "flag": "🇦🇺", "is_eu": False},
    {"code": "MX", "name": "墨西哥", "flag": "🇲🇽", "is_eu": False},
    {"code": "BR", "name": "巴西", "flag": "🇧🇷", "is_eu": False},
    {"code": "NZ", "name": "新西兰", "flag": "🇳🇿", "is_eu": False},
    # European Union (27 countries)
    {"code": "DE", "name": "德国", "flag": "🇩🇪", "is_eu": True},
    {"code": "FR", "name": "法国", "flag": "🇫🇷", "is_eu": True},
    {"code": "IT", "name": "意大利", "flag": "🇮🇹", "is_eu": True},
    {"code": "ES", "name": "西班牙", "flag": "🇪🇸", "is_eu": True},
    {"code": "NL", "name": "荷兰", "flag": "🇳🇱", "is_eu": True},
    {"code": "PL", "name": "波兰", "flag": "🇵🇱", "is_eu": True},
    {"code": "BE", "name": "比利时", "flag": "🇧🇪", "is_eu": True},
    {"code": "AT", "name": "奥地利", "flag": "🇦🇹", "is_eu": True},
    {"code": "CZ", "name": "捷克", "flag": "🇨🇿", "is_eu": True},
    {"code": "SE", "name": "瑞典", "flag": "🇸🇪", "is_eu": True},
    {"code": "DK", "name": "丹麦", "flag": "🇩🇰", "is_eu": True},
    {"code": "FI", "name": "芬兰", "flag": "🇫🇮", "is_eu": True},
    {"code": "IE", "name": "爱尔兰", "flag": "🇮🇪", "is_eu": True},
    {"code": "PT", "name": "葡萄牙", "flag": "🇵🇹", "is_eu": True},
    {"code": "HU", "name": "匈牙利", "flag": "🇭🇺", "is_eu": True},
    {"code": "SK", "name": "斯洛伐克", "flag": "🇸🇰", "is_eu": True},
    {"code": "RO", "name": "罗马尼亚", "flag": "🇷🇴", "is_eu": True},
    {"code": "BG", "name": "保加利亚", "flag": "🇧🇬", "is_eu": True},
    {"code": "HR", "name": "克罗地亚", "flag": "🇭🇷", "is_eu": True},
    {"code": "LT", "name": "立陶宛", "flag": "🇱🇹", "is_eu": True},
    {"code": "SI", "name": "斯洛文尼亚", "flag": "🇸🇮", "is_eu": True},
    {"code": "LV", "name": "拉脱维亚", "flag": "🇱🇻", "is_eu": True},
    {"code": "EE", "name": "爱沙尼亚", "flag": "🇪🇪", "is_eu": True},
    {"code": "LU", "name": "卢森堡", "flag": "🇱🇺", "is_eu": True},
    {"code": "CY", "name": "塞浦路斯", "flag": "🇨🇾", "is_eu": True},
    {"code": "MT", "name": "马耳他", "flag": "🇲🇹", "is_eu": True},
    {"code": "GR", "name": "希腊", "flag": "🇬🇷", "is_eu": True},
    # European Non-EU
    {"code": "CH", "name": "瑞士", "flag": "🇨🇭", "is_eu": False},
    {"code": "NO", "name": "挪威", "flag": "🇳🇴", "is_eu": False},
    {"code": "IS", "name": "冰岛", "flag": "🇮🇸", "is_eu": False},
    # Asian Key Markets
    {"code": "JP", "name": "日本", "flag": "🇯🇵", "is_eu": False},
    {"code": "KR", "name": "韩国", "flag": "🇰🇷", "is_eu": False},
    {"code": "SG", "name": "新加坡", "flag": "🇸🇬", "is_eu": False},
    {"code": "MY", "name": "马来西亚", "flag": "🇲🇾", "is_eu": False},
    {"code": "TH", "name": "泰国", "flag": "🇹🇭", "is_eu": False},
    {"code": "PH", "name": "菲律宾", "flag": "🇵🇭", "is_eu": False},
    {"code": "VN", "name": "越南", "flag": "🇻🇳", "is_eu": False},
    {"code": "IL", "name": "以色列", "flag": "🇮🇱", "is_eu": False},
    {"code": "SA", "name": "沙特阿拉伯", "flag": "🇸🇦", "is_eu": False},
    {"code": "AE", "name": "阿联酋", "flag": "🇦🇪", "is_eu": False},
    {"code": "CL", "name": "智利", "flag": "🇨🇱", "is_eu": False},
    {"code": "CO", "name": "哥伦比亚", "flag": "🇨🇴", "is_eu": False}
]

data['countries'] = ALL_COUNTRIES

# Run parser to get the 44 routes
import parse_master_table
new_wb_routes = parse_master_table.parsed_routes

print(f"Extracted {len(new_wb_routes)} routes from Wanb table.")

# Existing routes
existing_routes = data['routes']

# We want to merge new_wb_routes into existing_routes
# Key for uniqueness: carrier + code + country (or name + country + attribute)
for r in new_wb_routes:
    # check if route already exists
    matched_idx = -1
    for i, ex in enumerate(existing_routes):
        if ex.get('carrier') == r['carrier'] and ex.get('country') == r['country']:
            if ex.get('code', '').lower() == r.get('code', '').lower() or ex.get('name') == r.get('name'):
                matched_idx = i
                break
    
    route_obj = {
        'id': f"wb_{r['country'].lower()}_{r['code'].lower().replace('-', '_')}",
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
        # Overwrite existing
        existing_routes[matched_idx] = route_obj
        print(f"Overwrote existing: {route_obj['carrier']} - {route_obj['name']} ({route_obj['country']})")
    else:
        # Insert new
        existing_routes.append(route_obj)
        print(f"Added new: {route_obj['carrier']} - {route_obj['name']} ({route_obj['country']})")

data['routes'] = existing_routes

with open('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/initial_data.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"Done! Updated initial_data.json: {len(data['countries'])} countries, {len(data['routes'])} routes.")
