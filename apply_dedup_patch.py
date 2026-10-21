import json

with open('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/index.html', 'r', encoding='utf-8') as f:
    code = f.read()

# 1. Add helper functions before loadInitialData
helper_funcs = '''        // 承运商名称规范化（统一别名与全称，彻底解决“云途”与“云途物流”互不相认导致重复的Bug）
        const normalizeCarrier = (c) => {
          if (!c) return '';
          const s = c.trim().toLowerCase();
          if (s.includes('云途') || s.includes('yunexpress') || s.includes('ytu')) return '云途物流';
          if (s.includes('万邦') || s.includes('wanb')) return '万邦速达';
          if (s.includes('急速') || s.includes('极速') || s.includes('js')) return '极速国际';
          if (s.includes('顺丰') || s.includes('sf')) return '顺丰速运';
          return c.trim();
        };

        const isSameCarrier = (c1, c2) => {
          if (!c1 || !c2) return false;
          const n1 = normalizeCarrier(c1);
          const n2 = normalizeCarrier(c2);
          return n1 === n2 || c1.includes(c2) || c2.includes(c1);
        };

        // 线路同源判断：只要同国家、同承运商（或同一专有代码），且代码或名称一致，即判定为同一条线路
        const isSameRoute = (r1, r2) => {
          if (r1.country !== r2.country) return false;

          const sameCarrier = isSameCarrier(r1.carrier, r2.carrier);
          const c1 = (r1.code || '').trim().toUpperCase();
          const c2 = (r2.code || '').trim().toUpperCase();
          const n1 = (r1.name || '').replace(/[()（）\\s]/g, '').toLowerCase();
          const n2 = (r2.name || '').replace(/[()（）\\s]/g, '').toLowerCase();

          // 1. 若同属一家货代，且产品代码相同且非空（如 THPHR, USECSLR, EUSLR）
          if (sameCarrier && c1 && c2 && c1 === c2) return true;

          // 2. 若同属一家货代，且线路全称高度相似
          if (sameCarrier && (n1 === n2 || n1.includes(n2) || n2.includes(n1))) return true;

          // 3. 特殊货代独占产品代码（THPHR 必为云途特惠普货，即便历史存入时简写为云途）
          if (c1 && c2 && c1 === c2) {
            if (['THPHR', 'USECSLR', 'EUSLR', 'YTSPTHDD', 'USEC-S', 'USECSLR-ZIP'].includes(c1)) {
              return true;
            }
          }

          return false;
        };

        // 全局线路去重与清洗引擎
        const deduplicateRoutes = (routesList) => {
          const result = [];
          let removedCount = 0;

          routesList.forEach(item => {
            // 规范化服务商名称
            item.carrier = normalizeCarrier(item.carrier);

            const existingIdx = result.findIndex(r => isSameRoute(r, item));
            if (existingIdx !== -1) {
              const existing = result[existingIdx];
              const existingTiers = (existing.tiers || []).length;
              const newTiers = (item.tiers || []).length;

              // 保留阶梯更多或更新的有效版本
              if (newTiers >= existingTiers) {
                result[existingIdx] = { ...existing, ...item };
              }
              removedCount++;
            } else {
              result.push(item);
            }
          });

          return { cleaned: result, removedCount };
        };
'''

old_load_anchor = '        // 加载数据 (版本号 v3 升级合并机制)\n        const loadInitialData = async () => {'
assert old_load_anchor in code, "old_load_anchor not found"
code = code.replace(old_load_anchor, helper_funcs + '\n        // 加载数据 (版本号 v6 升级与自动自愈排重机制)\n        const loadInitialData = async () => {')

# 2. Update loadInitialData
old_load_body = '''        // 加载数据 (版本号 v6 升级与自动自愈排重机制)
        const loadInitialData = async () => {
          const cached = localStorage.getItem('shipping_optimizer_data_v6');
          if (cached) {
            try {
              const parsed = JSON.parse(cached);
              attributes.value = parsed.attributes || SEED_DATA.attributes;
              countries.value = parsed.countries || SEED_DATA.countries;
              carriers.value = parsed.carriers || SEED_DATA.carriers;
              routes.value = parsed.routes || SEED_DATA.routes;

              // 补全可能缺失的国家
              for (const sc of SEED_DATA.countries) {
                if (!countries.value.some(c => c.code === sc.code)) {
                  countries.value.push(sc);
                }
              }
              return;
            } catch (e) {
              console.error('Failed to parse cached data, fallback to seed.');
            }
          }

          // 直接采用 SEED_DATA
          attributes.value = JSON.parse(JSON.stringify(SEED_DATA.attributes));
          countries.value = JSON.parse(JSON.stringify(SEED_DATA.countries));
          carriers.value = JSON.parse(JSON.stringify(SEED_DATA.carriers));
          routes.value = JSON.parse(JSON.stringify(SEED_DATA.routes));
          saveToStorage();
        };'''

new_load_body = '''        // 加载数据 (版本号 v6 升级与自动自愈排重机制)
        const loadInitialData = async () => {
          // 优先读取 v6，若无则自动向上兼容迁移 v5、v4 缓存
          let cached = localStorage.getItem('shipping_optimizer_data_v6');
          if (!cached) {
            cached = localStorage.getItem('shipping_optimizer_data_v5') || localStorage.getItem('shipping_optimizer_data_v4');
          }

          if (cached) {
            try {
              const parsed = JSON.parse(cached);
              attributes.value = parsed.attributes || SEED_DATA.attributes;
              countries.value = parsed.countries || SEED_DATA.countries;
              carriers.value = ['云途物流', '万邦速达', '极速国际', '顺丰速运'];

              // 核心自愈机制：载入时立刻执行全局服务商归一化与排重清洗
              const rawRoutes = parsed.routes || SEED_DATA.routes;
              const { cleaned, removedCount } = deduplicateRoutes(rawRoutes);
              routes.value = cleaned;

              if (removedCount > 0) {
                console.log(`[系统自愈] 自动清理合并了 ${removedCount} 条历史重复线路（如“云途”与“云途物流”）`);
              }

              // 补全可能缺失的国家
              for (const sc of SEED_DATA.countries) {
                if (!countries.value.some(c => c.code === sc.code)) {
                  countries.value.push(sc);
                }
              }

              saveToStorage();
              return;
            } catch (e) {
              console.error('Failed to parse cached data, fallback to seed.');
            }
          }

          // 直接采用 SEED_DATA 并确保去重
          attributes.value = JSON.parse(JSON.stringify(SEED_DATA.attributes));
          countries.value = JSON.parse(JSON.stringify(SEED_DATA.countries));
          carriers.value = ['云途物流', '万邦速达', '极速国际', '顺丰速运'];
          const { cleaned } = deduplicateRoutes(JSON.parse(JSON.stringify(SEED_DATA.routes)));
          routes.value = cleaned;
          saveToStorage();
        };'''

assert old_load_body in code, "old_load_body not found"
code = code.replace(old_load_body, new_load_body)

# 3. Update saveBatchRoutes
start_save = code.find('        const saveBatchRoutes = () => {')
end_save = code.find('        // ----------------------------------------------------\n        // 模式二：单线路录入与编辑')
assert start_save != -1 and end_save != -1, "saveBatchRoutes bounds not found"

new_save_batch = '''        const saveBatchRoutes = () => {
          if (batchParsedRoutes.value.length === 0) return;

          let updatedCount = 0;
          let addedCount = 0;

          batchParsedRoutes.value.forEach(newR => {
            // 规范化承运商名称
            newR.carrier = normalizeCarrier(newR.carrier || batchCarrier.value || '云途物流');

            // 查找所有匹配的历史同源线路（彻底清理历史遗留的多条同渠道副本）
            const matchingIndices = [];
            routes.value.forEach((r, idx) => {
              if (isSameRoute(r, newR)) {
                matchingIndices.push(idx);
              }
            });

            const routeObj = {
              id: matchingIndices.length > 0 ? routes.value[matchingIndices[0]].id : `custom_${Date.now()}_${Math.random().toString(36).substring(2, 7)}`,
              carrier: newR.carrier,
              name: newR.name,
              code: newR.code,
              country: newR.country,
              attribute: newR.attribute,
              coverage_type: newR.coverage_type,
              is_tax_included: newR.is_tax_included,
              transit_days: newR.transit_days,
              max_weight: newR.max_weight,
              max_dimensions: newR.max_dimensions,
              volumetric_factor: newR.volumetric_factor || 8000,
              remark: newR.remark || '',
              notes: newR.notes || newR.remark || '',
              tiers: JSON.parse(JSON.stringify(newR.tiers))
            };

            if (matchingIndices.length > 0) {
              if (batchOverwriteStrategy.value === 'overwrite') {
                // 覆盖第 1 个匹配项
                routes.value[matchingIndices[0]] = routeObj;
                // 若存在第2个、第3个历史重复版本（如旧的“云途”），立即彻底清除！
                for (let i = matchingIndices.length - 1; i >= 1; i--) {
                  routes.value.splice(matchingIndices[i], 1);
                }
                updatedCount++;
              }
            } else {
              routes.value.unshift(routeObj);
              addedCount++;
            }
          });

          // 全局二次排重清洗，确保线路库绝对纯净
          const { cleaned } = deduplicateRoutes(routes.value);
          routes.value = cleaned;

          saveToStorage();
          alert(`🎉 批量导入大功告成！\\n\\n已成功识别并覆盖更新 ${updatedCount} 条线路，新增 ${addedCount} 条全新线路。\\n系统已自动完成查重与排重清洗，确保无重复线路。当前共有 ${routes.value.length} 条健康有效线路！`);
          batchParsedRoutes.value = [];
          batchPasteText.value = '';
        };

        // 手动一键排重清洗功能
        const manualDeduplicate = () => {
          const beforeCount = routes.value.length;
          const { cleaned, removedCount } = deduplicateRoutes(routes.value);
          routes.value = cleaned;
          saveToStorage();
          if (removedCount > 0) {
            alert(`🧹 排重清理完成！\\n\\n系统成功识别并自动合并了 ${removedCount} 条历史重复线路（如“云途”与“云途物流”历史残留）。\\n现保留最新有效线路共 ${routes.value.length} 条。`);
          } else {
            alert(`✅ 线路库检查完毕！\\n\\n系统线路规则库非常健康，未发现任何重复代码或冲突线路（共 ${routes.value.length} 条）。`);
          }
        };
'''

code = code[:start_save] + new_save_batch + code[end_save:]

# 4. Add manualDeduplicate button in management table toolbar
old_toolbar = '''            <!-- 筛选器 -->
            <div class="flex items-center gap-2 text-xs">'''

new_toolbar = '''            <!-- 操作与筛选器 -->
            <div class="flex items-center flex-wrap gap-2 text-xs">
              <button @click="manualDeduplicate" class="bg-indigo-50 hover:bg-indigo-100 text-indigo-700 border border-indigo-200 px-3 py-1.5 rounded-lg font-bold flex items-center gap-1.5 transition-all shadow-2xs">
                <span>🧹 检查并一键合并重复线路</span>
              </button>'''

assert old_toolbar in code, "old_toolbar not found"
code = code.replace(old_toolbar, new_toolbar)

# 5. Export manualDeduplicate in setup() return
assert 'saveBatchRoutes,' in code, "saveBatchRoutes, not found"
code = code.replace('saveBatchRoutes,', 'saveBatchRoutes,\n          manualDeduplicate,')

with open('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/index.html', 'w', encoding='utf-8') as f:
    f.write(code)

print("apply_dedup_patch successfully executed!")
