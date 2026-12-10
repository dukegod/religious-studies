# 宗教研究 · religious-studies

追踪宗教如何形成、传播、本土化，并在当代社会中继续被实践。首期研究佛教，其余两门宗教待确定。

- [Wiki 研究入口](wiki/README.md)
- [可视化入口](visualization/index.html)
- [实地探索与笔记模板](wiki/04-fieldwork.md)

```sh
python3 scripts/verify.py
python3 -m http.server 8000 --directory visualization
```

打开 [本地预览](http://localhost:8000/)。先修订 Wiki，再同步对应页面及图示。页面正文来源放在各页末尾。站点采用独立 HTML 页面、共享 CSS 和一个原生 JS 文件，无安装或编译步骤。

GitHub Pages 发布使用 `.github/workflows/pages.yml`。把仓库的 **Settings → Pages → Source** 设为 **GitHub Actions**，推送到 `main` 或手动触发工作流。项目站点支持仓库子路径。
