const fs = require('fs');

const initialData = JSON.parse(fs.readFileSync('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/initial_data.json', 'utf8'));
const countries = initialData.countries;

const countryByName = {};
countries.forEach(c => {
  countryByName[c.name] = c;
});

function normalizeWeight(wStr) {
  if (!wStr) return null;
  const s = wStr.replace(/＜/g, '<').replace(/≤/g, '<=').replace(/KG/gi, '').trim();
  const m1 = s.match(/([0-9.]+)\s*<\s*W?\s*<=\s*([0-9.]+)/i);
  if (m1) return [parseFloat(m1[1]), parseFloat(m1[2])];
  const m2 = s.match(/([0-9.]+)\s*[-~至到]\s*([0-9.]+)/);
  if (m2) return [parseFloat(m2[1]), parseFloat(m2[2])];
  const m3 = s.match(/<=\s*([0-9.]+)/);
  if (m3) return [0.0, parseFloat(m3[1])];
  return null;
}

function parseUniversalMasterTable(text, defaultCarrier = '云途物流', defaultAttr = 'general', taxMode = 'not_tax_included') {
  const lines = text.trim().split('\n');
  const headerCol = {};

  // 1. Scan for header line
  for (let i = 0; i < Math.min(lines.length, 12); i++) {
    const rawL = lines[i].trim();
    if (rawL.includes('国家') && (rawL.includes('运费') || rawL.includes('公斤重') || rawL.includes('重量'))) {
      const parts = lines[i].split('\t').map(p => p.trim());
      parts.forEach((p, idx) => {
        if (p.includes('国家')) headerCol.country = idx;
        else if (p.includes('时效')) headerCol.transit = idx;
        else if (p.includes('分区')) headerCol.zone = idx;
        else if (p.includes('重量') && p.includes('段')) headerCol.weight = idx;
        else if (p.includes('重量') && !('weight' in headerCol)) headerCol.weight = idx;
        else if (p.includes('最低') || p.includes('起重')) headerCol.min_bill = idx;
        else if (p.includes('运费') || p.includes('公斤重')) headerCol.rate = idx;
        else if (p.includes('挂号') || p.includes('操作费')) headerCol.fee = idx;
        else if (p.includes('产品代码') || p.includes('代码')) headerCol.code = idx;
        else if (p.includes('产品名称') || p.includes('产品')) headerCol.product = idx;
        else if (p.includes('备注')) headerCol.remark = idx;
      });
      break;
    }
  }

  const results = [];
  let curCountryName = '';
  let curZone = '';
  let curTransit = '8-12工作日';
  let curCode = 'THPHR';
  let curProduct = '全球专线挂号（特惠普货）';
  let curTiers = [];

  function finishRoute() {
    if (curCountryName && curTiers.length > 0) {
      let cInfo = countryByName[curCountryName];
      if (!cInfo) {
        cInfo = { code: curCountryName.slice(0, 3).toUpperCase(), name: curCountryName, flag: '🌐', is_eu: false };
      }

      const isEu = !!cInfo.is_eu;
      let isTax = false;
      if (!isEu) {
        // Non-EU countries do not have EU 3-euro customs tax
        isTax = true;
      } else {
        if (taxMode === 'tax_included') {
          isTax = true;
        } else if (taxMode === 'not_tax_included') {
          isTax = false;
        } else {
          const low = (curProduct + ' ' + curCode).toLowerCase();
          const taxKeywords = ['包税', '免税', '含税', '包关税', '包3欧', 'ddp', '双清', '优选', '保税', '-p', 'plus'];
          isTax = taxKeywords.some(k => low.includes(k)) || (low.includes('包') && (low.includes('税') || low.includes('关税')));
        }
      }

      let rName = curProduct;
      let rCode = curCode;
      if (curZone) {
        rName += ` (${curZone})`;
        const zM = curZone.match(/\d+/);
        rCode += zM ? `-Z${zM[0]}` : `-${curZone}`;
      }

      const maxW = Math.max(...curTiers.map(t => t.max_w));
      results.push({
        carrier: defaultCarrier,
        name: rName,
        code: rCode,
        country: cInfo.code,
        country_name: curCountryName,
        flag: cInfo.flag || '🌐',
        is_eu: isEu,
        is_tax_included: isTax,
        transit_days: curTransit,
        max_weight: maxW,
        attribute: defaultAttr,
        coverage_type: 'nationwide',
        volumetric_factor: 6000,
        tiers: [...curTiers]
      });
      curTiers = [];
    }
  }

  for (let line of lines) {
    const rawL = line.trim();
    if (!rawL) continue;

    // Title / banner scanning
    if (rawL.includes('产品代码') || rawL.includes('国家/地区') || rawL.includes('生效时间')) {
      const pm = rawL.match(/产品代码[：:]\s*([A-Za-z0-9_-]+)/);
      if (pm) curCode = pm[1];
      const pnm = rawL.match(/(云途[^\t\n"]+|万邦[^\t\n"]+|[^\t\n"]+专线[^\t\n"]+)/);
      if (pnm) curProduct = pnm[0].trim();
      continue;
    }

    const parts = line.split('\t').map(p => p.trim().replace(/"/g, ''));
    const p0 = parts[0] || '';

    let rowCountry = null;
    if (p0) {
      if (countryByName[p0]) {
        rowCountry = p0;
      } else {
        for (let cn of Object.keys(countryByName)) {
          if (p0 === cn || p0.startsWith(cn)) {
            rowCountry = cn;
            break;
          }
        }
      }
      if (!rowCountry && p0.length >= 2 && !/[0-9<>=≤\-]/.test(p0) && !p0.includes('工作日')) {
        rowCountry = p0;
      }
    }

    let rowZone = '';
    if ('zone' in headerCol && parts.length > headerCol.zone) {
      rowZone = parts[headerCol.zone];
    } else if (parts.length > 2 && ['西马', '东马', '1区', '2区', '3区', '4区', '5区', '6区'].includes(parts[2])) {
      rowZone = parts[2];
    }

    // Check if new country or zone
    if (rowCountry && (rowCountry !== curCountryName || (rowZone && rowZone !== curZone))) {
      finishRoute();
      curCountryName = rowCountry;
      curZone = rowZone;
      if ('transit' in headerCol && parts.length > headerCol.transit && parts[headerCol.transit]) {
        curTransit = parts[headerCol.transit];
      } else if (parts.length > 1 && parts[1].includes('工作日')) {
        curTransit = parts[1];
      }
    }

    // Extract tier
    let wPart = '';
    let rateVal = null;
    let feeVal = null;
    let minBillW = 0.03;

    if ('weight' in headerCol && parts.length > headerCol.weight) {
      wPart = parts[headerCol.weight];
    }
    if ('rate' in headerCol && parts.length > headerCol.rate) {
      const v = parseFloat(parts[headerCol['rate']]);
      if (!isNaN(v)) rateVal = v;
    }
    if ('fee' in headerCol && parts.length > headerCol.fee) {
      const v = parseFloat(parts[headerCol['fee']]);
      if (!isNaN(v)) feeVal = v;
    }
    if ('min_bill' in headerCol && parts.length > headerCol.min_bill && parts[headerCol.min_bill]) {
      const v = parseFloat(parts[headerCol['min_bill']]);
      if (!isNaN(v)) minBillW = v;
    }

    // Fallback if not mapped
    if (rateVal === null || !wPart) {
      for (let idx = 0; idx < parts.length; idx++) {
        const p = parts[idx];
        const nw = normalizeWeight(p);
        if (nw) {
          wPart = p;
          for (let j = idx + 1; j < parts.length; j++) {
            const val = parseFloat(parts[j]);
            if (!isNaN(val)) {
              if (rateVal === null) rateVal = val;
              else if (feeVal === null) {
                feeVal = val;
                break;
              }
            }
          }
          break;
        }
      }
    }

    const normW = normalizeWeight(wPart);
    if (normW && rateVal !== null) {
      curTiers.push({
        min_w: normW[0],
        max_w: normW[1],
        rate_per_kg: rateVal,
        fixed_fee: feeVal !== null ? feeVal : 0.0,
        min_bill_w: minBillW
      });
    }
  }

  finishRoute();
  return results;
}

// Test with YunExpress text
const pyFile = fs.readFileSync('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/test_parse_yun途.py', 'utf8');
const match = pyFile.match(/yun_text = """(.*?)"""/s);
if (match) {
  const routes = parseUniversalMasterTable(match[1], '云途物流', 'general', 'not_tax_included');
  console.log(`Universal JS parser: parsed ${routes.length} routes from YunExpress!`);
  
  // Check Saudi Arabia
  const sa = routes.find(r => r.country === 'SA');
  console.log(`Saudi Arabia: country=${sa.country}, name=${sa.country_name}, is_eu=${sa.is_eu}, is_tax_included=${sa.is_tax_included}`);
  
  // Check USA
  const us = routes.find(r => r.country === 'US');
  console.log(`USA: tiers count = ${us.tiers.length}, first tier = ${JSON.stringify(us.tiers[0])}`);
  
  // Check Germany
  const de = routes.find(r => r.country === 'DE');
  console.log(`Germany: is_eu=${de.is_eu}, is_tax_included=${de.is_tax_included}, tiers count = ${de.tiers.length}`);
}
const pyFileWb = fs.readFileSync('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/test_parse_wb.py', 'utf8');
const matchWb = pyFileWb.match(/raw_text = """(.*?)"""/s);
if (matchWb) {
  const routesWb = parseUniversalMasterTable(matchWb[1], '万邦速达', 'battery', 'not_tax_included');
  console.log(`Universal JS parser: parsed ${routesWb.length} routes from Wanb Express!`);
  const usWb = routesWb.find(r => r.country === 'US');
  console.log(`Wanb USA: tiers count = ${usWb.tiers.length}, first tier = ${JSON.stringify(usWb.tiers[0])}`);
}
