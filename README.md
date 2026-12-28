# 猫咪几岁了 · Cat Age Tool V1.1.0

免费、离线、中文移动优先单页工具。不用服务器、接口、外部字体或图片、第三方依赖、账号、广告、分析追踪。输入示例猫可直接修改，即时换算。照片只在当前页面内存中读取、绘制，不上传、不存储；主动保存相册之后由系统及用户管理。无需 `npm install`。

## 本地预览

直接用浏览器打开根目录 `index.html`，或在仓库根运行 `python3 -m http.server 8000` 后打开 `http://localhost:8000`。下载卡片是实际编码的 900×1200 3:4 PNG。非网络依赖的系统字体、原创猫图案、Canvas；JPEG/PNG/WebP 猫咪照片≤15MB、≤1600万像素，不支持 HEIC/视频。照片选择失败保留原图，移除或重新加载清空。猫龄输入及照片没有持久缓存。V1.1 仅健康档案在 Pages 使用当前设备的 localStorage，拒绝或损坏时明确告知；照片和健康记录互不绑定，健康资料不会进入晒图卡。示例不是实际猫咪资料。

## 功能和计算边界

- 猫名（最长16字）、生日或整数岁+月、体重、绝育状态及活动量；0–30岁，0.1–25kg；生日按本地日历计算完整月龄，未提供生日时卡片明确显示不能计算倒计时；闰年2月29日出生在平年按2月28日作为该年生日参考。
- 人类年龄是对比估算，不是生理年龄。依据 2010 AAFP–AAHA《Feline Life Stage Guidelines》第71页的年龄参考图及 iCatCare 公布的月龄表。月龄参考点为 0–7、12、18、24个月；未列月份线性插值（四舍五入显示至0.1岁）；1岁=15、2岁=24，之后每增加1年加4岁。25岁以上是相同公式的延伸估算，非指南表格值。
- 2021 AAHA/AAFP 指南实际为四个年龄阶段（幼猫<1岁、青年/young adult 1–6岁、成熟/mature 7–10岁、老年>10岁），另有非年龄特定的临终阶段；本工具为满足显示需求，将 young adult 细分为「青年」1至不足3岁、「成年」3至不足7岁，不冒称官方五年龄阶段。按完整月龄，120月仍成熟，121月进入老年。三条护理提示为通用概述，不诊断疾病。
- `RER = 70 × kg^0.75`；`每日热量 = RER × 系数`。AAHA 2021 营养指南 Box 1 通用系数为不活动/易胖1.0、绝育成年1.2–1.4、未绝育成年1.4–1.6、生长期2.5。因此工具示例映射为低（1.0）、中（已绝育1.2/未绝育1.4）、高（已绝育1.4/未绝育1.6）；活动小类不是指南规定的诊疗阈值。2–11个月使用生长期2.5估算，不细分绝育及活动；不足2个月不输出干粮或维持热量，提示专业指导。老年使用成人系数仅为起点，疾病、孕哺、体重异常或生长期实际需求需兽医指导。
- 每日全干粮克数 = 估算热量 ÷ 能量密度（示例3.8 kcal/g = 3800 kcal/kg，可输入实际标签数值；有效范围1–8 kcal/g）。混喂需减去其他食品热量；不是喂养处方，不以粮食包装示例保证健康。
- 900×1200 SVG式本地 Canvas 晒图卡：猫名、猫龄大数字、生命阶段和生日倒计时，可用自选照片。

## V1.1 健康护理与记录

- **常识卡 / 急症信号：** 呕吐、腹泻、食欲下降、排尿异常、眼鼻/呼吸道症状、皮肤瘙痒。从首页进入健康模块，置顶红旗：尿频却无尿、呼吸困难、昏迷/倒地、抽搐、疑似中毒立即就兽医急诊。不让用户靠常识卡自行判断能否在家等待，不做自诊、治疗建议、药物推荐或剂量计算。每张卡列官方来源和带给兽医的观察项目。
- **疫苗记录：** 单猫档案；名称（猫三联/狂犬/其他）、用户记录的已接种/未接种/不清楚、实际日期与兽医告知下次日期（空白不替用户编造）。只显示已超过/当天/未到用户录入的计划日期，不推断免疫状态，也不自动生成补针时间。实际接种日期不能晚于今天；未接种/不清楚不能保留实际已接种日期。编辑、删除、清除确认。
- **医嘱用药记录：** 仅抄录兽医处方药名、剂型/给药方式、原文剂量及频率/时间、可选起止日期；添加实际给药/未给药的日期时间，支持编辑、删除、确认清除，不用药品数据库、不计算、不建议自行加倍、补服、停药，不提供给药方案。漏服/吐药/意外过量应联系兽医；未经处方不使用人用药，对乙酰氨基酚禁用于猫。没有给药记录不能推断已经给药。医嘱、日期和给药记录不进入晒图卡。
- **数据限制：** 单猫档案，变更上方猫名不会切换档案。仅此健康档案可保存：Pages 使用 localStorage；XHS 构建使用平台 `xhs.miniTool` Storage API（9.46+，读取/写入采用 encrypt:true，写后回读核验），拒绝、缺失、损坏时明确内存或失败状态，不回退浏览器存储，不覆盖损坏数据；清除需用户确认且回读验证。无云端、账号、分析追踪或后台提醒，换设备/清理缓存可能丢失。有记录不代表兽医确认。

### V1.1 健康护理来源（官方原文）

- [Cornell 呕吐](https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center/health-information/feline-health-topics/vomiting)
- [Cornell 腹泻](https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center/health-information/feline-health-topics/diarrhea)
- [Cornell 食欲下降](https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center/health-information/feline-health-topics/anorexia)
- [Cornell 排尿异常](https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center/health-information/feline-health-topics/feline-lower-urinary-tract-disease)
- [Cornell 呼吸道感染](https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center/health-information/feline-health-topics/respiratory-infections) 与 [呼吸困难](https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center/health-information/feline-health-topics/dyspnea-difficulty-breathing)
- [Cornell 皮肤疾病](https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center/health-information/feline-health-topics/feline-skin-diseases)
- [AVMA 宠物急救](https://www.avma.org/resources-tools/pet-owners/emergencycare/first-aid-tips-pet-owners)
- [AAHA/AAFP 2020 个体化接种](https://www.aaha.org/resources/2020-aahaaafp-feline-vaccination-guidelines/creating-an-individualized-plan/)
- [FDA 如何向兽医询问用药](https://www.fda.gov/animal-veterinary/animal-health-literacy/medications-your-pet-questions-your-vet)、[FDA 动物药物常见问题](https://www.fda.gov/animal-veterinary/safety-health/frequently-asked-questions-about-animal-drugs)

## 来源（权威原文）

1. [AAFP–AAHA Feline Life Stage Guidelines 2010，第71页年龄图](https://aaha.org/wp-content/uploads/globalassets/02-guidelines/feline-life-stage/felinelifestageguidelines.pdf)
2. [International Cat Care: How to tell your cat's age in human years](https://icatcare.org/articles/how-to-tell-your-cats-age-in-human-years)
3. [2021 AAHA/AAFP Feline Life Stage Guidelines](https://aaha.org/wp-content/uploads/globalassets/02-guidelines/feline-life-stage-2021/2021-aaha-aafp-feline-life-stage-guidelines.pdf)
4. [AAHA 2021 Nutrition Guidelines: Box 1 energy factors](https://www.aaha.org/wp-content/uploads/globalassets/02-guidelines/2021-nutrition-and-weight-management/resourcepdfs/nutritiongl_box1.pdf)

## GitHub Pages（PR 合并后由维护者决定执行）

在 GitHub Settings → Pages → Build and deployment，选 Deploy from a branch，选择 `main`、`/(root)` 并 Save；等待发布处理，访问 `https://eryueniao7350.github.io/cat-age-tool/`。本次只提供步骤，不启用 Pages、不合并 PR。仓库根的 `download.js` 实现通过 PNG data URI 的浏览器下载；不要将它上传到小红书容器。

## 小红书小工具 ZIP

根据[官方容器规范](https://miniapp-sandbox.xiaohongshu.com/minitool/doc)，运行 `npm run build:xhs`，将文件复制到 `dist-xhs/` 并把浏览器下载适配器替换为官方 `xhs.miniTool.saveImageToPhotosAlbum`（客户端9.42+，严格版本检查）。官方线上安全检查 JS-MEDIA-001 要求相册写入直接位于真实用户点击回调内；构建时将网站下载回调替换为独立 XHS 回调，保留保存前确认、拒绝/取消/未知回执处理。使用官方 minitool-zip-builder 1.11.1 审计目录及最终包。V1.1 根目录必须是以下8个文件，不能包含额外目录或测试/Node源：

```text
index.html
style.css
core.js
app.js
download.js
health-core.js
health.js
storage.js
```

`cd dist-xhs && zip -9 ../cat-age-tool-xhs-v1.1.0.zip index.html style.css core.js app.js download.js health-core.js health.js storage.js`。发布时只申请相册照片与视频（照片选择/保存）必需权限，不申请摄像头、麦克风、网络、AI、排行榜等能力。扫码验证前不要声称官方相册已实际保存。小红书版本无需外网、没有浏览器下载、WASM或后端接口；没有 SDK 或版本不足时不会假报成功。2026-12-28 V1.0 独立小红书预览已通过官方线上安全检查，已授权相册照片与视频（其余权限关闭），未提交审核或发布。V1.0 修正产物与已部署预览的五个文件曾逐一核对一致，历史清单见 `scripts/xhs-preview-manifest.json`；V1.1 尚未提交平台，需另获授权并验证。

## 测试

`npm test`（Node.js，无第三方依赖）：28 个原功能测试覆盖1个月、1/2/10/25岁等年龄边界、分期、5组热量系数、幼猫限制、非法输入、日期无效/未来/闰年/月末/本地时区与倒计时；另21个健康模型测试覆盖空白日期、无效/未来日期、接种状态、用药记录、重复时间、CRUD与坏JSON。

可选端到端回归 `python3 tests/ui.py`：使用已有 Python Playwright、Pillow 与本地 Chrome；脚本路径在 Mac 上，其他平台可调整。虚构猫图，不使用私人照片。320/375/430px，真实PNG下载（解码900×1200）、即时更新、无外部请求、错误图/超大图拒绝、照片移除；XHS适配器官方签名 mock 成功/拒绝/取消/无SDK各1套。7套浏览器场景通过。另 `python3 tests/health_ui.py`：3种移动宽度 Pages 健康记录增改删、给药状态、刷新持久化及清除；XHS SDK mock 正常/写失败/读失败/坏JSON/清除失败/无SDK，共9套健康场景。V1.1官方1.11.1目录与ZIP审核均通过（8文件、0警告）；尚未部署，线上安全检查及平台模拟器待新版本预览授权。V1.0 的线上修正包曾通过安全检查，官方桌面模拟器验证实时猫龄/热量、虚构图片导入及删除、相册保存前主动确认及取消，不写入真实相册。小红书 iOS/Android 真机扫码及实际相册写入仍待用户核验。由于未启用 GitHub Pages，网站发布URL也未实测。

年龄换算与喂食量为估算，不替代兽医建议。
