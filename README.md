# MINGTAI — 美国 B2B 户外照明官网

把原来的 toC 零售站改成了面向美国 **分销商 / 景观承包商 / 照明设计师 / OEM 客户** 的工厂站。没有购物车、没有零售价、没有评价——只有产品目录、工厂能力、贸易项目和询价。

- 公开预览：`https://leijiyong520-hue.github.io/mingtai-trade/`
- 本地：`http://127.0.0.1:4173/`
- 本地启动：`cd mingtai-trade && python3 -m http.server 4173`
- 重新生成：`python3 build.py`
- 零售版文件保留在 `../nowwdii/`，仅作对照，不再作为主站

---

## 1. 定位

**Factory-direct solid brass outdoor lighting for the American trade.**

- 品牌：MINGTAI / Yuyao Mingtai Tools Co., Ltd（使用客户提供的 MT logo）
- 工厂：浙江余姚，宁波 / 上海港
- 美国贸易处：BOOMMAI USA INC, Spokane, WA
- 质量体系：ISO 9001:2015
- 产品：14 个家族，38 页目录；黄铜 / 铜 / 不锈钢；12V、太阳能、水下
- 买家：分销商/经销商、景观承包商、设计师/规格师、酒店/商业项目
- 转化：Request a quote / Download catalog / Request spec sheet，而不是 Add to cart

---

## 2. 页面（8 个可索引页 + 404）

| 页面 | 作用 |
|---|---|
| `index.html` | 工厂定位、6 大品类、贸易项目、应用场景、流程、RFQ |
| `products.html` | 14 个产品家族，分类筛选，规格展开，PDF 下载 |
| `capabilities.html` | 铸造 / 机加工 / 表面 / 组装测试，材料与 OEM |
| `trade.html` | 三类贸易项目、商业条款、流程、Trade FAQ、RFQ |
| `applications.html` | 住宅 / 酒店 / 商业 / 公共景观，推荐家族 |
| `resources.html` | 目录、规格书、合规文件、买家 FAQ |
| `company.html` | 工厂故事、ISO、美国贸易处 |
| `contact.html` | RFQ 表单 + 工厂/贸易处地址 |
| `404.html` | `noindex` |

技术文件：`sitemap.xml`（8 个 URL）、`robots.txt`、`llms.txt`、`assets/MT-catalog.pdf`。

---

## 3. 与零售版的关键差异

| 零售版（nowwdii） | B2B 版（mingtai-trade） |
|---|---|
| 购物车 / 结账 / 零售价 | 无购物车、无价格，全部 RFQ |
| 消费者评价 / 30 天退货 | Trade FAQ、MOQ/交期/Incoterms、合规文件 |
| 5 个 SKU | 14 个工厂家族 |
| Nowwdii 品牌 | MINGTAI 工厂品牌 + MT logo |
| 规划器 / 30 秒布灯 | 项目 brief → 样品 → spec → 生产 → 装运 |
| 免运费 / 终身质保 | FOB Ningbo/Shanghai、按项目确认条款 |

---

## 4. SEO / GEO 实施

- 每页唯一 title（≤60）、meta description、canonical、OG/Twitter
- H1 单一；`Organization`（制造商实体）、`WebSite`、`CollectionPage` + `ItemList`、`BreadcrumbList`、`FAQPage`、`ContactPage`、`AboutPage`
- 产品目录静态 HTML：14 个家族的编号、材料、灯头、电压、IP 都在源码里，不依赖 JS
- 内部链接：产品 → 贸易/资源/联系；应用 → 产品；页脚 → 全站
- `sitemap.xml` / `robots.txt` / `llms.txt` / 404 noindex
- `llms.txt` 明确写出：MOQ、交期、认证、价格必须按项目确认，不要让 AI 编数字
- 每页的贸易主张都有边界：不承诺未持有的 ETL/UL listing，不写没有的 MOQ/交期
- 390px 移动端无横向滚动；RFQ 表单在移动端优先展示

**GEO 关键点**
- 面向“工厂/批发/供应商”的问题给 answer-first 内容（例如“MOQ 按项目确认”）
- 统一实体：Yuyao Mingtai Tools / MINGTAI / 余姚 / Ningbo / Spokane
- `llms.txt` 给 AI 明确的事实和“不要编造”的指令
- 资源页/贸易页的 FAQ 使用 `FAQPage`

---

## 5. 数据与素材

- 产品家族、编号、材料、灯头、IP 来自 `MT catalog.pdf`（21 个跨页 / 38 个内页）
- 产品图从 PDF 内嵌图片提取，未使用工厂照片（目前没有）
- 部分 PDF 数字字段字体编码损坏，未硬写功率/尺寸/流明；需要以工厂 spec sheet 为准
- 目录页/资源页明确写 “confirm current spec sheet”
- 原 Nowwdii 站的场景图仅用于示意；上线前建议拍真实工厂、产线、装柜、项目照片

---

## 6. 必须替换的占位信息

1. **域名**：当前 canonical / sitemap / schema 用公开预览地址 `https://leijiyong520-hue.github.io/mingtai-trade/`；正式上线换成真实域名后，改 `build.py` 的 `BASE` 并重新生成。
2. **邮箱**：`trade@mingtai-lighting.com` 是占位；换成真实 trade 邮箱。
3. **表单后端**：RFQ 表单目前只做前端成功态，不发送邮件；需接 CRM / 表单服务 / 邮件 API。
4. **电话/WhatsApp**：未提供，页脚与联系页没有假号码。
5. **认证**：页面写的是 “quote to ETL/UL/IP requirement”，没有声称具体 listing；如有证书，补到 `resources.html#compliance`。
6. **MOQ / 交期 / 付款**：全部写 “confirmed per program”；有真实政策后替换成具体数字。
7. **工厂照片 / 项目案例**：目前用产品图和场景图；补拍后替换。

---

## 7. 文件结构

```
mingtai-trade/
├── index.html / products.html / capabilities.html / trade.html
├── applications.html / resources.html / company.html / contact.html / 404.html
├── build.py              # 全部页面生成器
├── catalog_data.py       # 14 个家族的数据（来自 PDF）
├── assets/
│   ├── style.css         # 奶油 / 海军蓝 / 红 / 黄铜
│   ├── app.js            # 菜单 / 筛选 / RFQ 表单
│   ├── fonts/            # Cormorant + Inter
│   ├── img/              # 工厂图、场景图、catalog/
│   └── MT-catalog.pdf
├── sitemap.xml / robots.txt / llms.txt
└── preview/              # 交付截图
```

> 页面全部由 `build.py` 生成；改内容改 `build.py`（或 `catalog_data.py`），再运行 `python3 build.py`。

---

## 8. 下一步

1. 换真实域名 + trade 邮箱，接表单后端/CRM。
2. 补拍工厂、产线、质检、装柜、美国项目照片。
3. 确认 ETL/UL/ISO 文件与 MOQ/交期，替换占位表述。
4. 做 3–5 个美国项目案例（住宅 / 酒店 / 商业），带真实照片和 fixture 清单。
5. Search Console 提交 sitemap，监控 “brass landscape lighting manufacturer”“OEM landscape lighting”“wholesale path lights”。
