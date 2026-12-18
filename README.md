# 瞬截 · qzz-quickshot

瞬截是面向 Windows 11 x64 的托盘截图工具，主打框选扫码和文字识别。框选松手即可预览 QR Code 或 Data Matrix 的内容，点击右侧按钮可复制码内容或识别文字。也可原位置顶贴图，用鼠标拖选识别出的文字。截图和识别都在本机完成，Windows 解压包内含离线 OCR 引擎和简体中文、英文模型。

## 下载与启动

在最新发布页选择一种 Windows x64 版本。升级前，请先从托盘退出旧版。[查看 GitHub Releases](https://github.com/Mai-Mu/qzz-quickshot/releases/latest)

- 使用**安装版**时，运行 `qzz-quickshot-v<版本>-windows-x64-setup.exe`，按照中文向导安装后，从开始菜单或可选的桌面快捷方式启动。若便携版已开启自启，安装时可将自启路径切换到安装版。卸载入口在 Windows「设置 → 应用 → 已安装的应用」。
- 使用**便携版**时，完整解压 `qzz-quickshot-v<版本>-windows-x64.zip`，运行 `qzz-quickshot` 文件夹中的 `瞬截.exe`。移动程序时请保留整个文件夹。

启动后，按 `Ctrl+Shift+F2` 开始截图。右键点击任务栏通知区域的瞬截图标，可以开始截图、改快捷键或查看版本。每次启动时，瞬截都会发送运行位置的 Windows 托盘通知，显示取决于系统通知设置。图标折叠时，可在托盘的隐藏图标中找到。

需要登录 Windows 时自动启动瞬截，可在托盘「设置」中勾选「开机自启」并保存。此选项默认关闭，仅对当前 Windows 用户生效。移动程序目录后，从新位置启动并再次保存设置即可更新启动路径。设置页底部可打开 GitHub 源码和第三方许可说明。

## 截图与批注

框选后默认只显示右侧识别工具栏，扫码按钮在上，OCR 按钮在下。需要批注时，从托盘「设置」勾选「显示底部编辑工具栏」并保存。

| 操作 | 用法 |
| --- | --- |
| 框选和调整 | 在鼠标所在的显示器上拖动框选。松手后可通过八个控制点调整大小，并在选区旁查看实际像素尺寸。 |
| 移动或取消选区 | 按住选区内部拖动，选区和已有批注一同移动。已启用批注工具时，可再次点击该工具的图标退出批注模式。右键清除选区，再右键退出截图。 |
| 放大取色 | 框选和调整大小时，放大器显示正在调整的角点对应的原始像素。选区就绪后，按住 `Alt` 可查看靠近鼠标的角点。按 `Shift` 切换 RGB 和 HEX，按 `C` 复制色值。 |
| 绘制和编辑批注 | 支持矩形、椭圆、箭头、线条、画笔、荧光笔、马赛克、模糊和文字。形状、线条、文字、矩形马赛克和模糊可用对应工具再次编辑。矩形和椭圆等同一工具的样式共用颜色、粗细。 |
| 画笔和荧光笔 | 圆形光标随笔宽变化。每次落笔都新建一笔，松手后笔迹固定，可撤销或用橡皮擦局部清除。 |
| 文字批注 | 选中文字工具后，在画布点击要落字的位置，按当前颜色和字号直接输入。编辑时拖动虚线边缘可移动文字。`Enter` 确认，`Esc` 取消本次编辑。双击文字可再次编辑。 |
| 马赛克和擦除 | 马赛克支持矩形和圆笔涂抹。橡皮擦可以局部清除批注。按 `Ctrl+Z` 撤销、`Ctrl+Y` 或 `Ctrl+Shift+Z` 重做。 |
| 自动预览二维码 | 框选、移动选区或调整大小后松开鼠标，瞬截会在后台扫描 QR Code 和 Data Matrix。成功后，屏幕下方持续显示「二维码自动识别」和内容，直到取消选区、退出截图、完成截图或手动识别结束。改选时清除旧预览。自动预览保留剪贴板，未识别到或扫描失败时静默。 |
| 复制二维码内容 | 点击选区右上侧的扫码按钮，识别成功后会复制原文、退出截图，并悬浮显示内容和「已复制」约两秒。 |
| 识别选区文字 | 点击右侧 OCR 按钮，离线识别简体中文和英文。成功后复制文本并退出截图，悬浮显示「已复制文本」约两秒。 |
| 复制、保存、贴图 | 按 `Enter` 复制图片、`Ctrl+S` 保存 PNG、`P` 原位贴图。启用底部编辑工具栏后也可使用对应按钮。导出的图片保留实际像素尺寸和批注。 |

点击右侧扫码或 OCR 按钮后，如果识别失败，瞬截会退出截图并悬浮提示原因约两秒，剪贴板保留原内容。

PNG 以选区的原始屏幕像素无损保存。保存提示会显示像素尺寸和文件大小。文件大小随选区面积和画面内容变化。

## 贴图与离线识别

贴图按选区原来的位置和大小置顶显示，可以同时保留多张。贴图显示后，瞬截在后台识别简体中文、英文、QR Code 和 Data Matrix。

- 像选网页文字一样用鼠标拖选，按 `Ctrl+C` 复制选中的文字。右键菜单也可复制图片。
- 识别到二维码后，右键选择「复制二维码内容」。
- 拖动图片边缘或角落可等比例缩放，也可在图内滚动鼠标滚轮。左上角显示相对于原图的比例。100% 时，原图的一个像素对应屏幕上的一个物理像素。
- 从图片空白处拖动可移动贴图，按住 `Alt` 可从图片任意位置拖动。按 `Esc` 或从右键菜单关闭当前贴图。

## 从源码运行

使用 Windows 11 x64 和 Python 3.12 x64。获取源码后，在项目根目录执行后续命令。

```powershell
git clone https://github.com/Mai-Mu/qzz-quickshot.git
cd qzz-quickshot
```

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
powershell -ExecutionPolicy Bypass -File .\scripts\prepare_ocr.ps1
.\.venv\Scripts\python.exe .\run_quickshot.py
```

首次准备依赖需要联网。`prepare_ocr.ps1` 下载并校验 OCR 引擎、DLL 和语言模型，资源准备好后即可离线运行。

## 构建 Windows 解压包

在已创建 `.venv` 的项目根目录执行以下命令。

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-build.txt
powershell -ExecutionPolicy Bypass -File .\scripts\build_windows.ps1
```

构建脚本会准备 OCR 依赖、生成并校验两个压缩包，同时在 `dist/` 下保留可直接运行的程序目录。每次成功构建后，`quickshot/__init__.py` 中的版本号末位自动递增。设置页、EXE 文件属性、程序目录和压缩包使用同一个版本号，既有版本的文件会保留在 `dist/`。

| 构建产物 | 内容 |
| --- | --- |
| `dist/qzz-quickshot-v<版本>-windows-x64/瞬截.exe` | 本机构建后可直接运行的程序，需保留同目录下的依赖文件 |
| `dist/qzz-quickshot-v<版本>-windows-x64.zip` | 可解压运行的 Windows x64 程序及离线识别资源 |
| `dist/qzz-quickshot-v<版本>-source.zip` | 对应版本的源码和构建脚本 |

第三方组件的来源和许可见项目声明，Windows 发布包也附有许可证文本。[第三方组件声明](THIRD_PARTY_NOTICES.md)

## 制作 Windows 安装版

准备好同一版本的 Windows ZIP 和源码 ZIP 后，使用 Inno Setup 7 编译安装程序。将 `ISCC.exe` 所在目录加入 PATH，或通过 `--iscc` 指定编译器完整路径。[下载 Inno Setup](https://jrsoftware.org/inno-setup/downloads)

```powershell
.\.venv\Scripts\python.exe .\scripts\build_installer.py
```

生成的 `dist/qzz-quickshot-v<版本>-windows-x64-setup.exe` 沿用现有 Windows 包的版本和内容，包含离线识别所需的依赖和模型。

## 项目目录

| 路径 | 用途 |
| --- | --- |
| `run_quickshot.py` | 应用入口 |
| `quickshot/` | 托盘、全局快捷键、截图、批注、贴图和识别 |
| `quickshot/assets/` | 应用图标 |
| `scripts/` | OCR 资源准备、Windows 打包和第三方声明收集 |
| `requirements.txt`、`requirements-build.txt` | 运行和构建依赖 |
| `ocr_runtime/` | 准备脚本下载的离线 OCR 资源 |
| `build/`、`dist/` | 本地构建缓存和发布包 |
