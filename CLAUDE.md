# 宗教研究

- `wiki/` 保存权威研究文本、来源与田野记录方法。
- `visualization/` 保存静态阅读页，共享 CSS 与 JS 在 `assets/`。
- `scripts/verify.py` 校验本地链接、锚点和单文件体积。
- `.github/workflows/pages.yml` 检查并发布站点。

先维护 Wiki，再同步可视化正文。区分史料、后世叙事、现场观察与解释。引用调查数字须注明地区、年份、样本和指标。保持既有地址稳定。HTML 单文件上限 24 KiB，CSS 12 KiB，JS 4 KiB。提交前执行 `python3 scripts/verify.py`。
