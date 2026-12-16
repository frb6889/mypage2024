Yuran Su — GitHub Pages Portfolio

最快部署方法（保留你现在的 mypage2024 网站）：
1. 解压 ZIP，找到 portfolio 文件夹。
2. 把你已经做好的 MARS PDF 改名为 portfolio.pdf，放进 portfolio/assets/mars/。
   SIUNNERS PDF 同样改名为 portfolio.pdf，放进 portfolio/assets/siunners/。
   如果只有一个包含两个项目的 PDF，改名 selected-works.pdf，放进 portfolio/assets/。
3. 可选：把现有视频命名 demo.mp4，音频命名 audio.mp3，分别放进项目目录。
   也可放封面 cover.jpg，或按顺序放 page-01.jpg、page-02.jpg……（最多25张，不能跳号；支持 png/webp/jpeg）。
   页面自动识别存在的文件，没有上传的文件不会显示链接或占位符。
4. 把整个 portfolio 文件夹放到现有 GitHub 仓库 mypage2024 的 Pages 发布目录内，commit 并 push。
   如果发布目录是 main 分支根目录，访问地址就是：
   https://frb6889.github.io/mypage2024/portfolio/
   如果 Pages 发布目录为 docs，则应放进 docs/portfolio/。
5. GitHub Pages 发布成功后，用无痕窗口打开实际 URL，检查两个项目的 PDF / 视频 / 音频均能访问。
6. 在 MIT Upload Link 里提交实际可访问的 URL。

如果新建仓库：将 portfolio 文件夹里的内容放到仓库根目录（index.html 必须位于发布目录根部）。
Settings → Pages → Deploy from a branch → main → / (root) → Save。

本地预览：终端 cd 到 portfolio 文件夹，运行 python3 -m http.server 8000，然后打开 http://localhost:8000/。
请不要仅用双击 HTML 判断媒体是否显示，因为浏览器可能阻止 file:// 下的自动文件检测。

其他说明：
- media.js 顶部 externalLinks 可以添加外部视频/音乐链接，例如：
  const externalLinks = {mars: [{label:'Video demonstration',url:'https://your-video-url'}], siunners: []};
- HTML 中的两个项目描述已写好；可直接修改 index.html。没有使用框架、CDN 或外部字体。
- ZIP 不含你的项目 PDF、视频、音频或图片，因为当前对话未提供这些源文件。请先添加实际作品材料再提交。
- GitHub 网页单文件上传通常限制 25 MiB；普通 Git 文件不超过 100 MiB。大视频可使用外部公开播放链接。
- 确认患者影像和录音适合公开展示，必要时去除可识别信息。
