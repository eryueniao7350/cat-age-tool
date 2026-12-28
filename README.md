# 猫咪几岁了 · Cat Age Tool

免费、离线、中文移动优先单页工具。不用服务器、接口、外部字体或图片、第三方依赖、账号、广告、分析追踪。输入示例猫可直接修改，即时换算。照片只在当前页面内存中读取、绘制，不上传、不存储；主动保存相册之后由系统及用户管理。无需 `npm install`。

## 本地预览

直接用浏览器打开根目录 `index.html`，或在仓库根运行 `python3 -m http.server 8000` 后打开 `http://localhost:8000`。下载卡片是实际编码的 900×1200 3:4 PNG。非网络依赖的系统字体、原创猫图案、Canvas；JPEG/PNG/WebP 猫咪照片≤15MB、≤1600万像素，不支持 HEIC/视频。照片选择失败保留原图，移除或重新加载清空。页面没有持久缓存。示例不是实际猫咪资料。

## 功能和计算边界

- 猫名（最长16字）、生日或整数岁+月、体重、绝育状态及活动量；0–30岁，0.1–25kg；生日按本地日历计算完整月龄，未提供生日时卡片明确显示不能计算倒计时；闰年2月29日出生在平年按2月28日作为该年生日参考。
- 人类年龄是对比估算，不是生理年龄。依据 2010 AAFP–AAHA《Feline Life Stage Guidelines》第71页的年龄参考图及 iCatCare 公布的月龄表。月龄参考点为 0–7、12、18、24个月；未列月份线性插值（四舍五入显示至0.1岁）；1岁=15、2岁=24，之后每增加1年加4岁。25岁以上是相同公式的延伸估算，非指南表格值。
- 2021 AAHA/AAFP 指南实际为四个年龄阶段（幼猫<1岁、青年/young adult 1–6岁、成熟/mature 7–10岁、老年>10岁），另有非年龄特定的临终阶段；本工具为满足显示需求，将 young adult 细分为「青年」1至不足3岁、「成年」3至不足7岁，不冒称官方五年龄阶段。按完整月龄，120月仍成熟，121月进入老年。三条护理提示为通用概述，不诊断疾病。
- `RER = 70 × kg^0.75`；`每日热量 = RER × 系数`。AAHA 2021 营养指南 Box 1 通用系数为不活动/易胖1.0、绝育成年1.2–1.4、未绝育成年1.4–1.6、生长期2.5。因此工具示例映射为低（1.0）、中（已绝育1.2/未绝育1.4）、高（已绝育1.4/未绝育1.6）；活动小类不是指南规定的诊疗阈值。2–11个月使用生长期2.5估算，不细分绝育及活动；不足2个月不输出干粮或维持热量，提示专业指导。老年使用成人系数仅为起点，疾病、孕哺、体重异常或生长期实际需求需兽医指导。
- 每日全干粮克数 = 估算热量 ÷ 能量密度（示例3.8 kcal/g = 3800 kcal/kg，可输入实际标签数值；有效范围1–8 kcal/g）。混喂需减去其他食品热量；不是喂养处方，不以粮食包装示例保证健康。
- 900×1200 SVG式本地 Canvas 晒图卡：猫名、猫龄大数字、生命阶段和生日倒计时，可用自选照片。

## 来源（权威原文）

1. [AAFP–AAHA Feline Life Stage Guidelines 2010，第71页年龄图](https://aaha.org/wp-content/uploads/globalassets/02-guidelines/feline-life-stage/felinelifestageguidelines.pdf)
2. [International Cat Care: How to tell your cat's age in human years](https://icatcare.org/articles/how-to-tell-your-cats-age-in-human-years)
3. [2021 AAHA/AAFP Feline Life Stage Guidelines](https://aaha.org/wp-content/uploads/globalassets/02-guidelines/feline-life-stage-2021/2021-aaha-aafp-feline-life-stage-guidelines.pdf)
4. [AAHA 2021 Nutrition Guidelines: Box 1 energy factors](https://www.aaha.org/wp-content/uploads/globalassets/02-guidelines/2021-nutrition-and-weight-management/resourcepdfs/nutritiongl_box1.pdf)

## GitHub Pages（PR 合并后由维护者决定执行）

在 GitHub Settings → Pages → Build and deployment，选 Deploy from a branch，选择 `main`、`/(root)` 并 Save；等待发布处理，访问 `https://eryueniao7350.github.io/cat-age-tool/`。本次只提供步骤，不启用 Pages、不合并 PR。仓库根的 `download.js` 实现通过 PNG data URI 的浏览器下载；不要将它上传到小红书容器。

## 小红书小工具 ZIP

根据[官方容器规范](https://miniapp-sandbox.xiaohongshu.com/minitool/doc)，运行 `npm run build:xhs`，将文件复制到 `dist-xhs/` 并把浏览器下载适配器替换为官方 `xhs.miniTool.saveImageToPhotosAlbum`（客户端9.42+，严格版本检查）。官方线上安全检查 JS-MEDIA-001 要求相册写入直接位于真实用户点击回调内；构建时将网站下载回调替换为独立 XHS 回调，保留保存前确认、拒绝/取消/未知回执处理。使用官方 minitool-zip-builder 1.11.1 审计目录及最终包。根目录必须是以下5个文件，不能包含额外目录或测试/Node源：

```text
index.html
style.css
core.js
app.js
download.js
```

`cd dist-xhs && zip -9 ../cat-age-tool-xhs-v1.0.0.zip index.html style.css core.js app.js download.js`。发布时只申请相册照片与视频（照片选择/保存）必需权限，不申请摄像头、麦克风、网络、AI、排行榜等能力。扫码验证前不要声称官方相册已实际保存。小红书版本无需外网、没有浏览器下载、WASM或后端接口；没有 SDK 或版本不足时不会假报成功。2026-12-28 独立小红书预览已通过官方线上安全检查，已授权相册照片与视频（其余权限关闭），未提交审核或发布。该修正后的产物与已部署预览的五个文件内容逐一核对一致，详见 `scripts/xhs-preview-manifest.json`。

## 测试

`npm test`（Node.js，无第三方依赖）：28 个独立测试覆盖1个月、1/2/10/25岁等年龄边界、分期、5组热量系数、幼猫限制、非法输入、日期无效/未来/闰年/月末/本地时区与倒计时。

可选端到端回归 `python3 tests/ui.py`：使用已有 Python Playwright、Pillow 与本地 Chrome；脚本路径在 Mac 上，其他平台可调整。虚构猫图，不使用私人照片。320/375/430px，真实PNG下载（解码900×1200）、即时更新、无外部请求、错误图/超大图拒绝、照片移除；XHS适配器官方签名 mock 成功/拒绝/取消/无SDK各1套。7套浏览器场景通过。官方1.11.1目录与ZIP审核均通过（5文件、0警告）。线上部署修正包已通过安全检查；官方桌面模拟器已验证实时猫龄/热量、虚构图片导入及删除、相册保存前主动确认及取消，不写入真实相册。小红书 iOS/Android 真机扫码及实际相册写入仍待用户核验。由于未启用 GitHub Pages，网站发布URL也未实测。

年龄换算与喂食量为估算，不替代兽医建议。
