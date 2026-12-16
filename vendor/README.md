# 本地前端依赖（离线可用）

这些文件从官方 CDN 下载后放在本地，页面不再依赖 unpkg / jsDelivr / cdn.tailwindcss.com。
这样即使公司网络、代理或 CDN 故障，看板也不会出现「Vue 未挂载 → 页面全是 `{{ }}` 模板 / 乱码」。

| 文件 | 版本 | 许可 |
|---|---|---|
| `vue.global.prod.js` | Vue 3.5.47 | MIT |
| `chart.umd.min.js` | Chart.js 4.6.3 | MIT |
| `tailwind.js` | Tailwind CDN runtime 3.x | MIT |

下载日期：2026-12-16。升级时替换同名文件，并同步修改 HTML 里的 `?v=` 版本号。
