# iPhone / iOS 打包与安装指南（《你与夏天，与透明的手术刀。》）

本 Xcode 工程已完成全部前置修复与定制：
- **Bundle ID**：`com.shukasoft.transparentscalpel`
- **应用可执行名**：`TransparentScalpel`（纯英文防签名报错）
- **iPhone 桌面显示名**：`透明的手术刀`
- **应用图标**：已全部替换为原创柊栞 2012 日系无透明通道 PNG 图标（全套 18 个尺寸）
- **启动画面**：已全部替换为原创暗红/柊栞启动图（完全去除 Ren'Py 默认图）
- **游戏本体**：已同步最新版三语剧本、全部重制立绘/CG/背景、定制 UI 与已移除蝉鸣的音效

---

## 方案 A：没有 Mac —— 免费 GitHub Actions 云端编译 `.ipa` 并装到 iPhone（推荐）

由于编译 iOS ARM64 应用必须依赖 macOS 与 Xcode，本目录已内置全自动云端打包配置 `.github/workflows/build-ios-ipa.yml`：

1. 在 GitHub 创建一个**私有仓库（Private Repository）**（例如 `transparent-scalpel-ios`）。
2. 在本目录（`D:\下载\js\transparent_scalpel`）打开终端，推送工程到 GitHub：
   ```powershell
   cd "D:\下载\js\transparent_scalpel"
   git init -b main
   git add .
   git commit -m "Initial iOS Xcode project"
   git remote add origin https://github.com/<你的用户名>/transparent-scalpel-ios.git
   git push -u origin main
   ```
   > 已在 `.gitignore` 中排除了不需要的 `prebuilt/debug/`（节省约 150MB 体积），单个文件均小于 50MB，可直接推送。
3. 打开 GitHub 仓库顶部的 **Actions** 页面，等待 `Build iOS IPA (Unsigned)` 运行完成（约 2～4 分钟）。
4. 点进构建记录，在底部 **Artifacts** 下载 **`TransparentScalpel-iOS-IPA`**，解压得到 **`TransparentScalpel-1.0.0-unsigned.ipa`**。
5. 在 Windows 上将 `.ipa` 安装到 iPhone（任选其一，使用普通免费 Apple ID 即可，无需 \$99 开发者账号）：
   - **Sideloadly**（推荐，免费）：USB 连接 iPhone，拖入 `.ipa`，填 Apple ID 点 Start 即可安装（安装后在 iPhone「设置 → 通用 → VPN与设备管理」中信任证书即可游玩）。
   - **AltStore / SideStore** 或 **巨魔商店（TrollStore）**：直接导入 `.ipa` 安装。

---

## 方案 B：有 Mac —— 本地 Xcode 直连 iPhone 安装

1. 将整个 `D:\下载\js\transparent_scalpel` 文件夹复制到 Mac。
2. 双击打开 `project.xcodeproj`。
3. 左侧点击根节点 `TransparentScalpel` → 选 Target `TransparentScalpel` → 进入 **Signing & Capabilities**：
   - 勾选 **Automatically manage signing**
   - 在 **Team** 中选择你的 Apple ID（免费个人账号即可）
4. 用数据线连接 iPhone，顶部设备选你的真机，点击左上角 **▶（Run）**，Xcode 会自动编译、签名并安装到你的 iPhone。
   - 如需打包 `.ipa` 供分发或上架 App Store，选择顶部菜单 **Product → Archive** 即可。
