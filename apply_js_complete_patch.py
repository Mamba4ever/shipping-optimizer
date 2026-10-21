import json
import re
from test_js_parser_py import parse_table
from update_with_js_data import us_table_text, eu_table_text

def main():
    # 1. Parse both tables
    us_routes = parse_table(us_table_text, '极速国际')
    eu_routes = parse_table(eu_table_text, '极速国际')
    all_new_js_routes = us_routes + eu_routes

    print(f"Generated {len(all_new_js_routes)} authoritative JS Express routes.")

    # 2. Update initial_data.json
    with open('initial_data.json', 'r', encoding='utf-8') as f:
        data = json.load(f)

    # Filter out old placeholder dropshipping-11 routes for DE/FR
    existing_routes = data.get('routes', [])
    filtered_routes = []
    for r in existing_routes:
        # Keep non-JS routes or routes that do not collide
        if r.get('carrier') in ['急速国际', '极速国际', '极速LT']:
            code = r.get('code', '')
            if 'dropshipping-11' in code or code == 'JS-US-ZIP':
                continue # replace with real authoritative routes
        filtered_routes.append(r)

    # Add unique IDs to new JS routes
    for idx, r in enumerate(all_new_js_routes):
        cntry = r['country'].lower()
        code_slug = re.sub(r'[^a-zA-Z0-9]', '_', r['code']).lower()
        r['id'] = f"js_{cntry}_{r['attribute']}_{code_slug}_{idx}"
        filtered_routes.append(r)

    data['routes'] = filtered_routes

    # Ensure cosmetic and sensitive attributes exist in SEED attributes
    attr_ids = [a['id'] for a in data.get('attributes', [])]
    if 'cosmetics' not in attr_ids:
        data['attributes'].append({'id': 'cosmetics', 'name': '化妆品', 'desc': '膏体/液体/粉末'})
    if 'sensitive' not in attr_ids:
        data['attributes'].append({'id': 'sensitive', 'name': '敏感品', 'desc': '特殊敏感货物'})

    with open('initial_data.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("Updated initial_data.json with authoritative JS routes.")

    # 3. Read index.html
    with open('index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    # Update SEED_DATA in index.html
    seed_json_str = json.dumps(data, ensure_ascii=False)
    seed_start = 'const SEED_DATA = '
    seed_end = ';\n\n    // 内置万邦整表测试范例文本'
    idx1 = html.find(seed_start)
    assert idx1 != -1, 'seed_start not found'
    idx2 = html.find(seed_end, idx1)
    assert idx2 != -1, 'seed_end not found'
    html = html[:idx1 + len(seed_start)] + seed_json_str + html[idx2:]

    # 4. Update PRESET_PARTNERS under 极速国际
    old_js_preset = re.search(r'\{\s*name:\s*[\'"]极速国际[\'"],\s*icon:\s*[\'"]⚡[\'"],\s*channels:\s*\[[\s\S]*?\]\s*\}', html)
    assert old_js_preset, 'old_js_preset not found'

    new_js_preset = """{
            name: '极速国际',
            icon: '⚡',
            channels: [
              { name: '极速美国-JS02-邮编普货', code: 'JS02-邮编普货', attribute: 'general', tax: 'not_tax_included', factor: 8000, coverage_type: 'commercial_zip' },
              { name: '极速美国-JS02-邮编带电', code: 'JS02-邮编带电', attribute: 'battery', tax: 'not_tax_included', factor: 8000, coverage_type: 'commercial_zip' },
              { name: '极速美国-JS02-邮编敏感货', code: 'JS02-邮编敏感货', attribute: 'sensitive', tax: 'not_tax_included', factor: 8000, coverage_type: 'commercial_zip' },
              { name: '极速美国-JS11-普货(全网统派)', code: 'JS11-普货', attribute: 'general', tax: 'not_tax_included', factor: 8000, coverage_type: 'nationwide' },
              { name: '极速美国-JS11-带电(全网统派)', code: 'JS11-带电', attribute: 'battery', tax: 'not_tax_included', factor: 8000, coverage_type: 'nationwide' },
              { name: '极速美国-JS02-敏感货(全网统派)', code: 'JS02-敏感货', attribute: 'sensitive', tax: 'not_tax_included', factor: 8000, coverage_type: 'nationwide' },
              { name: '极速欧洲-JS11-普货(包税)', code: 'JS11-普货', attribute: 'general', tax: 'tax_included', factor: 8000, coverage_type: 'nationwide' },
              { name: '极速欧洲-JS11-带电(包税)', code: 'JS11-带电', attribute: 'battery', tax: 'tax_included', factor: 8000, coverage_type: 'nationwide' },
              { name: '极速欧洲-JS11-化妆品(包税)', code: 'JS11-化妆品', attribute: 'cosmetics', tax: 'tax_included', factor: 8000, coverage_type: 'nationwide' },
              { name: '极速欧洲-JS11-敏感货(包税)', code: 'JS11-敏感货', attribute: 'sensitive', tax: 'tax_included', factor: 8000, coverage_type: 'nationwide' }
            ]
          }"""

    html = html[:old_js_preset.start()] + new_js_preset + html[old_js_preset.end():]

    # 5. Update parseUniversalRaw in index.html with enhanced implementation
    parse_start_str = '        // 通用核心大表解析函数 (供合作货代更新与新货代沙盘通用复用)'
    parse_end_str = '        const parseSandboxTable = () => {'
    p1 = html.find(parse_start_str)
    assert p1 != -1, 'parse_start_str not found'
    p2 = html.find(parse_end_str, p1)
    assert p2 != -1, 'parse_end_str not found'

    # Enhanced JavaScript implementation for parseUniversalRaw

    enhanced_parser_js = '''        // 通用核心大表解析函数 (供合作货代更新与新货代沙盘通用复用，深度适配云途、万邦、极速等所有货代格式)
        const parseUniversalRaw = (rawText, defaultCarrier, defaultAttr, defaultTaxMode, defaultFactor, defaultRemark, defaultCode) => {
          if (!rawText.trim()) return [];

          // 清理 CSV / TSV 引号内的换行符，防止多行表头错乱
          let cleanText = rawText.replace(/\"([^\"]*)\"/g, (match, p1) => {
            return '\"' + p1.replace(/[\\r\\n]+/g, ' ') + '\"';
          });

          const lines = cleanText.trim().split('\\n');

          let detectedFactor = null;
          let detectedRemark = '';

          for (let i = lines.length - 1; i >= 0; i--) {
            const line = lines[i].replace(/[\\\"\\']/g, '').trim();
            if (!line) continue;

            if (!detectedFactor) {
              const fm = line.match(/(?:计[抛泡]|泡重|材积|体积|抛比|除以)[^\\d]*?(\\d{4,5})/i) || line.match(/[/／]\\s*(\\d{4,5})/);
              if (fm) detectedFactor = parseInt(fm[1], 10);
            }

            if (!detectedRemark) {
              const rm = line.match(/(?:备注|注意|说明|走货属性|走货提示|温馨提示|提示)[：:\\s]*(.*)/);
              if (rm && rm[1].trim()) detectedRemark = rm[1].trim();
              else if (line.includes('只接') || line.includes('不接') || line.includes('可接') || line.includes('包装') || line.includes('清关')) {
                if (!line.includes('\\t') && !/[0-9.]+\\s*[-~<]\\s*[0-9.]+/.test(line)) {
                  detectedRemark = line;
                }
              }
            }
          }

          const currentVolFactor = detectedFactor || defaultFactor || 8000;
          const currentRemark = detectedRemark || defaultRemark || '';

          // 核心表头智能自动探测器（支持各种列名顺序与别名）
          const headerMap = {};
          for (let i = 0; i < Math.min(lines.length, 15); i++) {
            const rawL = lines[i].replace(/[\\\"\\']/g, '').trim();
            const parts = rawL.split('\\t').map(p => p.trim());
            const pStr = parts.join(' ');
            if ((pStr.includes('国家') || pStr.includes('地区')) && (pStr.includes('运费') || pStr.includes('公斤重') || pStr.includes('重量') || pStr.includes('价格') || pStr.includes('操作费'))) {
              parts.forEach((col, idx) => {
                const c = col.replace(/\\s+/g, '');
                if ((c.includes('国家') || c.includes('地区')) && !('country' in headerMap)) headerMap.country = idx;
                else if (c.includes('时效') && !('transit' in headerMap)) headerMap.transit = idx;
                else if (c.includes('分区') && !('zone' in headerMap)) headerMap.zone = idx;
                else if (c.includes('尺寸') && !('dims' in headerMap)) headerMap.dims = idx;
                else if ((c.includes('产品代码') || c.includes('渠道代码') || (c.includes('代码') && !('code' in headerMap)))) headerMap.code = idx;
                else if ((c.includes('产品名称') || c.includes('渠道名称') || (c.includes('产品') && !c.includes('属性') && !('product' in headerMap)))) headerMap.product = idx;
                else if ((c.includes('产品属性') || c.includes('货品属性') || c === '属性') && !('attr' in headerMap)) headerMap.attr = idx;
                else if ((c.includes('操作费') || c.includes('挂号') || c.includes('固定费')) && !('fee' in headerMap)) headerMap.fee = idx;
                else if ((c.includes('运费') || c.includes('公斤重')) && !('rate' in headerMap)) headerMap.rate = idx;
                else if ((c.includes('最低') || c.includes('起重')) && !('min_bill' in headerMap)) headerMap.min_bill = idx;
                else if (c.includes('备注') || c.includes('说明')) headerMap.remark = idx;
              });

              // 识别重量段列与限重列（解决极速表格中“重量限制(KG)”为阶梯列的问题）
              let weightCol = -1;
              let maxWCol = -1;
              parts.forEach((col, idx) => {
                const c = col.replace(/\\s+/g, '');
                if (c.includes('重量段')) weightCol = idx;
              });

              parts.forEach((col, idx) => {
                const c = col.replace(/\\s+/g, '');
                if (c.includes('重量') || c.includes('weight') || c.toLowerCase().includes('kg')) {
                  if (idx === headerMap.rate || idx === headerMap.fee || idx === headerMap.transit) return;
                  if (weightCol !== -1) {
                    if (idx !== weightCol && (c.includes('限制') || c.includes('限重'))) maxWCol = idx;
                  } else {
                    weightCol = idx;
                  }
                }
              });

              if (weightCol !== -1) headerMap.weight = weightCol;
              if (maxWCol !== -1) headerMap.max_w = maxWCol;
              break;
            }
          }

          // 万邦整表等无独立国家表头的传统兜底
          if (!('country' in headerMap)) {
            let isWanb = false;
            for (let i = 0; i < Math.min(lines.length, 10); i++) {
              const p = lines[i].split('\\t');
              if (p.length > 5 && (p[5].includes('cm') || p[5].includes('*'))) {
                isWanb = true;
                break;
              }
            }
            if (isWanb) {
              headerMap.country = 0; headerMap.product = 1; headerMap.code = 2; headerMap.transit = 3; headerMap.max_w = 4; headerMap.dims = 5; headerMap.weight = 6; headerMap.rate = 7; headerMap.fee = 8;
            } else {
              headerMap.country = 0; headerMap.transit = 1; headerMap.zone = 2; headerMap.weight = 3; headerMap.min_bill = 5; headerMap.rate = 6; headerMap.fee = 7;
            }
          }

          // 全表特征识别：是否整表包含欧盟包税 (BS) 标识
          const rawLower = rawText.toLowerCase();
          const tableHasEuTax = rawLower.includes('欧盟bs') || rawLower.includes('价格已包含关税') || rawLower.includes('已包含关税') || rawLower.includes('包税');

          const results = [];
          let curCName = '';
          let curZone = '';
          let curTransit = '6-12工作日';
          let curCode = defaultCode || (defaultCarrier.includes('云途') ? 'THPHR' : 'EXP-SL');
          let curProduct = '';
          let curAttrVal = '';
          let curMaxW = 30.0;
          let curDims = '60*40*40cm';
          let curLineRemark = '';
          let curTiers = [];

          const finishRoute = () => {
            if (curCName && curTiers.length > 0) {
              let cInfo = countries.value.find(c => c.name === curCName || c.code === curCName);
              if (!cInfo) {
                cInfo = { code: curCName.slice(0, 3).toUpperCase(), name: curCName, flag: '🌐', is_eu: false };
                countries.value.push(cInfo);
              }

              const isEu = !!cInfo.is_eu;
              let isTax = false;
              if (!isEu) {
                isTax = true; // 非欧盟默认无需+3欧
              } else {
                // 先检测表级与线路级强特征（如标题含欧盟BS/包税，或备注说明含"价格已包含关税"）
                const low = (curProduct + ' ' + curCode + ' ' + curLineRemark + ' ' + (tableHasEuTax ? '包税 欧盟bs 价格已包含关税' : '')).toLowerCase();
                const taxKeywords = ['包税', '免税', '含税', '包关税', '包3欧', 'ddp', '双清', '优选', '保税', '-p', 'plus', 'bs', '欧盟bs', '包含关税', '已包含关税'];
                const explicitlyTaxIncluded = taxKeywords.some(k => low.includes(k)) || (low.includes('包') && (low.includes('税') || low.includes('关税')));

                if (explicitlyTaxIncluded) {
                  isTax = true;
                } else if (defaultTaxMode === 'tax_included') {
                  isTax = true;
                } else {
                  isTax = false;
                }
              }

              let rName = curProduct;
              let rCode = curCode;
              if (!rName) {
                if (rCode) {
                  rName = normalizeCarrier(defaultCarrier) + '-' + rCode;
                } else {
                  rName = defaultCarrier + '标准专线';
                }
              }

              if (curZone) {
                rName += ` (${curZone})`;
                const zm = curZone.match(/\\d+/);
                rCode += zm ? `-Z${zm[0]}` : `-${curZone}`;
              }

              const calcMaxW = Math.max(...curTiers.map(t => t.max_w));

              // 智能识别覆盖范围：美国商派/精选邮编(commercial_zip) vs 商派PLUS(commercial_plus) vs 全美统派(nationwide)
              let coverageType = 'nationwide';
              const fullStr = (rName + ' ' + rCode + ' ' + (curLineRemark || '') + ' ' + (currentRemark || '')).toLowerCase();
              if (cInfo.code === 'US') {
                if (fullStr.includes('plus') || fullStr.includes('zip-14') || fullStr.includes('扩展商派')) {
                  coverageType = 'commercial_plus';
                } else if (fullStr.includes('邮编') || fullStr.includes('部分邮编') || fullStr.includes('商派') || fullStr.includes('zip') || fullStr.includes('ythdd')) {
                  coverageType = 'commercial_zip';
                } else {
                  // JS11 或无邮编字样的，为混合派送全区域覆盖
                  coverageType = 'nationwide';
                }
              }

              // 智能识别货物属性
              let routeAttr = defaultAttr || 'general';
              const attrCheck = (curAttrVal + ' ' + fullStr).toLowerCase();
              if (attrCheck.includes('化妆品') || attrCheck.includes('膏体') || attrCheck.includes('液体')) {
                routeAttr = 'cosmetics';
              } else if (attrCheck.includes('敏感') || attrCheck.includes('sensitive')) {
                routeAttr = 'sensitive';
              } else if (attrCheck.includes('带电') || attrCheck.includes('含电') || attrCheck.includes('battery')) {
                routeAttr = 'battery';
              } else if (attrCheck.includes('服装') || attrCheck.includes('纺织')) {
                routeAttr = 'clothing';
              } else if (attrCheck.includes('仿牌')) {
                routeAttr = 'imitation';
              } else if (attrCheck.includes('普货') || attrCheck.includes('普通') || attrCheck.includes('general')) {
                routeAttr = 'general';
              }

              const effectiveRemark = curLineRemark || currentRemark;

              results.push({
                carrier: normalizeCarrier(defaultCarrier),
                name: rName,
                code: rCode,
                country: cInfo.code,
                country_name: curCName,
                flag: cInfo.flag || '🌐',
                is_eu: isEu,
                is_tax_included: isTax,
                transit_days: curTransit,
                max_weight: Math.max(curMaxW, calcMaxW),
                max_dimensions: curDims,
                volumetric_factor: currentVolFactor,
                remark: effectiveRemark,
                notes: effectiveRemark,
                attribute: routeAttr,
                coverage_type: coverageType,
                tiers: [...curTiers]
              });
              curTiers = [];
              curLineRemark = '';
              curAttrVal = '';
            }
          };

          for (const line of lines) {
            const rawL = line.trim();
            if (!rawL || rawL.includes('国家/地区') || rawL.includes('进位制') || rawL.includes('产品代码') || rawL.includes('生效时间') || rawL.startsWith('JS11-普货（欧盟BS）')) {
              const pm = rawL.match(/产品代码[：:]\\s*([A-Za-z0-9_-]+)/);
              if (pm) curCode = pm[1];
              const pnm = rawL.match(/([^\\t\\n\\\"]+专线[^\\t\\n\\\"]+|[^\\t\\n\\\"]+特惠[^\\t\\n\\\"]+)/);
              if (pnm) curProduct = pnm[0].trim();
              continue;
            }

            if (/(?:计[抛泡]|泡重|材积|体积重|除以\\s*\\d{4}|走货属性|温馨提示)/.test(rawL)) continue;

            const parts = line.split('\\t').map(p => p.trim().replace(/[\\\"\\']/g, ''));
            const p0 = parts[headerMap.country !== undefined ? headerMap.country : 0] || '';

            let rowCountry = null;
            if (p0) {
              const exact = countries.value.find(c => c.name === p0 || c.code === p0);
              if (exact) rowCountry = exact.name;
              else {
                for (const c of countries.value) {
                  if (p0 === c.name || p0.startsWith(c.name)) {
                    rowCountry = c.name;
                    break;
                  }
                }
              }
              if (!rowCountry && p0.length >= 2 && !/[0-9<>=≤\\-]/.test(p0) && !p0.includes('工作日') && !p0.includes('自然日')) {
                rowCountry = p0;
              }
            }

            let rowZone = '';
            const zCol = headerMap.zone;
            if (zCol !== undefined && parts.length > zCol) rowZone = parts[zCol];
            else if (parts.length > 2 && ['西马', '东马', '1区', '2区', '3区', '4区', '5区', '6区'].includes(parts[2])) {
              rowZone = parts[2];
            }

            let rowCode = '';
            if (headerMap.code !== undefined && parts.length > headerMap.code && parts[headerMap.code]) {
              rowCode = parts[headerMap.code];
            }

            let rowProduct = '';
            if (headerMap.product !== undefined && parts.length > headerMap.product && parts[headerMap.product]) {
              rowProduct = parts[headerMap.product];
            }

            // 核心换线判断：国家改变、分区改变、渠道代码改变、产品名称改变，均代表开启一条新线路
            const isNewRouteBoundary = rowCountry && (
              rowCountry !== curCName ||
              (rowZone && rowZone !== curZone) ||
              (rowCode && rowCode !== curCode) ||
              (rowProduct && rowProduct !== curProduct)
            );

            if (isNewRouteBoundary) {
              finishRoute();
              curCName = rowCountry;
              curZone = rowZone;

              const tCol = headerMap.transit;
              if (tCol !== undefined && parts.length > tCol && parts[tCol]) curTransit = parts[tCol];
              else if (parts.length > 1 && (parts[1].includes('工作日') || parts[1].includes('自然日'))) curTransit = parts[1];

              if (rowProduct) curProduct = rowProduct;
              else if (rowCode) curProduct = normalizeCarrier(defaultCarrier) + '-' + rowCode;

              if (rowCode) curCode = rowCode;

              if (headerMap.dims !== undefined && parts.length > headerMap.dims && parts[headerMap.dims]) curDims = parts[headerMap.dims];
              if (headerMap.max_w !== undefined && parts.length > headerMap.max_w && parts[headerMap.max_w]) {
                const mwMatches = parts[headerMap.max_w].match(/(\\d+(?:\\.\\d+)?)/g);
                if (mwMatches) curMaxW = parseFloat(mwMatches[mwMatches.length - 1]);
              }
              if (headerMap.remark !== undefined && parts.length > headerMap.remark && parts[headerMap.remark]) {
                curLineRemark = parts[headerMap.remark];
              }
              if (headerMap.attr !== undefined && parts.length > headerMap.attr && parts[headerMap.attr]) {
                curAttrVal = parts[headerMap.attr];
              }
            }

            let wVal = null;
            const wCol = headerMap.weight;
            if (wCol !== undefined && parts.length > wCol) wVal = normalizeW(parts[wCol]);

            let rateVal = null;
            const rCol = headerMap.rate;
            if (rCol !== undefined && parts.length > rCol) {
              const rv = parseFloat(parts[rCol]);
              if (!isNaN(rv)) rateVal = rv;
            }

            let feeVal = null;
            const fCol = headerMap.fee;
            if (fCol !== undefined && parts.length > fCol) {
              const fv = parseFloat(parts[fCol]);
              if (!isNaN(fv)) feeVal = fv;
            }

            let minBVal = 0.03;
            const mbCol = headerMap.min_bill;
            if (mbCol !== undefined && parts.length > mbCol && parts[mbCol]) {
              const mbv = parseFloat(parts[mbCol]);
              if (!isNaN(mbv)) minBVal = mbv;
            }
            // 自动检测 50g 起重标识或阶梯首段 0.05
            if (wVal && wVal[0] === 0.05) minBVal = 0.05;
            if (parts.some(p => /50\\s*g/i.test(p)) || curLineRemark.includes('50G') || curLineRemark.includes('50g')) {
              minBVal = 0.05;
            }

            if (!wVal || rateVal === null) {
              for (let idx = 0; idx < parts.length; idx++) {
                if (idx === headerMap.transit) continue; // 绝不把时效列误认作重量！
                const p = parts[idx];
                const nw = normalizeW(p);
                if (nw && !p.includes('cm') && !p.includes('*')) {
                  wVal = nw;
                  break;
                }
              }
            }

            if (wVal && rateVal !== null) {
              curTiers.push({
                min_w: wVal[0],
                max_w: wVal[1],
                rate_per_kg: rateVal,
                fixed_fee: feeVal !== null ? feeVal : 0.0,
                min_bill_w: minBVal
              });
            }
          }

          finishRoute();
          return results;
        };

'''
    html = html[:p1] + enhanced_parser_js + html[p2:]

    # Write updated index.html
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(html)

    print("Successfully updated index.html with enhanced universal parser & presets!")

if __name__ == '__main__':
    main()
