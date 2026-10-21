import json

with open('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/initial_data.json', 'r', encoding='utf-8') as f:
    db = json.load(f)

db_json = json.dumps(db, ensure_ascii=False)


sample_wanb_text = '美国\t美国专线含电\tUSECSLR\t9--12\t0-30\t55cm*45cm*40cm\t0-0.1KG\t105\t23\t50G起重\n\t\t\t\t\t\t0.101-0.2KG\t105\t21\t\n\t\t\t\t\t\t0.201-0.3KG\t100\t19\t\n\t\t\t\t\t\t0.301-0.45KG\t100\t19\t\n\t\t\t\t\t\t0.451-0.7KG\t96\t19\t\n\t\t\t\t\t\t0.701-2KG\t96\t12\t\n\t\t\t\t\t\t2.001-30KG\t87\t12\t\n英国\t万邦专线挂号含电\tEUSLR\t5--8\t0-20\t60*40*40cm\t0-0.3KG\t41\t16\t偏远地区限重20KG；偏远地区体积限制0.031m³\n\t\t\t\t\t\t0.301-0.5KG\t44\t16\t\n\t\t\t\t\t\t0.501-1KG\t45\t16\t\n\t\t\t\t\t\t1.001-2KG\t46\t16\t\n\t\t\t\t\t\t2.001-20KG\t48\t16\t\n德国\t万邦专线挂号含电\tEUSLR\t6--10\t0-30\t"60*40*40cm\nMin size:15*11*1cm"\t0-0.1KG\t45\t21\t\n\t\t\t\t\t\t0.101-0.3KG\t50\t22\t\n\t\t\t\t\t\t0.301-0.5KG\t50\t23\t\n\t\t\t\t\t\t0.501-1KG\t50\t23\t\n\t\t\t\t\t\t1.001-2KG\t52\t23\t\n\t\t\t\t\t\t2.001-30KG\t52\t23\t\n法国\t万邦专线挂号含电\tEUSLR\t6--9\t0-30\t"60*40*40cm\nMin size:15*11*1cm"\t0-0.2KG\t53\t21\t\n\t\t\t\t\t\t0.201-0.4KG\t53\t21\t\n\t\t\t\t\t\t0.401-1KG\t52\t21\t\n\t\t\t\t\t\t1.001-2KG\t52\t21\t\n\t\t\t\t\t\t2.001-30KG\t51\t21\t\n意大利\t万邦专线挂号含电\tEUSLR\t6--9\t0-5\t60*40*40cm\t0-0.5KG\t49\t25\t\n\t\t\t\t\t\t0.501-1KG\t49\t24\t\n\t\t\t\t\t\t1.001-2KG\t51\t24\t\n\t\t\t\t\t\t2.001-5KG\t51\t24\t\n西班牙\t万邦专线挂号含电\tEUSLR\t6--9\t0-30\t60*40*40cm\t0-0.25KG\t40\t21\t\n\t\t\t\t\t\t0.251-0.5KG\t40\t18\t\n\t\t\t\t\t\t0.501-1KG\t40\t18\t\n\t\t\t\t\t\t1.001-2KG\t41\t18\t\n\t\t\t\t\t\t2.001-30KG\t41\t18\t\n加拿大\t万邦专线挂号含电\tEUSLR\t9--12\t0-30\t60*40*40cm\t0-0.15KG\t64\t18\t50G起重\n\t\t\t\t\t\t0.151-0.45KG\t64\t19\t\n\t\t\t\t\t\t0.451-0.75KG\t72\t19\t\n\t\t\t\t\t\t0.751-1KG\t72\t19\t\n\t\t\t\t\t\t1.001-3KG\t75\t20\t\n\t\t\t\t\t\t3.001-30KG\t75\t23\t\n波兰\t万邦专线挂号含电\tEUSLR\t8--10\t0-30\t60*40*40cm\t0-0.2KG\t73\t12\t\n\t\t\t\t\t\t0.201-2KG\t56\t15\t\n\t\t\t\t\t\t2.001-30KG\t51\t15\t\n葡萄牙\t万邦专线挂号含电\tEUSLR\t8--10\t0-30\t60*40*40cm\t0-0.5KG\t46\t20\t\n\t\t\t\t\t\t0.501-2KG\t46\t20\t\n\t\t\t\t\t\t2.001-30KG\t46\t20\t\n比利时\t万邦专线挂号含电\tEUSLR\t8--10\t0-30\t60*40*40cm\t0-0.1KG\t99\t23\t\n\t\t\t\t\t\t0.101-0.5KG\t88\t23\t\n\t\t\t\t\t\t0.501-2KG\t71\t21\t\n\t\t\t\t\t\t2.001-30KG\t71\t21\t\n荷兰\t万邦专线挂号含电\tEUSLR\t8--10\t0-30\t60*40*40cm\t0-0.3KG\t61\t24\t\n\t\t\t\t\t\t0.301-0.5KG\t61\t24\t\n\t\t\t\t\t\t0.501-1KG\t53\t21\t\n\t\t\t\t\t\t1.001-5KG\t53\t21\t\n\t\t\t\t\t\t5.001-30KG\t53\t21\t\n奥地利\t万邦专线挂号含电\tEUSLR\t8--10\t0-30\t60*40*40cm\t0-0.5KG\t76\t23\t\n\t\t\t\t\t\t0.501-30KG\t54\t23\t\n捷克\t万邦专线挂号含电\tEUSLR\t8--10\t0-30\t60*40*40cm\t0-0.5KG\t56\t22\t\n\t\t\t\t\t\t0.501-30KG\t52\t22\t\n斯洛伐克\t万邦专线挂号含电\tEUSLR\t8--10\t0-30\t60*40*40cm\t0-0.5KG\t53\t21\t\n\t\t\t\t\t\t0.501-30KG\t53\t21\t\n匈牙利\t万邦专线挂号含电\tEUSLR\t8--10\t0-20\t60*40*40cm\t0-0.5KG\t37\t21\t\n\t\t\t\t\t\t0.501-20KG\t43\t21\t\n芬兰\t万邦专线挂号含电\tEUSLR\t8--12\t0-10\t58*40*36cm\t0-0.5KG\t111\t32\t\n\t\t\t\t\t\t0.501-10KG\t95\t32\t\n克罗地亚\t万邦专线挂号含电\tEUSLR\t8--12\t0-2\t"L<60cm\\nL+W+H<=90cm\\nMin size:15*11*1cm"\t0-0.5KG\t54\t26\t\n\t\t\t\t\t\t0.501-2KG\t54\t26\t\n立陶宛\t万邦专线挂号含电\tEUSLR\t8--12\t0-10\t"L≤60cm\\nW≤58cm\\nH≤36cm"\t0-0.5KG\t90\t21\t\n\t\t\t\t\t\t0.501-10KG\t81\t21\t\n卢森堡\t万邦专线挂号含电\tEUSLR\t8--12\t0-2\t"L<60cm\\nL+W+H<=90cm\\nMin size:15*11*1cm"\t0-0.5KG\t93\t30\t\n\t\t\t\t\t\t0.501-2kg\t88\t28\t\n拉脱维亚\t万邦专线挂号含电\tEUSLR\t10--12\t0-10\t60*40*40cm\t0-0.5kg\t81\t21\t\n\t\t\t\t\t\t0.501-10KG\t79\t21\t\n斯洛文尼亚\t万邦专线挂号含电\tEUSLR\t10--12\t0-2\t"L<60cm\\nL+W+H<=90cm\\nMin size:15*11*1cm"\t0-0.5KG\t47\t26\t\n\t\t\t\t\t\t0.501-2KG\t57\t26\t\n保加利亚\t万邦专线挂号含电\tEUSLR\t10--12\t0-30\t60*40*40cm\t0-0.5KG\t74\t18\t\n\t\t\t\t\t\t0.501-30kg\t55\t18\t\n罗马尼亚\t万邦专线挂号含电\tEUSLR\t10--12\t0-30\t60*40*40cm\t0-0.5kg\t49\t20\t\n\t\t\t\t\t\t0.501-30KG\t49\t20\t\n丹麦\t万邦专线挂号含电\tEUSLR\t8--12\t0-20\t60*40*40cm\t0-0.3kg\t90\t36\t\n\t\t\t\t\t\t0.301-1kg\t88\t36\t\n\t\t\t\t\t\t1.001-20kg\t80\t30\t\n瑞典\t万邦专线挂号含电\tEUSLR\t8--12\t0-20\t"L<60cm\\nL+W+H<=90cm\\nMin size:15*11*1cm"\t0-0.5KG\t69\t21\t50G起重\n\t\t\t\t\t\t0.501-1KG\t73\t21\t\n\t\t\t\t\t\t1.001-2KG\t75\t21\t\n\t\t\t\t\t\t2.001-20kg\t75\t21\t\n爱尔兰\t万邦专线挂号含电\tEUSLR\t8--12\t0-25\t60*40*40cm\t0-0.5KG\t64\t23\t\n\t\t\t\t\t\t0.501-25KG\t59\t23\t\n希腊\t万邦专线挂号含电\tEUSLR\t12--15\t0-10\t60*40*40cm\t0-0.5KG\t55\t18\t\n\t\t\t\t\t\t0.501-10KG\t55\t18\t\n瑞士\t万邦专线挂号含电\tEUSLR\t7--11\t0-30\t"60*40*40cm\\nMin size:15*11*1cm"\t0-0.1kg\t133\t30\t尾程纯DPD\n\t\t\t\t\t\t0.101-0.2kg\t135\t25\t\n\t\t\t\t\t\t0.201-0.5kg\t103\t22\t\n\t\t\t\t\t\t0.501-1kg\t85\t18\t\n\t\t\t\t\t\t1.001-5kg\t75\t18\t\n\t\t\t\t\t\t5.001-30kg\t63\t14\t\n挪威\t万邦专线挂号含电\tEUSLR\t12--15\t0-5\t"L<60cm\\nL+W+H<=90cm\\nMin size:15*11*1cm"\t0-0.5KG\t98\t32\t\n\t\t\t\t\t\t0.501-2KG\t94\t32\t\n\t\t\t\t\t\t2.001-5KG\t94\t32\t\n爱沙尼亚\t万邦专线挂号含电\tEUSLR\t8--12\t0-10\t60*40*40cm\t0-0.5kg\t85\t21\t\n\t\t\t\t\t\t0.501-10KG\t83\t21\t\n马耳他\t万邦专线挂号含电\tEUSLR\t12--15\t0-2\t"L<60cm\\nL+W+H<=90cm\\nMin size:15*11*1cm"\t0-0.5KG\t137\t30\t\n\t\t\t\t\t\t0.501-2KG\t127\t30\t\n塞浦路斯\t万邦专线挂号含电\tEUSLR\t12--15\t0-2\t"L<60cm\\nL+W+H<=90cm\\nMin size:15*11*1cm"\t0-0.5KG\t117\t24\t\n\t\t\t\t\t\t0.501-2KG\t117\t24\t\n冰岛\t万邦专线挂号含电\tEUSLR\t12--15\t0-2\t"L<60cm\\nL+W+H<=90cm\\nMin size:15*11*1cm"\t0-0.5KG\t143\t35\t\n\t\t\t\t\t\t0.501-2KG\t143\t35\t\n澳大利亚\t万邦专线挂号含电\tEUSLR\t5--8\t0-20\t"L≤ 60cm，\\n长+宽+高≤140cm\\nL*W*H＜250000cm³"\t0-0.25KG\t53\t24\t"50G起重\\n1区报价"\n\t\t\t\t\t\t0.251-0.5KG\t53\t24\t\n\t\t\t\t\t\t0.501-1KG\t53\t26\t\n\t\t\t\t\t\t1.001-2KG\t55\t26\t\n\t\t\t\t\t\t2.001-20KG\t58\t26\t\n\t\t\t\t\t\t0-0.25KG\t62\t29\t"50G起重\\n2区报价"\n\t\t\t\t\t\t0.251-0.5KG\t62\t29\t\n\t\t\t\t\t\t0.501-1KG\t62\t29\t\n\t\t\t\t\t\t1.001-2KG\t62\t27\t\n\t\t\t\t\t\t2.001-20KG\t62\t27\t\n\t\t\t\t\t\t0-0.25KG\t77\t50\t"50G起重\\n3区报价"\n\t\t\t\t\t\t0.251-0.5KG\t77\t50\t\n\t\t\t\t\t\t0.501-1KG\t77\t60\t\n\t\t\t\t\t\t1.001-2KG\t77\t60\t\n\t\t\t\t\t\t2.001-20KG\t77\t60\t\n\t\t\t\t\t\t0-0.25KG\t87\t60\t"50G起重\\n4区报价"\n\t\t\t\t\t\t0.251-0.5KG\t87\t60\t\n\t\t\t\t\t\t0.501-1KG\t95\t85\t\n\t\t\t\t\t\t1.001-2KG\t93\t85\t\n\t\t\t\t\t\t2.001-20KG\t93\t85\t\n澳大利亚\t万邦澳洲邮编专线含电\tEUSLR-ZIP\t5--8\t0-20\t"L≤ 60cm，\\n长+宽+高≤140cm\\nL*W*H＜250000cm³"\t0-0.25KG\t50\t24\t"50G起重\\n1区报价\\n尾程：澳洲邮政"\n\t\t\t\t\t\t0.251-0.5KG\t50\t24\t\n\t\t\t\t\t\t0.501-1KG\t50\t26\t\n\t\t\t\t\t\t1.001-2KG\t52\t28\t\n\t\t\t\t\t\t2.001-20KG\t52\t28\t\n\t\t\t\t\t\t0-0.25KG\t59\t34\t"50G起重\\n2区报价\\n尾程：澳洲邮政"\n\t\t\t\t\t\t0.251-0.5KG\t59\t34\t\n\t\t\t\t\t\t0.501-1KG\t61\t34\t\n\t\t\t\t\t\t1.001-2KG\t61\t36\t\n\t\t\t\t\t\t2.001-20KG\t61\t36\t\n\t\t\t\t\t\t0-0.25KG\t70\t55\t"50G起重\\n3区报价\\n尾程：澳洲邮政"\n\t\t\t\t\t\t0.251-0.5KG\t70\t55\t\n\t\t\t\t\t\t0.501-1KG\t75\t66\t\n\t\t\t\t\t\t1.001-2KG\t75\t68\t\n\t\t\t\t\t\t2.001-20KG\t75\t70\t\n\t\t\t\t\t\t0-0.25KG\t90\t65\t"50G起重\\n4区报价\\n尾程：澳洲邮政"\n\t\t\t\t\t\t0.251-0.5KG\t80\t65\t\n\t\t\t\t\t\t0.501-1KG\t90\t90\t\n\t\t\t\t\t\t1.001-2KG\t105\t110\t\n\t\t\t\t\t\t2.001-20KG\t105\t110\t\n墨西哥\t墨西哥含电专线-免税\tMXSLR\t10--15\t0-10\tL≤60CM，L+W+H≤120CM\t0-0.2KG\t79\t18\t50G起重\n\t\t\t\t\t\t0.201-0.5KG\t89\t18\t\n\t\t\t\t\t\t0.501-1KG\t89\t19\t\n\t\t\t\t\t\t1.001-3KG\t94\t20\t\n\t\t\t\t\t\t3.001-10KG\t99\t20\t\n巴西\t万邦专线挂号含电\tEUSLR\t15-25\t0-20\t"L<=60cm\\nL+W+H<=90cm"\t0-0.2KG\t106\t47\t50G起重\n\t\t\t\t\t\t0.201-0.5kg\t109\t49\t\n\t\t\t\t\t\t0.501-2KG\t109\t49\t\n\t\t\t\t\t\t2.001-20KG\t109\t51\t\n新西兰\t万邦专线挂号含电\tEUSLR\t8--10\t0-30\t"60*40*40cm\\nMin size:15*11*1cm"\t0-0.5KG\t80\t26\t\n\t\t\t\t\t\t0.501-2KG\t80\t26\t\n\t\t\t\t\t\t2.001-30KG\t80\t26\t'

html_content = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>跨境物流智能比价与智能决策看板 (含多国家整表批量导入)</title>
  <!-- Tailwind CSS CDN -->
  <script src="https://cdn.tailwindcss.com"></script>
  <!-- Vue 3 CDN -->
  <script src="https://unpkg.com/vue@3/dist/vue.global.prod.js"></script>
  <!-- Chart.js CDN -->
  <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
  <style>
    body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Helvetica, Arial, sans-serif; }
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: #f1f5f9; }
    ::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 4px; }
    ::-webkit-scrollbar-thumb:hover { background: #94a3b8; }
  </style>
</head>
<body class="bg-slate-50 text-slate-800 antialiased min-h-screen">
  <div id="app" class="pb-16">
    
    <!-- 顶部主导航 -->
    <header class="bg-slate-900 text-white sticky top-0 z-40 shadow-md">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
        <div class="flex items-center gap-3">
          <span class="text-2xl">📦</span>
          <div>
            <h1 class="text-lg font-bold tracking-tight text-white flex items-center gap-2">
              <span>跨境物流智能比价看板</span>
              <span class="text-xs bg-indigo-500/30 text-indigo-200 border border-indigo-400/40 px-2 py-0.5 rounded-full font-mono">v3.0 全球49国版</span>
            </h1>
            <p class="text-[11px] text-slate-400">真实全成本核算 · 欧盟包税拉平 · 美国商派三层初筛 · 多国家整表一键批量导入</p>
          </div>
        </div>

        <!-- 导航选项卡 -->
        <nav class="flex space-x-1 bg-slate-800 p-1 rounded-xl text-xs font-medium">
          <button @click="currentTab = 'compare'" 
                  :class="currentTab === 'compare' ? 'bg-indigo-600 text-white shadow-sm' : 'text-slate-300 hover:text-white'"
                  class="px-3.5 py-1.5 rounded-lg transition-all flex items-center gap-1.5">
            <span>⚡ 实时比价看板</span>
          </button>
          <button @click="currentTab = 'chart'" 
                  :class="currentTab === 'chart' ? 'bg-indigo-600 text-white shadow-sm' : 'text-slate-300 hover:text-white'"
                  class="px-3.5 py-1.5 rounded-lg transition-all flex items-center gap-1.5">
            <span>📈 全重量段敏感性折线图</span>
          </button>
          <button @click="currentTab = 'import'" 
                  :class="currentTab === 'import' ? 'bg-indigo-600 text-white shadow-sm' : 'text-slate-300 hover:text-white'"
                  class="px-3.5 py-1.5 rounded-lg transition-all flex items-center gap-1.5">
            <span>📥 价格表录入与覆盖维护</span>
            <span class="bg-amber-400 text-amber-950 text-[10px] px-1.5 py-0.2 rounded-full font-black">多国整表</span>
          </button>
          <button @click="currentTab = 'settings'" 
                  :class="currentTab === 'settings' ? 'bg-indigo-600 text-white shadow-sm' : 'text-slate-300 hover:text-white'"
                  class="px-3.5 py-1.5 rounded-lg transition-all flex items-center gap-1.5">
            <span>⚙️ 属性与国家配置</span>
            <span class="bg-slate-700 text-slate-200 text-[10px] px-1.5 rounded-full">{{ countries.length }}国</span>
          </button>
        </nav>
      </div>
    </header>

    <!-- 主体区域 -->
    <main class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-6">

      <!-- ========================================== -->
      <!-- TAB 1: 实时比价看板 -->
      <!-- ========================================== -->
      <div v-show="currentTab === 'compare'" class="space-y-6">
        
        <!-- 条件筛选面板 -->
        <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-5 space-y-4">
          <div class="flex flex-wrap items-center justify-between border-b border-slate-100 pb-3 gap-3">
            <div class="flex items-center gap-2">
              <span class="text-base font-bold text-slate-900">🎯 比价查询条件</span>
              <span class="text-xs text-slate-500">（选择多属性与参数，客观横向比对真实全成本）</span>
            </div>
            
            <!-- 欧盟汇率微调 -->
            <div class="flex items-center gap-2 text-xs text-slate-600 bg-slate-50 px-3 py-1.5 rounded-lg border border-slate-200">
              <span>💶 欧盟3欧关税结算汇率：</span>
              <input type="number" step="0.01" v-model.number="settings.eur_rate" class="w-16 px-1.5 py-0.5 border border-slate-300 rounded font-semibold text-slate-800 text-center bg-white">
              <span>RMB (折合 {{ (3 * settings.eur_rate).toFixed(2) }} 元/票)</span>
            </div>
          </div>

          <!-- 第一行：国家快捷选择与全量选择 -->
          <div>
            <div class="flex items-center justify-between mb-2">
              <label class="block text-xs font-bold text-slate-600 uppercase tracking-wider">
                目的地国家 / 地区 (支持全球 {{ countries.length }} 个国家)
              </label>
              <button @click="showAddCountryModal = true" class="text-xs text-indigo-600 hover:text-indigo-800 font-bold flex items-center gap-0.5">
                <span>+ 新增国家/地区</span>
              </button>
            </div>
            <div class="flex flex-wrap gap-1.5 items-center">
              <button v-for="c in quickCountries" :key="c.code"
                      @click="selectedCountry = c.code"
                      :class="selectedCountry === c.code ? 'bg-indigo-600 text-white shadow-sm ring-2 ring-indigo-300' : 'bg-slate-100 text-slate-700 hover:bg-slate-200'"
                      class="px-3 py-1.5 rounded-lg text-xs font-semibold transition-all flex items-center gap-1">
                <span>{{ c.flag }}</span>
                <span>{{ c.name }}</span>
                <span v-if="c.is_eu" class="text-[10px] opacity-75">(欧)</span>
              </button>
              
              <!-- 更多国家下拉 -->
              <select v-model="selectedCountry" class="text-xs bg-slate-100 border border-slate-300 rounded-lg px-2.5 py-1.5 text-slate-700 font-medium cursor-pointer">
                <option v-for="c in sortedCountries" :key="c.code" :value="c.code">
                  {{ c.flag || '🌐' }} {{ c.name }} ({{ c.code }}) {{ c.is_eu ? '· 欧盟' : '' }}
                </option>
              </select>
            </div>
          </div>

          <!-- 第二行：商品属性多选（核心功能：同台PK） -->
          <div>
            <div class="flex items-center justify-between mb-2">
              <label class="block text-xs font-bold text-slate-600 uppercase tracking-wider">
                商品属性 <span class="text-indigo-600 font-normal">（可多选，选中的所有属性线路将在同一表格内公平横向比价）</span>
              </label>
              <span class="text-xs text-slate-500">已选 {{ selectedAttributes.length }} 个属性分类</span>
            </div>
            
            <div class="flex flex-wrap gap-2">
              <label v-for="attr in attributes" :key="attr.id"
                     :class="selectedAttributes.includes(attr.id) ? 'bg-indigo-50 border-indigo-400 text-indigo-900 shadow-sm' : 'bg-white border-slate-200 text-slate-600 hover:bg-slate-50'"
                     class="cursor-pointer border rounded-lg px-3.5 py-2 text-xs font-medium flex items-center gap-2 transition-all">
                <input type="checkbox" :value="attr.id" v-model="selectedAttributes" class="rounded text-indigo-600 focus:ring-indigo-500">
                <span>{{ attr.name }}</span>
                <span class="text-[10px] text-slate-400">({{ getRouteCount(selectedCountry, attr.id) }}条线)</span>
              </label>
            </div>
          </div>

          <!-- 第三行：包裹重量、长宽高(算计抛)、国内送仓快递费 -->
          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4 bg-slate-50 p-4 rounded-xl border border-slate-200/70">
            <!-- 重量 -->
            <div>
              <label class="block text-xs font-bold text-slate-700 mb-1 flex items-center justify-between">
                <span>预估实重 (KG)</span>
                <span class="text-indigo-600 font-bold">{{ inputWeight }} kg</span>
              </label>
              <input type="number" step="0.01" min="0.01" max="50" v-model.number="inputWeight" 
                     class="w-full px-3 py-1.5 border border-slate-300 rounded-lg text-sm bg-white font-semibold">
              <div class="flex gap-1.5 mt-2">
                <button v-for="w in [0.1, 0.2, 0.3, 0.5, 1.0, 2.0]" :key="w" 
                        @click="inputWeight = w" 
                        class="text-[10px] px-1.5 py-0.5 rounded bg-white border border-slate-200 hover:bg-indigo-50 text-slate-600">
                  {{ w }}k
                </button>
              </div>
            </div>

            <!-- 外箱尺寸 -->
            <div>
              <label class="block text-xs font-bold text-slate-700 mb-1">尺寸 (长*宽*高 cm)</label>
              <div class="grid grid-cols-3 gap-1.5">
                <input type="number" placeholder="长" v-model.number="inputL" class="px-2 py-1.5 border border-slate-300 rounded text-center text-xs bg-white">
                <input type="number" placeholder="宽" v-model.number="inputW" class="px-2 py-1.5 border border-slate-300 rounded text-center text-xs bg-white">
                <input type="number" placeholder="高" v-model.number="inputH" class="px-2 py-1.5 border border-slate-300 rounded text-center text-xs bg-white">
              </div>
              <div class="text-[11px] text-slate-500 mt-1.5">
                体积重(/6000): <span class="font-bold text-slate-700">{{ ((inputL * inputW * inputH) / 6000).toFixed(3) }} kg</span>
              </div>
            </div>

            <!-- 国内送仓快递费 (拉平自提与送仓成本) -->
            <div>
              <label class="block text-xs font-bold text-slate-700 mb-1 flex items-center justify-between">
                <span>非自提货代国内快递费</span>
                <span class="text-xs text-indigo-600 font-semibold">{{ domesticShippingFee }} 元/票</span>
              </label>
              <input type="number" step="0.5" min="0" v-model.number="domesticShippingFee" 
                     class="w-full px-3 py-1.5 border border-slate-300 rounded-lg text-sm bg-white font-semibold">
              <p class="text-[11px] text-slate-500 mt-1">云途上门自提默认0元；万邦/急速等默认按此金额计入到手总成本</p>
            </div>

            <!-- 美国特定：商派/精选覆盖状态初筛 -->
            <div v-if="selectedCountry === 'US'">
              <label class="block text-xs font-bold text-slate-700 mb-1">美国分层派送筛选</label>
              <select v-model="usCoverageFilter" class="w-full px-2.5 py-1.5 border border-slate-300 rounded-lg text-xs bg-white font-medium">
                <option value="all">显示全部覆盖类型线路</option>
                <option value="zip">仅看商派/精选邮编线路 (局域低价)</option>
                <option value="nationwide">仅看全美100%全网覆盖线路 (兜底统派)</option>
              </select>
              <p class="text-[11px] text-slate-500 mt-1">业务SOP：商派若无法出单号，立即转为全美标准/特惠带电</p>
            </div>

            <!-- 非美国国家：提示信息 -->
            <div v-else class="flex flex-col justify-center">
              <span class="text-xs font-bold text-slate-700">当前国家属性提示</span>
              <p class="text-xs text-slate-600 mt-1">
                <span v-if="isCurrentCountryEu" class="text-indigo-700 font-semibold">🇪🇺 欧盟成员国：普通特惠线路将自动在到手总成本中额外计入 3 欧元关税；包税一口价线路免加。</span>
                <span v-else class="text-slate-600">非欧盟国家：运费按各货代标准报价计算（免征欧盟3欧固定税）。</span>
              </p>
            </div>
          </div>
        </div>

        <!-- 比价结果大PK主表 -->
        <div class="bg-white rounded-xl shadow-sm border border-slate-200 overflow-hidden">
          <div class="p-4 border-b border-slate-100 flex flex-wrap items-center justify-between gap-3 bg-slate-50/50">
            <div class="flex items-center gap-2">
              <h2 class="font-bold text-slate-900 text-base">📊 各家线路真实全成本横向比对表</h2>
              <span class="text-xs bg-indigo-100 text-indigo-800 px-2.5 py-0.5 rounded-full font-bold">
                共检索到 {{ comparedRoutes.length }} 条符合条件线路
              </span>
            </div>
            <div class="text-xs text-slate-500">
              按【真实到手总成本】从低到高升序排列 · 客观呈现确定价格与时效
            </div>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-xs">
              <thead>
                <tr class="bg-slate-100/75 border-b border-slate-200 text-slate-600 font-bold">
                  <th class="p-3 w-12 text-center">排名</th>
                  <th class="p-3">线路名称 / 服务商</th>
                  <th class="p-3">属性 / 覆盖范围</th>
                  <th class="p-3">参考时效(官方)</th>
                  <th class="p-3 text-right">计费重</th>
                  <th class="p-3 text-right">货代运费+操作</th>
                  <th class="p-3 text-right">关税(3欧)</th>
                  <th class="p-3 text-right">国内寄仓费</th>
                  <th class="p-3 text-right font-black text-slate-900 bg-indigo-50/50">真实总成本</th>
                  <th class="p-3 text-center">与最低差价</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr v-for="(item, idx) in comparedRoutes" :key="item.route.id"
                    :class="idx === 0 ? 'bg-amber-50/40 hover:bg-amber-50/60 font-medium' : 'hover:bg-slate-50'"
                    class="transition-colors">
                  
                  <!-- 排名 -->
                  <td class="p-3 text-center font-bold">
                    <span v-if="idx === 0" class="inline-flex w-6 h-6 rounded-full bg-amber-400 text-amber-900 items-center justify-center text-xs font-black shadow-xs">1</span>
                    <span v-else-if="idx === 1" class="inline-flex w-6 h-6 rounded-full bg-slate-300 text-slate-800 items-center justify-center text-xs font-bold">2</span>
                    <span v-else-if="idx === 2" class="inline-flex w-6 h-6 rounded-full bg-amber-700/20 text-amber-800 items-center justify-center text-xs font-bold">3</span>
                    <span v-else class="text-slate-400">{{ idx + 1 }}</span>
                  </td>

                  <!-- 线路名 -->
                  <td class="p-3">
                    <div class="font-bold text-slate-900 flex items-center gap-1.5">
                      <span>{{ item.route.name }}</span>
                      <span v-if="idx === 0" class="text-[10px] bg-emerald-600 text-white px-1.5 py-0.2 rounded font-bold">当前最低</span>
                    </div>
                    <div class="text-[11px] text-slate-500 flex items-center gap-2 mt-0.5">
                      <span class="font-medium text-slate-700">{{ item.route.carrier }}</span>
                      <span class="text-slate-300">|</span>
                      <span>代码: {{ item.route.code }}</span>
                      <span v-if="item.route.is_tax_included" class="text-emerald-700 font-bold bg-emerald-50 border border-emerald-200 px-1 rounded text-[10px]">🟢 包税一口价 (免3欧)</span>
                      <span v-else-if="isCurrentCountryEu" class="text-amber-800 font-medium bg-amber-50 border border-amber-200 px-1 rounded text-[10px]">🟡 特惠 (自动加3欧)</span>
                    </div>
                  </td>

                  <!-- 属性 & 覆盖范围 -->
                  <td class="p-3">
                    <div class="flex flex-wrap gap-1">
                      <span class="px-2 py-0.5 rounded font-semibold text-[10px]"
                            :class="getAttributeBadgeClass(item.route.attribute)">
                        {{ getAttributeName(item.route.attribute) }}
                      </span>
                      <span class="px-2 py-0.5 rounded font-semibold text-[10px]"
                            :class="getCoverageBadgeClass(item.route.coverage_type)">
                        {{ getCoverageLabel(item.route.coverage_type) }}
                      </span>
                    </div>
                  </td>

                  <!-- 时效 -->
                  <td class="p-3 whitespace-nowrap">
                    <span class="font-semibold text-slate-800">{{ item.route.transit_days }}</span>
                  </td>

                  <!-- 计费重 -->
                  <td class="p-3 text-right whitespace-nowrap">
                    <span class="font-mono">{{ item.chargeableWeight.toFixed(3) }} kg</span>
                    <div v-if="item.isVolumetric" class="text-[10px] text-amber-600 font-bold">按体积计抛</div>
                  </td>

                  <!-- 货代基础运费+操作费 -->
                  <td class="p-3 text-right whitespace-nowrap font-mono">
                    <div>¥{{ item.freightAndFee.toFixed(2) }}</div>
                    <div class="text-[10px] text-slate-400">单价¥{{ item.appliedRate }}/kg + ¥{{ item.appliedFixedFee }}</div>
                  </td>

                  <!-- 关税 (3欧) -->
                  <td class="p-3 text-right whitespace-nowrap font-mono">
                    <span v-if="item.customsDutyRmb > 0" class="text-amber-700 font-semibold">+¥{{ item.customsDutyRmb.toFixed(2) }}</span>
                    <span v-else class="text-emerald-600 font-bold">¥0 (包税免征)</span>
                  </td>

                  <!-- 国内寄仓费 -->
                  <td class="p-3 text-right whitespace-nowrap font-mono">
                    <span v-if="item.domesticFee > 0" class="text-slate-600">+¥{{ item.domesticFee.toFixed(2) }}</span>
                    <span v-else class="text-emerald-600 font-bold">¥0 (自提)</span>
                  </td>

                  <!-- 真实到手全成本 -->
                  <td class="p-3 text-right whitespace-nowrap font-mono font-black text-sm text-indigo-700 bg-indigo-50/50">
                    ¥{{ item.totalCost.toFixed(2) }}
                  </td>

                  <!-- 差价 -->
                  <td class="p-3 text-center whitespace-nowrap">
                    <span v-if="idx === 0" class="text-emerald-600 font-bold text-xs">最低基准</span>
                    <span v-else class="text-rose-600 font-semibold font-mono text-xs">+¥{{ item.diffVsBest.toFixed(2) }}</span>
                  </td>
                </tr>

                <tr v-if="comparedRoutes.length === 0">
                  <td colspan="10" class="p-8 text-center text-slate-400">
                    未找到匹配线路。请检查是否勾选了商品属性，或当前国家暂无录入线路。
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <!-- 风控与尺寸警示提示条 -->
          <div class="p-4 bg-amber-50/70 border-t border-amber-200/60 text-xs text-amber-900 flex items-start gap-2">
            <span class="text-base">⚠️</span>
            <div>
              <span class="font-bold">风控与尺寸校验提醒：</span>
              <span>当前输入的包裹尺寸为 {{ inputL }}*{{ inputW }}*{{ inputH }} cm。请特别注意：部分欧洲专线（如法国急速等）单边超过 55cm 或长宽高之和超标可能产生 200~400 元超尺寸罚款；克罗地亚/卢森堡/爱沙尼亚等国限重 2~10kg。发货前请务必确认外箱实测尺寸。</span>
            </div>
          </div>
        </div>

      </div>

      <!-- ========================================== -->
      <!-- TAB 2: 全重量段敏感性折线图 (Chart.js) -->
      <!-- ========================================== -->
      <div v-show="currentTab === 'chart'" class="space-y-6">
        <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-5 space-y-4">
          <div class="flex flex-wrap items-center justify-between gap-4 border-b border-slate-100 pb-3">
            <div>
              <h2 class="font-bold text-slate-900 text-base flex items-center gap-2">
                <span>📈 {{ getCountryName(selectedCountry) }} · 全重量段总成本走势敏感性曲线</span>
                <span class="text-xs bg-indigo-100 text-indigo-800 px-2 py-0.5 rounded font-bold">找准成本交汇临界点</span>
              </h2>
              <p class="text-xs text-slate-500 mt-1">
                展示当前选中国家在 0.05kg ~ {{ chartMaxWeight }}kg 范围内，各家线路随重量增长的总成本变化趋势，一眼看穿哪个重量段走哪家最便宜。
              </p>
            </div>
            <div class="flex items-center gap-2 text-xs">
              <span class="text-slate-600 font-medium">图表最大重量：</span>
              <select v-model.number="chartMaxWeight" class="border border-slate-300 rounded px-2 py-1 text-slate-800 font-semibold bg-white">
                <option :value="2.0">2.0 KG (轻小件)</option>
                <option :value="3.0">3.0 KG (中轻件)</option>
                <option :value="5.0">5.0 KG (常规件)</option>
                <option :value="10.0">10.0 KG (大件)</option>
                <option :value="20.0">20.0 KG (特大件)</option>
              </select>
            </div>
          </div>

          <!-- 折线图画布 -->
          <div class="relative h-[400px] w-full">
            <canvas id="costSensitivityChart"></canvas>
          </div>

          <!-- 临界重量段分析总结卡片 -->
          <div class="border border-slate-200 rounded-lg p-4 bg-slate-50 space-y-2">
            <h4 class="font-bold text-slate-900 text-xs flex items-center gap-1.5">
              <span>💡 智能临界点分析总结 (基于当前已录入价格表)：</span>
            </h4>
            <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3 pt-1">
              <div v-for="(seg, idx) in weightSegments" :key="idx" 
                   class="bg-white p-3 rounded-lg border border-slate-200 shadow-2xs">
                <div class="text-[11px] font-bold text-indigo-600 font-mono">{{ seg.min_w }}kg ~ {{ seg.max_w }}kg</div>
                <div class="text-xs font-bold text-slate-900 mt-1">{{ seg.route_name }}</div>
                <div class="text-[11px] text-slate-500 mt-0.5">参考时效: {{ seg.transit }}</div>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- ========================================== -->
      <!-- TAB 3: 价格表录入与覆盖维护工作台 -->
      <!-- ========================================== -->
      <div v-show="currentTab === 'import'" class="space-y-6">

        <!-- 录入模式切换器 -->
        <div class="flex items-center gap-2 bg-slate-200/70 p-1 rounded-xl w-fit">
          <button @click="entryMode = 'batch'" 
                  :class="entryMode === 'batch' ? 'bg-white text-indigo-700 shadow-sm font-bold' : 'text-slate-600 hover:text-slate-900 font-medium'"
                  class="px-4 py-2 rounded-lg text-xs transition-all flex items-center gap-1.5">
            <span>📋 模式一：多国家整表智能批量导入 (万邦/云途通用)</span>
            <span class="bg-indigo-100 text-indigo-700 text-[10px] px-1.5 py-0.2 rounded font-black">强烈推荐</span>
          </button>
          <button @click="entryMode = 'single'" 
                  :class="entryMode === 'single' ? 'bg-white text-indigo-700 shadow-sm font-bold' : 'text-slate-600 hover:text-slate-900 font-medium'"
                  class="px-4 py-2 rounded-lg text-xs transition-all flex items-center gap-1.5">
            <span>✏️ 模式二：单线路定向录入与微调</span>
          </button>
        </div>

        <!-- --------------------------------------- -->
        <!-- 模式一：多国家整表智能批量解析与导入 -->
        <!-- --------------------------------------- -->
        <div v-show="entryMode === 'batch'" class="bg-white rounded-xl shadow-sm border border-slate-200 p-5 space-y-4">
          <div class="border-b border-slate-100 pb-3 flex flex-wrap items-center justify-between gap-3">
            <div>
              <h2 class="font-bold text-slate-900 text-base flex items-center gap-2">
                <span>📋 多国家整表一键智能解析与批量导入</span>
                <span class="text-xs bg-emerald-100 text-emerald-800 px-2 py-0.5 rounded font-bold">支持Excel合并单元格 · 自动识别国家与阶梯</span>
              </h2>
              <p class="text-xs text-slate-500 mt-1">
                直接将货代发来的完整报价 Excel（包含多国家、多重量阶梯、多分区）复制并粘贴在下方。系统将<strong>自动识别所有国家、自动继承合并行、自动拆分重量阶梯与分区</strong>，并支持一键全量入库或覆盖更新。
              </p>
            </div>
            <div class="flex items-center gap-2">
              <button @click="loadMasterWanbSample" class="text-xs bg-indigo-50 hover:bg-indigo-100 text-indigo-700 border border-indigo-200 font-bold px-3 py-1.5 rounded-lg transition-all">
                填入万邦含电整表范例 (44条线路)
              </button>
            </div>
          </div>

          <!-- 参数选择 (包含用户急需的欧盟包税属性选项) -->
          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
            <div>
              <label class="block font-bold text-slate-700 mb-1">默认服务商名称</label>
              <input type="text" v-model="batchCarrier" placeholder="如: 万邦速达" class="w-full border border-slate-300 rounded px-2.5 py-1.5">
            </div>
            <div>
              <label class="block font-bold text-slate-700 mb-1">默认商品属性</label>
              <select v-model="batchAttribute" class="w-full border border-slate-300 rounded px-2.5 py-1.5 bg-white">
                <option v-for="a in attributes" :key="a.id" :value="a.id">{{ a.name }}</option>
              </select>
            </div>
            <div>
              <label class="block font-bold text-slate-700 mb-1 flex items-center justify-between">
                <span>🇪🇺 欧盟关税模式 (包税/未包税)</span>
                <span class="text-[10px] text-emerald-600 font-bold">核心配置</span>
              </label>
              <select v-model="batchTaxMode" class="w-full border border-indigo-300 rounded px-2.5 py-1.5 bg-indigo-50/50 font-bold text-indigo-900">
                <option value="tax_included">🟢 整表为【包税一口价渠道】(免加3欧关税)</option>
                <option value="not_tax_included">🟡 整表为【未包税特惠渠道】(自动加3欧关税)</option>
                <option value="auto">🤖 智能自动识别 (含包税/免税/DDP等词)</option>
              </select>
            </div>
            <div>
              <label class="block font-bold text-slate-700 mb-1">遇到已有相同线路时的策略</label>
              <select v-model="batchOverwriteStrategy" class="w-full border border-slate-300 rounded px-2.5 py-1.5 bg-white font-medium text-slate-800">
                <option value="overwrite">智能覆盖更新原有价格阶梯 (推荐)</option>
                <option value="skip">跳过已存在的线路</option>
              </select>
            </div>
          </div>

          <!-- 粘贴区域 -->
          <div>
            <label class="block font-bold text-slate-700 text-xs mb-1 flex items-center justify-between">
              <span>粘贴 Excel 表格多国家内容 (选中包含表头或直接选中国家行的区域，Cmd+C / Ctrl+C 复制后直接粘贴)</span>
              <span class="text-slate-400 font-normal">支持直接从 Excel / WPS 复制粘贴</span>
            </label>
            <textarea v-model="batchPasteText" rows="6" 
                      placeholder="直接将整张 Excel 表格（带国家、产品名、代码、时效、限重、重量段、公斤重、操作费）粘贴于此..."
                      class="w-full border border-slate-300 rounded-lg p-3 text-xs font-mono bg-slate-50 focus:bg-white"></textarea>
            
            <div class="flex items-center justify-between mt-2">
              <span class="text-[11px] text-slate-500">遇到新国家将自动登记至系统国家库，无需手动先建国家</span>
              <button @click="parseBatchMasterTable" class="bg-indigo-600 hover:bg-indigo-700 text-white font-bold text-xs px-5 py-2.5 rounded-lg shadow-sm flex items-center gap-1.5 transition-all">
                <span>⚡ 智能批量解析整张大表 (支持全部49+国)</span>
              </button>
            </div>
          </div>

          <!-- 解析结果卡片网格与一键入库 -->
          <div v-if="batchParsedRoutes.length > 0" class="border border-emerald-300 bg-emerald-50/30 rounded-xl p-4 space-y-3">
            <div class="flex flex-wrap items-center justify-between gap-3 border-b border-emerald-100 pb-3">
              <div>
                <h4 class="font-bold text-slate-900 text-sm flex items-center gap-2">
                  <span>🎉 成功解析出 {{ batchParsedRoutes.length }} 条线路</span>
                  <span class="text-xs bg-emerald-600 text-white px-2 py-0.5 rounded font-bold">共 {{ totalBatchTiers }} 个阶梯</span>
                  <span class="text-xs bg-indigo-100 text-indigo-800 px-2 py-0.5 rounded font-bold">涵盖 {{ batchCountryCount }} 个目的地国家</span>
                </h4>
                <p class="text-xs text-slate-600 mt-0.5">请快速浏览核对下方解析出的线路与阶梯，确认无误后点击右侧按钮一键全量入库并覆盖生效：</p>
              </div>
              <div class="flex flex-wrap items-center gap-2">
                <button type="button" @click="setAllBatchTax(true)" class="text-xs bg-emerald-100 hover:bg-emerald-200 text-emerald-800 border border-emerald-300 font-bold px-2.5 py-1.5 rounded-lg flex items-center gap-1">
                  <span>🟢 一键全部设为【包税(免3欧)】</span>
                </button>
                <button type="button" @click="setAllBatchTax(false)" class="text-xs bg-amber-100 hover:bg-amber-200 text-amber-800 border border-amber-300 font-bold px-2.5 py-1.5 rounded-lg flex items-center gap-1">
                  <span>🟡 一键全部设为【未包税(+3欧)】</span>
                </button>
                <button @click="clearBatchParsed" class="text-xs bg-slate-200 hover:bg-slate-300 text-slate-700 font-bold px-3 py-1.5 rounded-lg">
                  ✕ 清空重贴
                </button>
                <button @click="saveBatchRoutes" class="text-xs bg-emerald-600 hover:bg-emerald-700 text-white font-bold px-4 py-1.5 rounded-lg shadow-sm flex items-center gap-1.5 transition-all">
                  <span>🚀 确认无误，一键全量入库生效 ({{ batchParsedRoutes.length }}条)</span>
                </button>
              </div>
            </div>

            <!-- 线路卡片网格 -->
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-2.5 max-h-[420px] overflow-y-auto p-1">
              <div v-for="(br, idx) in batchParsedRoutes" :key="idx" 
                   class="bg-white border border-slate-200 rounded-lg p-3 text-xs space-y-1.5 hover:border-indigo-300 transition-all shadow-2xs">
                <div class="flex items-center justify-between">
                  <div class="font-bold text-slate-900 flex items-center gap-1.5">
                    <span class="text-base">{{ br.flag || '🌐' }}</span>
                    <span>{{ br.country_name }} ({{ br.country }})</span>
                  </div>
                  <span class="text-[10px] font-mono bg-slate-100 px-1.5 py-0.5 rounded text-slate-600">{{ br.code }}</span>
                </div>
                <div class="font-semibold text-slate-800">{{ br.name }}</div>
                <div class="flex items-center justify-between text-[11px] py-1 border-y border-slate-100">
                  <div class="text-slate-500 flex gap-2">
                    <span>时效: {{ br.transit_days }}</span>
                    <span>限重: {{ br.max_weight }}kg</span>
                  </div>
                  <button type="button" @click="br.is_tax_included = !br.is_tax_included"
                          :class="br.is_tax_included ? 'bg-emerald-100 text-emerald-800 border-emerald-300 hover:bg-emerald-200' : 'bg-amber-100 text-amber-800 border-amber-300 hover:bg-amber-200'"
                          class="border px-2 py-0.5 rounded text-[10px] font-bold cursor-pointer transition-all flex items-center gap-1 shadow-2xs">
                    <span v-if="br.is_tax_included">🟢 包税一口价 (免3欧)</span>
                    <span v-else>🟡 未包税 (自动+3欧)</span>
                    <span class="text-[9px] text-slate-400 font-normal">点击切换</span>
                  </button>
                </div>
                <div class="bg-slate-50 rounded p-1.5 text-[11px] font-mono text-slate-600 space-y-0.5">
                  <div class="flex justify-between font-bold text-slate-700 border-b border-slate-200/60 pb-0.5 mb-0.5">
                    <span>重量段</span>
                    <span>运费/KG + 挂号</span>
                  </div>
                  <div v-for="(t, tIdx) in br.tiers.slice(0, 4)" :key="tIdx" class="flex justify-between">
                    <span>{{ t.min_w }}-{{ t.max_w }}kg</span>
                    <span class="font-semibold text-slate-800">{{ t.rate_per_kg }} + {{ t.fixed_fee }}元</span>
                  </div>
                  <div v-if="br.tiers.length > 4" class="text-[10px] text-indigo-600 text-center pt-0.5">
                    ... 还有 {{ br.tiers.length - 4 }} 个阶梯
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- --------------------------------------- -->
        <!-- 模式二：单线路定向录入与调价微调工作台 -->
        <!-- --------------------------------------- -->
        <div v-show="entryMode === 'single'" class="bg-white rounded-xl shadow-sm border border-slate-200 p-5 space-y-4">
          <div class="border-b border-slate-100 pb-3 flex flex-wrap items-center justify-between gap-3">
            <div>
              <h2 class="font-bold text-slate-900 text-base flex items-center gap-2">
                <span v-if="editingRouteId">✏️ 编辑与覆盖更新已有价格表</span>
                <span v-else>➕ 单线路价格表定向快速录入</span>
                <span v-if="editingRouteId" class="text-xs bg-amber-100 text-amber-900 px-2.5 py-0.5 rounded font-bold border border-amber-300">正在编辑覆盖已有线路</span>
                <span v-else class="text-xs bg-emerald-100 text-emerald-800 px-2 py-0.5 rounded font-bold">精准防错 · 所见即所得</span>
              </h2>
              <p class="text-xs text-slate-500 mt-1">
                <span v-if="editingRouteId">您正在对已有线路进行<strong>调价与覆盖更新</strong>。您可直接在下方表格修改数字，或粘贴最新 Excel 文本重新提取覆盖阶梯。</span>
                <span v-else>只需先选定服务商与国家，然后将该线路对应的 Excel 行内容直接粘贴进来，系统自动提取阶梯并生成<strong>可人工核验微调的预览卡片</strong>。</span>
              </p>
            </div>
            <div v-if="editingRouteId">
              <button @click="cancelEdit" class="text-xs bg-slate-200 hover:bg-slate-300 text-slate-700 font-bold px-3 py-1.5 rounded-lg transition-all">
                ✕ 取消编辑并恢复新增模式
              </button>
            </div>
          </div>

          <!-- 线路基础元标签 -->
          <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3 text-xs">
            <div>
              <label class="block font-bold text-slate-700 mb-1">服务商</label>
              <input type="text" v-model="newRoute.carrier" placeholder="如: 万邦速达 / 云途 / 急速" class="w-full border border-slate-300 rounded px-2.5 py-1.5">
            </div>
            <div>
              <label class="block font-bold text-slate-700 mb-1">线路全称</label>
              <input type="text" v-model="newRoute.name" placeholder="如: 欧洲优选专线普货" class="w-full border border-slate-300 rounded px-2.5 py-1.5">
            </div>
            <div>
              <label class="block font-bold text-slate-700 mb-1">线路代码 (Code)</label>
              <input type="text" v-model="newRoute.code" placeholder="如: EUSLPH-P" class="w-full border border-slate-300 rounded px-2.5 py-1.5">
            </div>
            <div>
              <div class="flex items-center justify-between mb-1">
                <label class="font-bold text-slate-700">适用国家</label>
                <button @click="showAddCountryModal = true" type="button" class="text-indigo-600 hover:text-indigo-800 text-[11px] font-bold">+ 新建国家</button>
              </div>
              <select v-model="newRoute.country" class="w-full border border-slate-300 rounded px-2.5 py-1.5 bg-white">
                <option v-for="c in sortedCountries" :key="c.code" :value="c.code">{{ c.flag || '🌐' }} {{ c.name }} ({{ c.code }}) {{ c.is_eu ? '· 欧盟' : '' }}</option>
              </select>
            </div>
            <div>
              <label class="block font-bold text-slate-700 mb-1">商品属性</label>
              <select v-model="newRoute.attribute" class="w-full border border-slate-300 rounded px-2.5 py-1.5 bg-white">
                <option v-for="a in attributes" :key="a.id" :value="a.id">{{ a.name }}</option>
              </select>
            </div>
            <div>
              <label class="block font-bold text-slate-700 mb-1">覆盖类型</label>
              <select v-model="newRoute.coverage_type" class="w-full border border-slate-300 rounded px-2.5 py-1.5 bg-white">
                <option value="nationwide">全美全网覆盖 / 统派</option>
                <option value="commercial_zip">商派 / 精选邮编 (局部)</option>
                <option value="commercial_plus">商派扩区池 (如PLUS)</option>
              </select>
            </div>
            <div>
              <label class="block font-bold text-slate-700 mb-1">欧盟关税属性</label>
              <select v-model="newRoute.is_tax_included" class="w-full border border-slate-300 rounded px-2.5 py-1.5 bg-white">
                <option :value="true">包税一口价 (不需加3欧)</option>
                <option :value="false">未包税 (欧盟需自动加3欧)</option>
              </select>
            </div>
            <div>
              <label class="block font-bold text-slate-700 mb-1">参考时效</label>
              <input type="text" v-model="newRoute.transit_days" placeholder="如: 7-9工作日" class="w-full border border-slate-300 rounded px-2.5 py-1.5">
            </div>
          </div>

          <!-- 粘贴区 -->
          <div>
            <label class="block font-bold text-slate-700 text-xs mb-1 flex items-center justify-between">
              <span>粘贴 Excel 表格文本行 (直接从 Excel 选中复制后 Ctrl+V / Cmd+V 粘贴于此)</span>
              <button @click="loadExamplePaste" class="text-indigo-600 hover:underline text-[11px]">填入单线范例测试</button>
            </label>
            <textarea v-model="pasteText" rows="4" 
                      placeholder="0-0.1KG	51	21&#10;0.101-0.2KG	73	20&#10;0.201-0.7KG	73	18&#10;0.701-1KG	74	11&#10;1.001-8KG	68	11"
                      class="w-full border border-slate-300 rounded-lg p-3 text-xs font-mono bg-slate-50 focus:bg-white"></textarea>
            
            <div class="flex items-center justify-between mt-2">
              <span class="text-[11px] text-slate-500">支持格式：带重量段、单价、操作费的多列 Tab 分隔文本</span>
              <button @click="parsePastedText" class="bg-indigo-600 hover:bg-indigo-700 text-white font-bold text-xs px-4 py-2 rounded-lg shadow-sm flex items-center gap-1.5 transition-all">
                <span>⚡ 智能提取重量阶梯</span>
              </button>
            </div>
          </div>

          <!-- 核心创新：阶梯可视化卡片与人工在线核对修改 -->
          <div v-if="parsedTiers.length > 0" class="border border-indigo-200 bg-indigo-50/30 rounded-xl p-4 space-y-3">
            <div class="flex items-center justify-between">
              <h4 class="font-bold text-slate-900 text-xs flex items-center gap-2">
                <span>📋 阶梯数据核验卡片（您可直接修改任何数字）</span>
                <span class="text-[10px] bg-emerald-600 text-white px-2 py-0.5 rounded font-bold">已解析 {{ parsedTiers.length }} 个重量阶梯</span>
              </h4>
              <button @click="addManualTier" class="text-indigo-600 hover:underline text-xs font-semibold">+ 新增一行</button>
            </div>

            <div class="overflow-x-auto bg-white rounded-lg border border-slate-200">
              <table class="w-full text-xs text-left">
                <thead class="bg-slate-50 border-b border-slate-200 text-slate-600 font-bold">
                  <tr>
                    <th class="p-2">最小重量(kg)</th>
                    <th class="p-2">最大重量(kg)</th>
                    <th class="p-2">每公斤费(RMB/KG)</th>
                    <th class="p-2">操作/挂号费(RMB/票)</th>
                    <th class="p-2">最低起重(kg)</th>
                    <th class="p-2 text-center">操作</th>
                  </tr>
                </thead>
                <tbody class="divide-y divide-slate-100">
                  <tr v-for="(tier, idx) in parsedTiers" :key="idx" class="hover:bg-slate-50">
                    <td class="p-2"><input type="number" step="0.01" v-model.number="tier.min_w" class="w-20 border rounded px-1.5 py-1 text-center font-medium"></td>
                    <td class="p-2"><input type="number" step="0.01" v-model.number="tier.max_w" class="w-20 border rounded px-1.5 py-1 text-center font-medium"></td>
                    <td class="p-2"><input type="number" step="0.1" v-model.number="tier.rate_per_kg" class="w-24 border rounded px-1.5 py-1 text-center font-bold text-slate-900"></td>
                    <td class="p-2"><input type="number" step="0.1" v-model.number="tier.fixed_fee" class="w-24 border rounded px-1.5 py-1 text-center font-bold text-slate-900"></td>
                    <td class="p-2"><input type="number" step="0.01" v-model.number="tier.min_bill_w" class="w-20 border rounded px-1.5 py-1 text-center"></td>
                    <td class="p-2 text-center">
                      <button @click="removeTier(idx)" class="text-rose-600 hover:text-rose-800 font-bold text-xs">删除</button>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>

            <!-- 一键入库 / 覆盖更新 -->
            <div class="flex items-center justify-end gap-3 pt-2">
              <span class="text-xs text-slate-500">
                <span v-if="editingRouteId" class="text-amber-700 font-bold">⚠️ 保存后将直接覆盖原线路的旧价格表：</span>
                <span v-else>确认阶梯数字无误后点击保存：</span>
              </span>
              <button @click="saveNewRoute" 
                      :class="editingRouteId ? 'bg-amber-600 hover:bg-amber-700 text-white shadow-md' : 'bg-emerald-600 hover:bg-emerald-700 text-white shadow-sm'"
                      class="font-bold text-xs px-5 py-2.5 rounded-lg flex items-center gap-1.5 transition-all">
                <span v-if="editingRouteId">💾 确认覆盖更新原有价格表</span>
                <span v-else>💾 确认无误，保存并立即生效入库</span>
              </button>
            </div>
          </div>
        </div>

        <!-- --------------------------------------- -->
        <!-- 现有线路数据库管理列表 (查看、修改、删除) -->
        <!-- --------------------------------------- -->
        <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-5 space-y-4">
          <div class="flex flex-wrap items-center justify-between gap-4 border-b border-slate-100 pb-3">
            <div>
              <h3 class="font-bold text-slate-900 text-base">📚 本地已有线路规则库 (共 {{ routes.length }} 条)</h3>
              <p class="text-xs text-slate-500">支持随时查看、修改、覆盖调价或删除废弃线路</p>
            </div>

            <!-- 筛选器 -->
            <div class="flex items-center gap-2 text-xs">
              <select v-model="manageFilterCountry" class="border border-slate-300 rounded px-2 py-1 text-slate-700">
                <option value="ALL">全部国家 ({{ countries.length }})</option>
                <option v-for="c in sortedCountries" :key="c.code" :value="c.code">{{ c.flag || '🌐' }} {{ c.name }} ({{ c.code }})</option>
              </select>
              <select v-model="manageFilterCarrier" class="border border-slate-300 rounded px-2 py-1 text-slate-700">
                <option value="ALL">全部服务商</option>
                <option v-for="c in carriers" :key="c" :value="c">{{ c }}</option>
              </select>
            </div>
          </div>

          <div class="overflow-x-auto">
            <table class="w-full text-left border-collapse text-xs">
              <thead>
                <tr class="bg-slate-50 border-b border-slate-200 text-slate-600 font-bold">
                  <th class="p-2.5">服务商</th>
                  <th class="p-2.5">线路名称</th>
                  <th class="p-2.5">代码</th>
                  <th class="p-2.5">国家</th>
                  <th class="p-2.5">属性</th>
                  <th class="p-2.5">覆盖范围</th>
                  <th class="p-2.5">关税属性 (包税/未包税)</th>
                  <th class="p-2.5">时效</th>
                  <th class="p-2.5">阶梯数</th>
                  <th class="p-2.5 text-center">操作</th>
                </tr>
              </thead>
              <tbody class="divide-y divide-slate-100">
                <tr v-for="r in filteredManageRoutes" :key="r.id" class="hover:bg-slate-50">
                  <td class="p-2.5 font-bold text-slate-800">{{ r.carrier }}</td>
                  <td class="p-2.5 font-medium">
                    <span>{{ r.name }}</span>
                    <span v-if="r.is_tax_included" class="text-[10px] text-indigo-600 ml-1 font-bold">[包税]</span>
                  </td>
                  <td class="p-2.5 text-slate-500 font-mono">{{ r.code }}</td>
                  <td class="p-2.5 font-semibold">{{ getCountryName(r.country) }}</td>
                  <td class="p-2.5">
                    <span class="px-1.5 py-0.5 rounded text-[10px] font-semibold" :class="getAttributeBadgeClass(r.attribute)">
                      {{ getAttributeName(r.attribute) }}
                    </span>
                  </td>
                  <td class="p-2.5">
                    <span class="px-1.5 py-0.5 rounded text-[10px] font-semibold" :class="getCoverageBadgeClass(r.coverage_type)">
                      {{ getCoverageLabel(r.coverage_type) }}
                    </span>
                  </td>
                  <td class="p-2.5 whitespace-nowrap">
                    <button v-if="isCountryEu(r.country)" @click="toggleRouteTax(r)" 
                            :class="r.is_tax_included ? 'bg-emerald-100 text-emerald-800 border-emerald-300 hover:bg-emerald-200' : 'bg-amber-100 text-amber-800 border-amber-300 hover:bg-amber-200'"
                            class="border px-2 py-0.5 rounded text-[10px] font-bold transition-all cursor-pointer shadow-2xs flex items-center gap-1">
                      <span v-if="r.is_tax_included">🟢 包税一口价 (免3欧)</span>
                      <span v-else>🟡 未包税 (+3欧关税)</span>
                      <span class="text-[9px] text-slate-400">切换</span>
                    </button>
                    <span v-else class="text-[10px] text-slate-400">非欧盟 (免关税)</span>
                  </td>
                  <td class="p-2.5 text-slate-600">{{ r.transit_days }}</td>
                  <td class="p-2.5 font-medium text-indigo-600">{{ r.tiers ? r.tiers.length : 0 }} 阶梯</td>
                  <td class="p-2.5 text-center whitespace-nowrap">
                    <button @click="startEditRoute(r)" class="bg-indigo-50 hover:bg-indigo-100 text-indigo-700 border border-indigo-200 px-2 py-1 rounded font-bold text-xs mr-2 transition-all">✏️ 编辑/覆盖调价</button>
                    <button @click="deleteRoute(r.id)" class="text-rose-600 hover:text-rose-800 font-bold text-xs">删除</button>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>

      </div>

      <!-- ========================================== -->
      <!-- TAB 4: 属性与国家配置管理 -->
      <!-- ========================================== -->
      <div v-show="currentTab === 'settings'" class="space-y-6">
        
        <!-- 商品属性分类管理 -->
        <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-5 space-y-4">
          <div class="flex items-center justify-between border-b border-slate-100 pb-3">
            <div>
              <h3 class="font-bold text-slate-900 text-base">🏷️ 商品属性分类管理</h3>
              <p class="text-xs text-slate-500">支持自由新增、重命名或扩展商品属性标签（如普货、带电、敏感品、化妆品、服装类、仿牌等）</p>
            </div>
            <button @click="showAddAttrModal = true" class="bg-indigo-600 hover:bg-indigo-700 text-white font-bold text-xs px-3.5 py-1.5 rounded-lg shadow-sm flex items-center gap-1">
              <span>+ 新增商品属性分类</span>
            </button>
          </div>

          <div class="grid grid-cols-1 sm:grid-cols-2 md:grid-cols-3 gap-3">
            <div v-for="attr in attributes" :key="attr.id" class="p-3.5 rounded-lg border border-slate-200 bg-slate-50/70 flex items-center justify-between">
              <div>
                <div class="font-bold text-slate-900 text-sm flex items-center gap-2">
                  <span>{{ attr.name }}</span>
                  <span class="font-mono text-[10px] text-slate-400">ID: {{ attr.id }}</span>
                </div>
                <div class="text-xs text-slate-500 mt-0.5">{{ attr.desc || '通用商品属性' }}</div>
              </div>
              <button v-if="!isDefaultAttr(attr.id)" @click="deleteAttr(attr.id)" class="text-rose-500 hover:text-rose-700 text-xs font-bold">删除</button>
            </div>
          </div>
        </div>

        <!-- 目的地国家与地区管理 (彻底解决“没有对应国家”问题) -->
        <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-5 space-y-4">
          <div class="flex flex-wrap items-center justify-between border-b border-slate-100 pb-3 gap-3">
            <div>
              <h3 class="font-bold text-slate-900 text-base flex items-center gap-2">
                <span>🌍 目的地国家与地区管理</span>
                <span class="text-xs bg-indigo-100 text-indigo-800 px-2 py-0.5 rounded font-bold">已收录 {{ countries.length }} 个国家</span>
              </h3>
              <p class="text-xs text-slate-500">支持自主新增全球任何目的地国家、配置欧盟 3 欧关税标记或自由维护</p>
            </div>
            <div class="flex items-center gap-2">
              <input type="text" v-model="countrySearchQuery" placeholder="搜索国家名或代码..." class="text-xs border border-slate-300 rounded-lg px-2.5 py-1.5 w-44">
              <button @click="showAddCountryModal = true" class="bg-indigo-600 hover:bg-indigo-700 text-white font-bold text-xs px-3.5 py-1.5 rounded-lg shadow-sm flex items-center gap-1">
                <span>+ 新增国家/地区</span>
              </button>
            </div>
          </div>

          <div class="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-4 lg:grid-cols-6 gap-2.5 max-h-[360px] overflow-y-auto p-1">
            <div v-for="c in filteredCountriesList" :key="c.code" 
                 class="p-2.5 rounded-lg border border-slate-200 bg-slate-50/70 hover:bg-white hover:border-indigo-300 transition-all flex flex-col justify-between">
              <div>
                <div class="flex items-center justify-between">
                  <span class="text-lg">{{ c.flag || '🌐' }}</span>
                  <span class="font-mono text-[10px] bg-slate-200/80 text-slate-700 px-1 rounded font-bold">{{ c.code }}</span>
                </div>
                <div class="font-bold text-slate-900 text-xs mt-1">{{ c.name }}</div>
              </div>
              <div class="mt-2 pt-2 border-t border-slate-200/60 flex items-center justify-between text-[10px]">
                <button @click="toggleCountryEu(c.code)" class="cursor-pointer px-1.5 py-0.5 rounded font-semibold text-left" 
                      :class="c.is_eu ? 'bg-indigo-100 text-indigo-700 hover:bg-indigo-200' : 'bg-slate-200 text-slate-600 hover:bg-slate-300'">
                  {{ c.is_eu ? '🇪🇺 欧盟' : '非欧盟' }}
                </button>
                <button v-if="!isProtectedCountry(c.code)" @click="deleteCountry(c.code)" class="text-rose-500 hover:text-rose-700 font-bold ml-1">删除</button>
              </div>
            </div>
          </div>
        </div>

        <!-- 数据备份与恢复 -->
        <div class="bg-white rounded-xl shadow-sm border border-slate-200 p-5 space-y-4">
          <div class="border-b border-slate-100 pb-3">
            <h3 class="font-bold text-slate-900 text-base">💾 数据库备份与初始化</h3>
            <p class="text-xs text-slate-500">所有价格和规则完全保存在您的本地浏览器中，请定期导出 JSON 备份文件</p>
          </div>

          <div class="flex flex-wrap items-center gap-3">
            <button @click="exportDatabase" class="bg-slate-800 hover:bg-slate-900 text-white text-xs font-bold px-4 py-2 rounded-lg shadow-sm flex items-center gap-1.5">
              <span>📤 导出完整数据备份 (JSON)</span>
            </button>
            <label class="bg-indigo-50 text-indigo-700 hover:bg-indigo-100 border border-indigo-200 text-xs font-bold px-4 py-2 rounded-lg cursor-pointer flex items-center gap-1.5">
              <span>📥 导入恢复数据备份 (JSON)</span>
              <input type="file" accept=".json" @change="importDatabase" class="hidden">
            </label>
            <button @click="resetToSeedData" class="text-rose-600 hover:bg-rose-50 border border-rose-200 text-xs font-bold px-4 py-2 rounded-lg transition-colors ml-auto">
              🔄 恢复为系统初始种子数据 (49国 / 67条线路)
            </button>
          </div>
        </div>

      </div>

    </main>

    <!-- 弹窗 1: 新增商品属性分类 -->
    <div v-if="showAddAttrModal" class="fixed inset-0 bg-slate-900/50 backdrop-blur-xs flex items-center justify-center p-4 z-50">
      <div class="bg-white rounded-xl shadow-xl max-w-md w-full p-5 space-y-4">
        <h3 class="font-bold text-slate-900 text-base">新增商品属性分类</h3>
        <div class="space-y-3 text-xs">
          <div>
            <label class="block font-bold text-slate-700 mb-1">属性唯一标识 (ID，英文)</label>
            <input type="text" v-model="newAttrForm.id" placeholder="如: pure_battery 或 food" class="w-full border rounded p-2 font-mono">
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">属性显示名称</label>
            <input type="text" v-model="newAttrForm.name" placeholder="如: 纯电池 或 特殊食品" class="w-full border rounded p-2">
          </div>
          <div>
            <label class="block font-bold text-slate-700 mb-1">属性描述说明</label>
            <input type="text" v-model="newAttrForm.desc" placeholder="简要描述特征" class="w-full border rounded p-2">
          </div>
        </div>
        <div class="flex items-center justify-end gap-2 pt-2">
          <button @click="showAddAttrModal = false" class="px-3 py-1.5 text-xs text-slate-600 hover:bg-slate-100 rounded">取消</button>
          <button @click="confirmAddAttr" class="px-4 py-1.5 text-xs font-bold bg-indigo-600 hover:bg-indigo-700 text-white rounded">确认添加</button>
        </div>
      </div>
    </div>

    <!-- 弹窗 2: 新增国家/地区 (就地快速新建) -->
    <div v-if="showAddCountryModal" class="fixed inset-0 bg-slate-900/50 backdrop-blur-xs flex items-center justify-center p-4 z-50">
      <div class="bg-white rounded-xl shadow-xl max-w-md w-full p-5 space-y-4">
        <div class="flex items-center justify-between border-b border-slate-100 pb-2">
          <h3 class="font-bold text-slate-900 text-base flex items-center gap-1.5">
            <span>🌍 新增目的地国家 / 地区</span>
          </h3>
          <button @click="showAddCountryModal = false" class="text-slate-400 hover:text-slate-600 text-sm">✕</button>
        </div>
        <div class="space-y-3 text-xs">
          <div>
            <label class="block font-bold text-slate-700 mb-1">国家名称 (中文)</label>
            <input type="text" v-model="newCountryForm.name" placeholder="如: 智利 / 秘鲁 / 菲律宾" class="w-full border rounded p-2 text-sm">
          </div>
          <div class="grid grid-cols-2 gap-2">
            <div>
              <label class="block font-bold text-slate-700 mb-1">国家代码 (ISO Code)</label>
              <input type="text" v-model="newCountryForm.code" placeholder="如: CL / PE / PH" class="w-full border rounded p-2 uppercase font-mono text-sm">
            </div>
            <div>
              <label class="block font-bold text-slate-700 mb-1">国旗 Emoji</label>
              <input type="text" v-model="newCountryForm.flag" placeholder="如: 🇨🇱 / 🇵🇪 / 🌐" class="w-full border rounded p-2 text-center text-base">
            </div>
          </div>
          <div class="p-3 bg-indigo-50/60 rounded-lg border border-indigo-100 flex items-center gap-2">
            <input type="checkbox" id="add_country_is_eu" v-model="newCountryForm.is_eu" class="rounded text-indigo-600 focus:ring-indigo-500">
            <label for="add_country_is_eu" class="text-xs text-indigo-950 font-medium cursor-pointer">
              属于欧盟成员国 (计价时未包税线路将自动加 3 欧关税拉平)
            </label>
          </div>
        </div>
        <div class="flex items-center justify-end gap-2 pt-2">
          <button @click="showAddCountryModal = false" class="px-3 py-1.5 text-xs text-slate-600 hover:bg-slate-100 rounded">取消</button>
          <button @click="confirmAddCountry" class="px-4 py-1.5 text-xs font-bold bg-indigo-600 hover:bg-indigo-700 text-white rounded">确认添加并选用</button>
        </div>
      </div>
    </div>

  </div>

  <!-- 核心逻辑脚本 -->
  <script>
    // 内置初始种子数据（彻底解决 file:// 本地访问 CORS 限制与版本无缝升级）
    const SEED_DATA = ''' + db_json + ''';

    // 内置万邦整表测试范例文本
    const SAMPLE_WANB_EXCEL = `''' + sample_wanb_text + '''`;

    const { createApp, ref, computed, onMounted, watch } = Vue;

    createApp({
      setup() {
        const currentTab = ref('compare');
        const entryMode = ref('batch'); // 'batch' or 'single'

        // 全局设置
        const settings = ref({
          eur_rate: 7.85 // 欧盟3欧关税结算汇率
        });

        // 用户输入
        const selectedCountry = ref('US');
        const selectedAttributes = ref(['general', 'battery']);
        const inputWeight = ref(0.50);
        const inputL = ref(20);
        const inputW = ref(15);
        const inputH = ref(10);
        const domesticShippingFee = ref(6.0);
        const usCoverageFilter = ref('all');
        const chartMaxWeight = ref(5.0);

        // 线路与基础数据
        const attributes = ref([]);
        const countries = ref([]);
        const carriers = ref([]);
        const routes = ref([]);

        // 快捷国家
        const quickCountries = [
          { code: 'US', name: '美国', flag: '🇺🇸', is_eu: false },
          { code: 'DE', name: '德国', flag: '🇩🇪', is_eu: true },
          { code: 'FR', name: '法国', flag: '🇫🇷', is_eu: true },
          { code: 'UK', name: '英国', flag: '🇬🇧', is_eu: false },
          { code: 'CA', name: '加拿大', flag: '🇨🇦', is_eu: false },
          { code: 'AU', name: '澳大利亚', flag: '🇦🇺', is_eu: false },
          { code: 'MX', name: '墨西哥', flag: '🇲🇽', is_eu: false },
          { code: 'BR', name: '巴西', flag: '🇧🇷', is_eu: false },
          { code: 'NZ', name: '新西兰', flag: '🇳🇿', is_eu: false },
          { code: 'IT', name: '意大利', flag: '🇮🇹', is_eu: true },
          { code: 'ES', name: '西班牙', flag: '🇪🇸', is_eu: true },
          { code: 'NL', name: '荷兰', flag: '🇳🇱', is_eu: true }
        ];

        // 录入与编辑线路状态
        const editingRouteId = ref(null);
        const newRoute = ref({
          carrier: '万邦速达',
          name: '',
          code: '',
          country: 'US',
          attribute: 'battery',
          coverage_type: 'nationwide',
          is_tax_included: false,
          transit_days: '8-12工作日',
          max_weight: 30.0,
          max_dimensions: '60*40*40cm',
          volumetric_factor: 6000
        });

        const pasteText = ref('');
        const parsedTiers = ref([]);

        // 批量录入大表状态
        const batchCarrier = ref('万邦速达');
        const batchAttribute = ref('battery');
        const batchTaxMode = ref('tax_included'); // 默认优先包税渠道或者方便用户直接导入
        const batchOverwriteStrategy = ref('overwrite');
        const batchPasteText = ref('');
        const batchParsedRoutes = ref([]);

        // 线路管理筛选
        const manageFilterCountry = ref('ALL');
        const manageFilterCarrier = ref('ALL');

        // 国家搜索与管理
        const countrySearchQuery = ref('');
        const showAddCountryModal = ref(false);
        const newCountryForm = ref({ code: '', name: '', flag: '🌐', is_eu: false });

        // 新增属性弹窗
        const showAddAttrModal = ref(false);
        const newAttrForm = ref({ id: '', name: '', desc: '' });

        // Chart 实例
        let chartInstance = null;

        // 加载数据 (版本号 v3 升级合并机制)
        const loadInitialData = async () => {
          const cached = localStorage.getItem('shipping_optimizer_data_v4');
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
        };

        const saveToStorage = () => {
          const payload = {
            version: 4,
            attributes: attributes.value,
            countries: countries.value,
            carriers: carriers.value,
            routes: routes.value
          };
          localStorage.setItem('shipping_optimizer_data_v4', JSON.stringify(payload));
        };

        // 计算单条线路运费
        const calculateRouteCost = (r, w, l, w_dim, h, domFee) => {
          let volW = 0;
          if (r.volumetric_factor && r.volumetric_factor > 0) {
            volW = (l * w_dim * h) / r.volumetric_factor;
          }
          const chargeableWeight = Math.max(w, volW);
          const isVolumetric = volW > w;

          let appliedRate = 0;
          let appliedFixedFee = 0;
          let matchedTier = null;

          if (r.tiers && r.tiers.length > 0) {
            for (const tier of r.tiers) {
              if (chargeableWeight > tier.min_w && chargeableWeight <= tier.max_w) {
                matchedTier = tier;
                break;
              }
            }
            if (!matchedTier) {
              if (chargeableWeight <= r.tiers[0].min_w) matchedTier = r.tiers[0];
              else matchedTier = r.tiers[r.tiers.length - 1];
            }
          }

          if (matchedTier) {
            appliedRate = matchedTier.rate_per_kg;
            appliedFixedFee = matchedTier.fixed_fee;
            const effectiveWeight = Math.max(chargeableWeight, matchedTier.min_bill_w || 0.03);
            const freightAndFee = (effectiveWeight * appliedRate) + appliedFixedFee;

            let customsDutyRmb = 0;
            const isEuCountry = countries.value.some(c => c.code === r.country && c.is_eu);
            if (isEuCountry && !r.is_tax_included) {
              customsDutyRmb = 3.0 * settings.value.eur_rate;
            }

            const domesticFee = r.carrier.includes('云途') ? 0 : domFee;
            const totalCost = freightAndFee + customsDutyRmb + domesticFee;

            return {
              route: r,
              chargeableWeight,
              isVolumetric,
              appliedRate,
              appliedFixedFee,
              freightAndFee,
              customsDutyRmb,
              domesticFee,
              totalCost
            };
          }

          return null;
        };

        // 排序后的全部国家（常用排前面）
        const sortedCountries = computed(() => {
          const priority = ['US', 'DE', 'FR', 'UK', 'CA', 'AU', 'MX', 'BR', 'NZ', 'IT', 'ES', 'NL'];
          return [...countries.value].sort((a, b) => {
            const idxA = priority.indexOf(a.code);
            const idxB = priority.indexOf(b.code);
            if (idxA !== -1 && idxB !== -1) return idxA - idxB;
            if (idxA !== -1) return -1;
            if (idxB !== -1) return 1;
            return a.name.localeCompare(b.name, 'zh-CN');
          });
        });

        // 搜索过滤后的国家列表
        const filteredCountriesList = computed(() => {
          if (!countrySearchQuery.value.trim()) return sortedCountries.value;
          const q = countrySearchQuery.value.trim().toLowerCase();
          return sortedCountries.value.filter(c => 
            c.name.toLowerCase().includes(q) || c.code.toLowerCase().includes(q)
          );
        });

        const isCurrentCountryEu = computed(() => {
          const c = countries.value.find(x => x.code === selectedCountry.value);
          return c ? c.is_eu : false;
        });

        // 当前符合条件的横向大PK比价列表
        const comparedRoutes = computed(() => {
          if (!selectedCountry.value || selectedAttributes.value.length === 0) return [];

          let matched = routes.value.filter(r => {
            if (r.country !== selectedCountry.value) return false;
            if (!selectedAttributes.value.includes(r.attribute)) return false;

            if (selectedCountry.value === 'US' && usCoverageFilter.value !== 'all') {
              if (usCoverageFilter.value === 'zip') {
                if (r.coverage_type !== 'commercial_zip' && r.coverage_type !== 'commercial_plus') return false;
              } else if (usCoverageFilter.value === 'nationwide') {
                if (r.coverage_type !== 'nationwide') return false;
              }
            }
            return true;
          });

          const results = [];
          for (const r of matched) {
            const res = calculateRouteCost(
              r,
              inputWeight.value,
              inputL.value,
              inputW.value,
              inputH.value,
              domesticShippingFee.value
            );
            if (res) results.push(res);
          }

          results.sort((a, b) => a.totalCost - b.totalCost);

          if (results.length > 0) {
            const minCost = results[0].totalCost;
            results.forEach(item => {
              item.diffVsBest = item.totalCost - minCost;
            });
          }

          return results;
        });

        // 临界重量段分析
        const weightSegments = ref([]);
        const calculateSegments = () => {
          const matched = routes.value.filter(r => {
            if (r.country !== selectedCountry.value) return false;
            if (!selectedAttributes.value.includes(r.attribute)) return false;
            return true;
          });

          if (matched.length === 0) {
            weightSegments.value = [];
            return;
          }

          const weights = [0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.45, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0, 1.2, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0];
          const segs = [];
          let currentBest = null;
          let startW = weights[0];

          weights.forEach((w, i) => {
            let lowestCost = Infinity;
            let lowestRoute = null;

            matched.forEach(r => {
              const res = calculateRouteCost(r, w, inputL.value, inputW.value, inputH.value, domesticShippingFee.value);
              if (res && res.totalCost < lowestCost) {
                lowestCost = res.totalCost;
                lowestRoute = r;
              }
            });

            if (lowestRoute) {
              if (!currentBest) {
                currentBest = lowestRoute;
                startW = w;
              } else if (currentBest.id !== lowestRoute.id) {
                if (i > 0) {
                  segs.push({
                    min_w: startW,
                    max_w: weights[i - 1],
                    route_name: `${currentBest.carrier} - ${currentBest.name}`,
                    transit: currentBest.transit_days
                  });
                }
                currentBest = lowestRoute;
                startW = w;
              }
            }
          });

          if (currentBest) {
            segs.push({
              min_w: startW,
              max_w: weights[weights.length - 1],
              route_name: `${currentBest.carrier} - ${currentBest.name}`,
              transit: currentBest.transit_days
            });
          }
          weightSegments.value = segs;
        };

        // 渲染折线图
        const renderChart = () => {
          const ctx = document.getElementById('costSensitivityChart');
          if (!ctx) return;

          calculateSegments();

          const maxW = chartMaxWeight.value;
          const stepCount = 50;
          const labels = [];
          const weightSteps = [];

          for (let i = 1; i <= stepCount; i++) {
            const w = (maxW / stepCount) * i;
            labels.push(w.toFixed(2) + 'kg');
            weightSteps.push(w);
          }

          const matched = routes.value.filter(r => {
            if (r.country !== selectedCountry.value) return false;
            if (!selectedAttributes.value.includes(r.attribute)) return false;
            return true;
          });

          const palette = [
            '#4f46e5', '#059669', '#d97706', '#dc2626', '#7c3aed', 
            '#0891b2', '#ea580c', '#db2777', '#2563eb', '#65a30d'
          ];

          const datasets = matched.map((r, idx) => {
            const data = weightSteps.map(w => {
              const res = calculateRouteCost(r, w, inputL.value, inputW.value, inputH.value, domesticShippingFee.value);
              return res ? parseFloat(res.totalCost.toFixed(2)) : null;
            });

            const color = palette[idx % palette.length];
            return {
              label: `${r.carrier} - ${r.name}`,
              data: data,
              borderColor: color,
              backgroundColor: color,
              borderWidth: 2,
              pointRadius: 1,
              pointHoverRadius: 5,
              tension: 0.1
            };
          });

          if (chartInstance) chartInstance.destroy();

          chartInstance = new Chart(ctx, {
            type: 'line',
            data: {
              labels: labels,
              datasets: datasets
            },
            options: {
              responsive: true,
              maintainAspectRatio: false,
              interaction: {
                mode: 'index',
                intersect: false
              },
              plugins: {
                tooltip: {
                  callbacks: {
                    label: function(context) {
                      return `${context.dataset.label}: ¥${context.parsed.y} 元`;
                    }
                  }
                },
                legend: {
                  position: 'bottom',
                  labels: { boxWidth: 12, font: { size: 11 } }
                }
              },
              scales: {
                y: {
                  title: { display: true, text: '真实到手总成本 (RMB)' }
                },
                x: {
                  title: { display: true, text: '包裹预估实重 (KG)' }
                }
              }
            }
          });
        };

        // ----------------------------------------------------
        // 模式一：多国家整表批量解析算法 (核心AI/算法增强)
        // ----------------------------------------------------
        const loadMasterWanbSample = () => {
          batchPasteText.value = SAMPLE_WANB_EXCEL;
        };

        const clearBatchParsed = () => {
          batchParsedRoutes.value = [];
          batchPasteText.value = '';
        };

        const setAllBatchTax = (isTax) => {
          batchParsedRoutes.value.forEach(r => {
            r.is_tax_included = isTax;
          });
        };

        const toggleRouteTax = (r) => {
          r.is_tax_included = !r.is_tax_included;
          saveToStorage();
        };

        const isCountryEu = (countryCode) => {
          const c = countries.value.find(x => x.code === countryCode);
          return c ? c.is_eu : false;
        };

        const totalBatchTiers = computed(() => {
          return batchParsedRoutes.value.reduce((acc, r) => acc + (r.tiers ? r.tiers.length : 0), 0);
        });

        const batchCountryCount = computed(() => {
          const set = new Set(batchParsedRoutes.value.map(r => r.country));
          return set.size;
        });

        const parseBatchMasterTable = () => {
          if (!batchPasteText.value.trim()) {
            alert('请先在文本框中粘贴包含多国家报价的 Excel 文本内容！');
            return;
          }

          const lines = batchPasteText.value.split('\\n');
          const results = [];

          let curCountryName = '';
          let curProduct = '';
          let curCode = '';
          let curTransit = '8-12工作日';
          let curMaxW = 30.0;
          let curDims = '60*40*40cm';
          let curZone = '';
          let curTiers = [];

          const finishCurrentRoute = () => {
            if (curCountryName && curTiers.length > 0) {
              // 匹配或自动注册国家
              let cObj = countries.value.find(c => c.name === curCountryName || c.code === curCountryName);
              if (!cObj) {
                // 自动注册国家
                const generatedCode = curCountryName.slice(0, 3).toUpperCase();
                cObj = {
                  code: generatedCode,
                  name: curCountryName,
                  flag: '🌐',
                  is_eu: false
                };
                countries.value.push(cObj);
              }

              let rName = curProduct;
              let rCode = curCode || 'EXP';
              if (curZone) {
                rName += ` (${curZone})`;
                const zM = curZone.match(/\\d+/);
                rCode += zM ? `-AU-Z${zM[0]}` : `-${curZone}`;
              }

              let isTax = false;
              const isEu = countries.value.some(c => c.code === cObj.code && c.is_eu);
              if (!isEu) {
                isTax = true; // 非欧盟国家不征收欧盟3欧税
              } else {
                if (batchTaxMode.value === 'tax_included') {
                  isTax = true;
                } else if (batchTaxMode.value === 'not_tax_included') {
                  isTax = false;
                } else {
                  // 智能自动识别
                  const low = (rName + ' ' + rCode).toLowerCase();
                  const taxKeywords = ['包税', '免税', '含税', '包关税', '包3欧', 'ddp', '双清', '优选', '保税', '-p', 'plus'];
                  if (taxKeywords.some(k => low.includes(k)) || (low.includes('包') && (low.includes('税') || low.includes('关税')))) {
                    isTax = true;
                  } else {
                    isTax = false;
                  }
                }
              }

              results.push({
                carrier: batchCarrier.value || '万邦速达',
                name: rName,
                code: rCode,
                country: cObj.code,
                country_name: curCountryName,
                flag: cObj.flag || '🌐',
                attribute: batchAttribute.value || 'battery',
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
          };

          for (const line of lines) {
            const rawL = line.trim();
            if (!rawL) continue;
            const parts = line.split('\\t').map(p => p.trim());
            const p0 = parts[0] || '';

            // 判断是否是新国家的起始行
            let matchedCountry = null;
            for (const c of countries.value) {
              if (p0 === c.name || p0 === c.code || (p0.length >= 2 && p0.startsWith(c.name))) {
                matchedCountry = c.name;
                break;
              }
            }

            if (matchedCountry) {
              finishCurrentRoute();
              curCountryName = matchedCountry;
              curProduct = parts[1] || '专线挂号含电';
              curCode = parts[2] || 'EUSLR';

              let transit = parts[3] || '8-12工作日';
              if (transit.includes('--')) transit = transit.replace('--', '-') + '工作日';
              else if (transit.includes('-') && !transit.endsWith('工作日')) transit += '工作日';
              curTransit = transit;

              const wLimStr = parts[4] || '30';
              const mW = wLimStr.match(/(\\d+(?:\\.\\d+)?)/g);
              curMaxW = mW ? parseFloat(mW[mW.length - 1]) : 30.0;

              curDims = (parts[5] || '60*40*40cm').replace(/[\\"\\n]/g, ' ');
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
              // 属于当前国家的后续重量阶梯行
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
                const wm = p.match(/^([0-9.]+)[^0-9.]+([0-9.]+)\\s*K?G?$/i);
                if (wm) {
                  wMatch = wm;
                  for (let j = i + 1; j < parts.length; j++) {
                    const nextP = parts[j];
                    const valM = nextP.match(/^([0-9]+(?:\\.[0-9]+)?)$/);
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

          if (results.length === 0) {
            alert('未能从粘贴文本中识别出任何国家或阶梯行，请确保从 Excel 复制了完整的单元格。');
            return;
          }

          batchParsedRoutes.value = results;
        };

        // 一键全量入库或覆盖
        const saveBatchRoutes = () => {
          if (batchParsedRoutes.value.length === 0) return;

          let updatedCount = 0;
          let addedCount = 0;

          batchParsedRoutes.value.forEach(newR => {
            // 匹配已有线路
            const existingIdx = routes.value.findIndex(r => 
              r.carrier === newR.carrier &&
              r.country === newR.country &&
              ((r.code && newR.code && r.code.toLowerCase() === newR.code.toLowerCase()) || r.name === newR.name)
            );

            const routeObj = {
              id: existingIdx !== -1 ? routes.value[existingIdx].id : `custom_${Date.now()}_${Math.random().toString(36).substring(2, 7)}`,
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
              volumetric_factor: newR.volumetric_factor,
              tiers: JSON.parse(JSON.stringify(newR.tiers))
            };

            if (existingIdx !== -1) {
              if (batchOverwriteStrategy.value === 'overwrite') {
                routes.value[existingIdx] = routeObj;
                updatedCount++;
              }
            } else {
              routes.value.unshift(routeObj);
              addedCount++;
            }
          });

          saveToStorage();
          alert(`🎉 批量导入大功告成！\\n\\n共覆盖更新 ${updatedCount} 条已有线路，新增入库 ${addedCount} 条全新线路。\\n现已有完整线路 ${routes.value.length} 条，立即生效！`);
          batchParsedRoutes.value = [];
          batchPasteText.value = '';
        };

        // ----------------------------------------------------
        // 模式二：单线路录入与编辑
        // ----------------------------------------------------
        const parsePastedText = () => {
          if (!pasteText.value.trim()) {
            alert('请先在文本框中粘贴从 Excel 复制的单元格数据');
            return;
          }

          const lines = pasteText.value.trim().split('\\n');
          const tiers = [];

          for (const line of lines) {
            const clean = line.trim();
            if (!clean) continue;
            const parts = clean.split(/\\t+|\\s{2,}/);
            
            let weightPart = parts[0] || '';
            let rate = null;
            let fee = null;

            let min_w = 0;
            let max_w = 0;

            const wMatch = weightPart.match(/([0-9.]+)[^0-9.]+([0-9.]+)/);
            if (wMatch) {
              min_w = parseFloat(wMatch[1]);
              max_w = parseFloat(wMatch[2]);
            }

            for (let i = 1; i < parts.length; i++) {
              const val = parseFloat(parts[i]);
              if (!isNaN(val)) {
                if (rate === null) rate = val;
                else if (fee === null) {
                  fee = val;
                  break;
                }
              }
            }

            if (max_w > 0 && rate !== null) {
              tiers.push({
                min_w: min_w,
                max_w: max_w,
                rate_per_kg: rate,
                fixed_fee: fee !== null ? fee : 0,
                min_bill_w: clean.includes('50G') ? 0.05 : 0.03
              });
            }
          }

          if (tiers.length === 0) {
            alert('未能自动识别出阶梯数据，请检查格式或点击右上角范例测试');
          } else {
            parsedTiers.value = tiers;
          }
        };

        const loadExamplePaste = () => {
          pasteText.value = `0-0.1KG\\t51\\t21\\n0.101-0.2KG\\t73\\t20\\n0.201-0.7KG\\t73\\t18\\n0.701-1KG\\t74\\t11\\n1.001-8KG\\t68\\t11`;
          newRoute.value.carrier = '万邦速达';
          newRoute.value.name = '万邦特惠含电-精选邮编范例';
          newRoute.value.code = 'USECSLR-ZIP-EX';
        };

        const addManualTier = () => {
          const last = parsedTiers.value[parsedTiers.value.length - 1];
          const min_w = last ? last.max_w : 0;
          parsedTiers.value.push({
            min_w: min_w,
            max_w: min_w + 1.0,
            rate_per_kg: 50,
            fixed_fee: 15,
            min_bill_w: 0.05
          });
        };

        const removeTier = (idx) => {
          parsedTiers.value.splice(idx, 1);
        };

        const startEditRoute = (r) => {
          entryMode.value = 'single';
          editingRouteId.value = r.id;
          newRoute.value = {
            carrier: r.carrier,
            name: r.name,
            code: r.code,
            country: r.country,
            attribute: r.attribute,
            coverage_type: r.coverage_type,
            is_tax_included: r.is_tax_included,
            transit_days: r.transit_days,
            max_weight: r.max_weight,
            max_dimensions: r.max_dimensions,
            volumetric_factor: r.volumetric_factor
          };
          parsedTiers.value = JSON.parse(JSON.stringify(r.tiers));
          window.scrollTo({ top: 0, behavior: 'smooth' });
        };

        const cancelEdit = () => {
          editingRouteId.value = null;
          parsedTiers.value = [];
          pasteText.value = '';
          newRoute.value.name = '';
          newRoute.value.code = '';
        };

        const saveNewRoute = () => {
          if (!newRoute.value.name || !newRoute.value.carrier) {
            alert('请完整填写服务商和线路名称');
            return;
          }
          if (parsedTiers.value.length === 0) {
            alert('请至少包含一个有效的重量阶梯');
            return;
          }

          if (editingRouteId.value) {
            const idx = routes.value.findIndex(r => r.id === editingRouteId.value);
            if (idx !== -1) {
              routes.value[idx] = {
                ...routes.value[idx],
                carrier: newRoute.value.carrier,
                name: newRoute.value.name,
                code: newRoute.value.code || routes.value[idx].code,
                country: newRoute.value.country,
                attribute: newRoute.value.attribute,
                coverage_type: newRoute.value.coverage_type,
                is_tax_included: newRoute.value.is_tax_included,
                transit_days: newRoute.value.transit_days || '8-12工作日',
                max_weight: newRoute.value.max_weight || 30.0,
                max_dimensions: newRoute.value.max_dimensions || '标准尺寸',
                volumetric_factor: newRoute.value.volumetric_factor || 6000,
                tiers: JSON.parse(JSON.stringify(parsedTiers.value))
              };
              saveToStorage();
              alert(`✅ 线路【${newRoute.value.name}】的价格表已成功覆盖更新！`);
              cancelEdit();
              return;
            }
          }

          const existingIdx = routes.value.findIndex(r => 
            (newRoute.value.code && r.code.toLowerCase() === newRoute.value.code.toLowerCase() && r.country === newRoute.value.country) ||
            (r.carrier === newRoute.value.carrier && r.name === newRoute.value.name && r.country === newRoute.value.country && r.attribute === newRoute.value.attribute)
          );

          if (existingIdx !== -1) {
            const existRoute = routes.value[existingIdx];
            if (confirm(`检测到已有线路【${existRoute.carrier} - ${existRoute.name} (${existRoute.code})】与当前录入高度一致。\\n\\n是否直接【覆盖更新】该线路的价格表？`)) {
              routes.value[existingIdx] = {
                ...existRoute,
                carrier: newRoute.value.carrier,
                name: newRoute.value.name,
                code: newRoute.value.code || existRoute.code,
                country: newRoute.value.country,
                attribute: newRoute.value.attribute,
                coverage_type: newRoute.value.coverage_type,
                is_tax_included: newRoute.value.is_tax_included,
                transit_days: newRoute.value.transit_days || '8-12工作日',
                max_weight: newRoute.value.max_weight || 30.0,
                max_dimensions: newRoute.value.max_dimensions || '标准尺寸',
                volumetric_factor: newRoute.value.volumetric_factor || 6000,
                tiers: JSON.parse(JSON.stringify(parsedTiers.value))
              };
              saveToStorage();
              alert(`✅ 已成功覆盖更新已有线路【${existRoute.name}】！`);
              parsedTiers.value = [];
              pasteText.value = '';
              return;
            }
          }

          const id = 'custom_' + Date.now();
          const routeObj = {
            id: id,
            carrier: newRoute.value.carrier,
            name: newRoute.value.name,
            code: newRoute.value.code || id,
            country: newRoute.value.country,
            attribute: newRoute.value.attribute,
            coverage_type: newRoute.value.coverage_type,
            is_tax_included: newRoute.value.is_tax_included,
            transit_days: newRoute.value.transit_days || '8-12工作日',
            max_weight: newRoute.value.max_weight || 30.0,
            max_dimensions: newRoute.value.max_dimensions || '标准尺寸',
            volumetric_factor: newRoute.value.volumetric_factor || 6000,
            tiers: JSON.parse(JSON.stringify(parsedTiers.value))
          };

          routes.value.unshift(routeObj);
          saveToStorage();
          alert(`✅ 路线【${routeObj.name}】已成功新增入库并生效！`);
          parsedTiers.value = [];
          pasteText.value = '';
        };

        const deleteRoute = (id) => {
          if (confirm('确定要删除该线路吗？此操作无法撤销。')) {
            routes.value = routes.value.filter(r => r.id !== id);
            saveToStorage();
          }
        };

        // 线路管理列表过滤
        const filteredManageRoutes = computed(() => {
          return routes.value.filter(r => {
            const countryMatch = manageFilterCountry.value === 'ALL' || r.country === manageFilterCountry.value;
            const carrierMatch = manageFilterCarrier.value === 'ALL' || r.carrier === manageFilterCarrier.value;
            return countryMatch && carrierMatch;
          });
        });

        // 国家管理
        const isProtectedCountry = (code) => {
          return ['US', 'UK', 'DE', 'FR', 'CA', 'AU'].includes(code);
        };

        const confirmAddCountry = () => {
          if (!newCountryForm.value.name || !newCountryForm.value.code) {
            alert('请完整填写国家名称和二字代码');
            return;
          }
          const cCode = newCountryForm.value.code.trim().toUpperCase();
          if (countries.value.some(c => c.code === cCode)) {
            alert('该国家代码已存在');
            return;
          }
          const cObj = {
            code: cCode,
            name: newCountryForm.value.name.trim(),
            flag: newCountryForm.value.flag.trim() || '🌐',
            is_eu: newCountryForm.value.is_eu
          };
          countries.value.push(cObj);
          saveToStorage();
          showAddCountryModal.value = false;
          // 若在单线路录入界面，自动选用
          newRoute.value.country = cCode;
          alert(`✅ 国家【${cObj.name} (${cObj.code})】添加成功并已自动选定！`);
          newCountryForm.value = { code: '', name: '', flag: '🌐', is_eu: false };
        };

        const toggleCountryEu = (code) => {
          const c = countries.value.find(x => x.code === code);
          if (c) {
            c.is_eu = !c.is_eu;
            saveToStorage();
          }
        };

        const deleteCountry = (code) => {
          if (confirm(`确定要删除国家【${code}】吗？`)) {
            countries.value = countries.value.filter(c => c.code !== code);
            saveToStorage();
          }
        };

        // 属性管理
        const isDefaultAttr = (id) => {
          return ['general', 'battery'].includes(id);
        };

        const confirmAddAttr = () => {
          if (!newAttrForm.value.id || !newAttrForm.value.name) {
            alert('请填写属性ID和显示名称');
            return;
          }
          if (attributes.value.some(a => a.id === newAttrForm.value.id)) {
            alert('该属性ID已存在，请换一个英文标识');
            return;
          }
          attributes.value.push({
            id: newAttrForm.value.id.trim(),
            name: newAttrForm.value.name.trim(),
            desc: newAttrForm.value.desc.trim()
          });
          saveToStorage();
          showAddAttrModal.value = false;
          newAttrForm.value = { id: '', name: '', desc: '' };
        };

        const deleteAttr = (id) => {
          if (confirm('确定删除该商品属性分类吗？已有分配给该属性的线路将无法被筛选。')) {
            attributes.value = attributes.value.filter(a => a.id !== id);
            selectedAttributes.value = selectedAttributes.value.filter(x => x !== id);
            saveToStorage();
          }
        };

        // 备份与恢复
        const exportDatabase = () => {
          const payload = {
            export_time: new Date().toISOString(),
            version: 4,
            attributes: attributes.value,
            countries: countries.value,
            carriers: carriers.value,
            routes: routes.value
          };
          const blob = new Blob([JSON.stringify(payload, null, 2)], { type: 'application/json' });
          const url = URL.createObjectURL(blob);
          const a = document.createElement('a');
          a.href = url;
          a.download = `shipping_optimizer_backup_${new Date().toISOString().slice(0,10)}.json`;
          a.click();
          URL.revokeObjectURL(url);
        };

        const importDatabase = (event) => {
          const file = event.target.files[0];
          if (!file) return;
          const reader = new FileReader();
          reader.onload = (e) => {
            try {
              const data = JSON.parse(e.target.result);
              if (data.routes && data.attributes) {
                attributes.value = data.attributes;
                countries.value = data.countries;
                carriers.value = data.carriers;
                routes.value = data.routes;
                saveToStorage();
                alert('数据恢复成功！');
              } else {
                alert('导入的文件格式不正确，缺少必要的 routes 或 attributes 字段');
              }
            } catch (err) {
              alert('JSON 解析失败，文件损坏');
            }
          };
          reader.readAsText(file);
        };

        const resetToSeedData = async () => {
          if (confirm('确定要恢复为系统初始种子数据吗？您的自定义录入将被重置。')) {
            localStorage.removeItem('shipping_optimizer_data_v4');
            localStorage.removeItem('shipping_optimizer_data_v2');
            await loadInitialData();
            alert('已成功重置为初始种子数据库 (49国 / 67条线路)！');
          }
        };

        // 辅助显示方法
        const getAttributeName = (id) => {
          const a = attributes.value.find(x => x.id === id);
          return a ? a.name : id;
        };

        const getCountryName = (code) => {
          const c = countries.value.find(x => x.code === code);
          return c ? c.name : code;
        };

        const getRouteCount = (country, attrId) => {
          return routes.value.filter(r => r.country === country && r.attribute === attrId).length;
        };

        const getAttributeBadgeClass = (attr) => {
          switch (attr) {
            case 'general': return 'bg-emerald-100 text-emerald-800';
            case 'battery': return 'bg-amber-100 text-amber-800';
            case 'sensitive': return 'bg-rose-100 text-rose-800';
            case 'cosmetics': return 'bg-pink-100 text-pink-800';
            case 'clothing': return 'bg-blue-100 text-blue-800';
            case 'imitation': return 'bg-purple-100 text-purple-800';
            default: return 'bg-slate-100 text-slate-700';
          }
        };

        const getCoverageBadgeClass = (type) => {
          switch (type) {
            case 'commercial_zip': return 'bg-cyan-100 text-cyan-800 border border-cyan-300';
            case 'commercial_plus': return 'bg-blue-100 text-blue-800 border border-blue-300';
            default: return 'bg-emerald-50 text-emerald-700 border border-emerald-200';
          }
        };

        const getCoverageLabel = (type) => {
          switch (type) {
            case 'commercial_zip': return '商派/精选(局部)';
            case 'commercial_plus': return '商派扩区(PLUS)';
            default: return '全网覆盖/统派';
          }
        };

        // 监听 Tab 切换渲染图表
        watch(currentTab, (newTab) => {
          if (newTab === 'chart') {
            setTimeout(() => renderChart(), 100);
          }
        });

        watch([selectedCountry, selectedAttributes, domesticShippingFee, chartMaxWeight], () => {
          if (currentTab.value === 'chart') {
            renderChart();
          }
        }, { deep: true });

        onMounted(() => {
          loadInitialData();
        });

        return {
          currentTab,
          entryMode,
          settings,
          selectedCountry,
          selectedAttributes,
          inputWeight,
          inputL,
          inputW,
          inputH,
          domesticShippingFee,
          usCoverageFilter,
          chartMaxWeight,
          attributes,
          countries,
          carriers,
          routes,
          quickCountries,
          sortedCountries,
          filteredCountriesList,
          isCurrentCountryEu,
          comparedRoutes,
          weightSegments,
          newRoute,
          pasteText,
          editingRouteId,
          startEditRoute,
          cancelEdit,
          parsedTiers,
          batchCarrier,
          batchAttribute,
          batchTaxMode,
          batchOverwriteStrategy,
          setAllBatchTax,
          toggleRouteTax,
          isCountryEu,
          batchPasteText,
          batchParsedRoutes,
          totalBatchTiers,
          batchCountryCount,
          loadMasterWanbSample,
          clearBatchParsed,
          parseBatchMasterTable,
          saveBatchRoutes,
          manageFilterCountry,
          manageFilterCarrier,
          filteredManageRoutes,
          countrySearchQuery,
          showAddCountryModal,
          newCountryForm,
          isProtectedCountry,
          confirmAddCountry,
          toggleCountryEu,
          deleteCountry,
          showAddAttrModal,
          newAttrForm,
          getAttributeName,
          getCountryName,
          getRouteCount,
          getAttributeBadgeClass,
          getCoverageBadgeClass,
          getCoverageLabel,
          parsePastedText,
          loadExamplePaste,
          addManualTier,
          removeTier,
          saveNewRoute,
          deleteRoute,
          isDefaultAttr,
          confirmAddAttr,
          deleteAttr,
          exportDatabase,
          importDatabase,
          resetToSeedData
        };
      }
    }).mount('#app');
  </script>
</body>
</html>
'''

with open('/Users/a001/.gemini/antigravity/scratch/shipping-optimizer/index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Successfully generated index.html, file size: {len(html_content)} bytes.")
