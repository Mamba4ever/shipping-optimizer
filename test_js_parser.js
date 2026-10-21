const fs = require('fs');

const COUNTRY_MAP = {
  '美国': { code: 'US', name: '美国', flag: '🇺🇸', is_eu: false },
  '英国': { code: 'UK', name: '英国', flag: '🇬🇧', is_eu: false },
  '德国': { code: 'DE', name: '德国', flag: '🇩🇪', is_eu: true },
  '法国': { code: 'FR', name: '法国', flag: '🇫🇷', is_eu: true },
  '意大利': { code: 'IT', name: '意大利', flag: '🇮🇹', is_eu: true },
  '西班牙': { code: 'ES', name: '西班牙', flag: '🇪🇸', is_eu: true },
  '加拿大': { code: 'CA', name: '加拿大', flag: '🇨🇦', is_eu: false },
  '波兰': { code: 'PL', name: '波兰', flag: '🇵🇱', is_eu: true },
  '葡萄牙': { code: 'PT', name: '葡萄牙', flag: '🇵🇹', is_eu: true },
  '比利时': { code: 'BE', name: '比利时', flag: '🇧🇪', is_eu: true },
  '荷兰': { code: 'NL', name: '荷兰', flag: '🇳🇱', is_eu: true },
  '奥地利': { code: 'AT', name: '奥地利', flag: '🇦🇹', is_eu: true },
  '捷克': { code: 'CZ', name: '捷克', flag: '🇨🇿', is_eu: true },
  '斯洛伐克': { code: 'SK', name: '斯洛伐克', flag: '🇸🇰', is_eu: true },
  '匈牙利': { code: 'HU', name: '匈牙利', flag: '🇭🇺', is_eu: true },
  '芬兰': { code: 'FI', name: '芬兰', flag: '🇫🇮', is_eu: true },
  '克罗地亚': { code: 'HR', name: '克罗地亚', flag: '🇭🇷', is_eu: true },
  '立陶宛': { code: 'LT', name: '立陶宛', flag: '🇱🇹', is_eu: true },
  '卢森堡': { code: 'LU', name: '卢森堡', flag: '🇱🇺', is_eu: true },
  '拉脱维亚': { code: 'LV', name: '拉脱维亚', flag: '🇱🇻', is_eu: true },
  '斯洛文尼亚': { code: 'SI', name: '斯洛文尼亚', flag: '🇸🇮', is_eu: true },
  '保加利亚': { code: 'BG', name: '保加利亚', flag: '🇧🇬', is_eu: true },
  '罗马尼亚': { code: 'RO', name: '罗马尼亚', flag: '🇷🇴', is_eu: true },
  '丹麦': { code: 'DK', name: '丹麦', flag: '🇩🇰', is_eu: true },
  '瑞典': { code: 'SE', name: '瑞典', flag: '🇸🇪', is_eu: true },
  '爱尔兰': { code: 'IE', name: '爱尔兰', flag: '🇮🇪', is_eu: true },
  '希腊': { code: 'GR', name: '希腊', flag: '🇬🇷', is_eu: true },
  '瑞士': { code: 'CH', name: '瑞士', flag: '🇨🇭', is_eu: false },
  '挪威': { code: 'NO', name: '挪威', flag: '🇳🇴', is_eu: false },
  '爱沙尼亚': { code: 'EE', name: '爱沙尼亚', flag: '🇪🇪', is_eu: true },
  '马耳他': { code: 'MT', name: '马耳他', flag: '🇲🇹', is_eu: true },
  '塞浦路斯': { code: 'CY', name: '塞浦路斯', flag: '🇨🇾', is_eu: true },
  '冰岛': { code: 'IS', name: '冰岛', flag: '🇮🇸', is_eu: false },
  '澳大利亚': { code: 'AU', name: '澳大利亚', flag: '🇦🇺', is_eu: false },
  '墨西哥': { code: 'MX', name: '墨西哥', flag: '🇲🇽', is_eu: false },
  '巴西': { code: 'BR', name: '巴西', flag: '🇧🇷', is_eu: false },
  '新西兰': { code: 'NZ', name: '新西兰', flag: '🇳🇿', is_eu: false }
};

function parseMultiCountrySheet(text, defaultCarrier = '万邦速达', defaultAttribute = 'battery') {
  const lines = text.split('\n');
  const parsedRoutes = [];
  
  let curCountry = '';
  let curProduct = '';
  let curCode = '';
  let curTransit = '8-12工作日';
  let curMaxW = 30.0;
  let curDims = '60*40*40cm';
  let curZone = '';
  let curTiers = [];

  function finishCurrentRoute() {
    if (curCountry && curTiers.length > 0) {
      const cInfo = COUNTRY_MAP[curCountry] || { code: curCountry, name: curCountry, flag: '🌐', is_eu: false };
      let routeName = curProduct;
      let routeCode = curCode;
      if (curZone) {
        routeName += ` (${curZone})`;
        const zMatch = curZone.match(/\d+/);
        routeCode += zMatch ? `-AU-Z${zMatch[0]}` : `-${curZone}`;
      }
      
      const isTax = ("免税".indexOf(routeName) !== -1 || ['US', 'CA', 'AU', 'UK', 'CH', 'NO', 'MX', 'BR', 'NZ', 'IS'].includes(cInfo.code));
      
      parsedRoutes.push({
        carrier: defaultCarrier,
        name: routeName,
        code: routeCode,
        country: cInfo.code,
        country_name: curCountry,
        flag: cInfo.flag,
        attribute: defaultAttribute,
        coverage_type: 'nationwide',
        is_tax_included: isTax,
        transit_days: curTransit,
        max_weight: curMaxW,
        max_dimensions: curDims,
        volumetric_factor: 6000,
        tiers: [...curTiers]
      });
      curTiers = [];
    }
  }

  for (let line of lines) {
    const rawL = line.trim();
    if (!rawL) continue;
    const parts = line.split('\t').map(p => p.trim());
    const p0 = parts[0] || '';

    // Check if p0 matches any known country
    let matchedC = null;
    if (COUNTRY_MAP[p0]) {
      matchedC = p0;
    } else {
      for (const k of Object.keys(COUNTRY_MAP)) {
        if (p0.startsWith(k)) {
          matchedC = k;
          break;
        }
      }
    }

    if (matchedC) {
      finishCurrentRoute();
      curCountry = matchedC;
      curProduct = parts[1] || '专线挂号含电';
      curCode = parts[2] || 'EUSLR';
      
      let transit = parts[3] || '8-12工作日';
      if (transit.includes('--')) transit = transit.replace('--', '-') + '工作日';
      else if (transit.includes('-') && !transit.endsWith('工作日')) transit += '工作日';
      curTransit = transit;

      const wLimStr = parts[4] || '30';
      const mW = wLimStr.match(/(\d+(?:\.\d+)?)/g);
      curMaxW = mW ? parseFloat(mW[mW.length - 1]) : 30.0;

      curDims = (parts[5] || '60*40*40cm').replace(/["\n]/g, ' ');
      curZone = '';

      const weightStr = parts[6] || '';
      const rateStr = parts[7] || '';
      const feeStr = parts[8] || '';
      const remarkStr = parts[9] || '';

      if (remarkStr.includes('1区') || line.includes('1区')) curZone = '1区';
      else if (remarkStr.includes('2区') || line.includes('2区')) curZone = '2区';
      else if (remarkStr.includes('3区') || line.includes('3区')) curZone = '3区';
      else if (remarkStr.includes('4区') || line.includes('4区')) curZone = '4区';

      const wMatch = weightStr.match(/([0-9.]+)[^0-9.]+([0-9.]+)/);
      if (wMatch && rateStr) {
        const rate = parseFloat(rateStr);
        const fee = feeStr ? parseFloat(feeStr) : 0;
        if (!isNaN(rate)) {
          curTiers.push({
            min_w: parseFloat(wMatch[1]),
            max_w: parseFloat(wMatch[2]),
            rate_per_kg: rate,
            fixed_fee: isNaN(fee) ? 0 : fee,
            min_bill_w: (remarkStr.includes('50G') || line.includes('50G')) ? 0.05 : 0.03
          });
        }
      }
    } else {
      // Sub-line
      let zoneInRow = null;
      for (const z of ['1区', '2区', '3区', '4区']) {
        if (parts.some(p => p.includes(z))) {
          zoneInRow = z;
          break;
        }
      }
      if (zoneInRow && zoneInRow !== curZone) {
        finishCurrentRoute();
        curZone = zoneInRow;
      }

      let wMatch = null;
      let rate = null;
      let fee = null;
      let minBillW = 0.03;

      for (let i = 0; i < parts.length; i++) {
        const p = parts[i];
        if (p.includes('50G')) minBillW = 0.05;
        const wm = p.match(/^([0-9.]+)[^0-9.]+([0-9.]+)\s*K?G?$/i);
        if (wm) {
          wMatch = wm;
          for (let j = i + 1; j < parts.length; j++) {
            const nextP = parts[j];
            const valM = nextP.match(/^([0-9]+(?:\.[0-9]+)?)$/);
            if (valM) {
              const val = parseFloat(valM[1]);
              if (rate === null) rate = val;
              else if (fee === null) {
                fee = val;
                break;
              }
            }
          }
          break;
        }
      }

      if (wMatch && rate !== null) {
        curTiers.push({
          min_w: parseFloat(wMatch[1]),
          max_w: parseFloat(wMatch[2]),
          rate_per_kg: rate,
          fixed_fee: fee !== null ? fee : 0,
          min_bill_w: minBillW
        });
      }
    }
  }

  finishCurrentRoute();
  return parsedRoutes;
}

// Read test file
const pyContent = fs.readFileSync('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/test_parse_wb.py', 'utf8');
const match = pyContent.match(/raw_text = """(.*?)"""/s);
if (match) {
  const routes = parseMultiCountrySheet(match[1]);
  console.log(`Parsed routes count: ${routes.length}`);
  routes.forEach(r => {
    console.log(`- ${r.flag} [${r.country}] ${r.name} (${r.code}) -> ${r.tiers.length} tiers, transit: ${r.transit_days}`);
  });
}
