# NAS 便笺

在手机和电脑上查看或编辑同一张便笺。编辑时可查看当前长度。点击「保存便笺」后，文本写入 NAS 的 `/data/backup/plugins/quicknote/data/note.txt`。升级和默认卸载均保留便笺。

它包含一个 Python WSGI 后端和静态页面。 本插件作为独立仓库开发和发版。程序与安装包内的网关适配器使用 GPL-3.0-only。

## 在 NAS 上安装

需要支持外部软件源的 Xiaomi NAS Plugin Hub 1.3.2 或更高版本。在市场的软件源管理中添加以下清单，核对签名公钥指纹后启用来源。在市场选择「NAS 便笺」即可安装、打开或更新。

```text
https://raw.githubusercontent.com/zhao0349/xmhub-quicknote/catalog/catalog.json
```

本源的公钥 DER SHA-256 指纹为 `b3a5cdee328aff1076d7541787b1bb0e238d8d3fc16ef283a629dd31a79e14de`。

发行标签提供单独的 `.mihub` 附件。机主开启开发者模式后，也可手动安装签名包。[插件发行页](https://github.com/zhao0349/xmhub-quicknote/releases)

## 开发与发版

页面位于 `ui/`，便笺的读写由 `backend/app.py` 中的 WSGI 应用处理。本地预览会把测试便笺保存在 `.xmhub-dev/data/`。

开发机需要 Python 3.11 或更高版本，以及用于验签的 OpenSSL。请从可信渠道取得 Hub 的[独立下载脚本](https://github.com/zhao0349/xiaomi-nas-plugin-hub/blob/main/scripts/download_plugin_sdk.py)，保存到本仓库的上一级目录。待 SDK 1.6.2 正式发布后，在本仓库运行以下命令。版本查询应只输出 `1.6.2`。

```sh
python ../download_plugin_sdk.py 1.6.2 --output ../xmhub-plugin.pyz
python ../xmhub-plugin.pyz --version
python ../xmhub-plugin.pyz check .
python ../xmhub-plugin.pyz dev . --port 8000
# 打开终端打印的本机地址，预览结束后按 Ctrl+C
python ../xmhub-plugin.pyz pack . --unsigned --out dist
```

### 从 GitHub Actions 发布

1. 切换前，确认 Hub 的 `sdk-v1.6.2` 标签下有 `.github/workflows/publish-extension.yml`，并用上面的命令验签该版本的 `.pyz` 和 `.pyz.sig`。以后升级时要一起更新[发布工作流](.github/workflows/release.yml)中的标签和 `sdk_version`。
2. 沿用本软件源的长期 P-256 私钥，将其保存在仓库 Actions Secret `PLUGIN_SOURCE_SIGNING_KEY`。发布新版本前递增 `plugin.json` 的版本并合入 `main`，不要复用已有发行标签。
3. 打开 **Actions → 发布插件 → Run workflow**，选择 `main`。工作流会先验证 SDK 的公钥指纹、签名和内置版本，再签名发布 `.mihub`。公开附件回读一致后才会更新 `catalog` 分支。可在上面的安装地址核对新版本和签名身份。

### 使用 SDK 1.6.1 手动发布

如果 1.6.2 尚未就绪，可继续用已发布的 1.6.1，沿用同一枚源私钥。1.6.1 不提供可复用工作流，也不支持 `--version`。把下面的包名换成 `pack` 的实际输出，清单输出目录须为空。

```sh
python ../download_plugin_sdk.py 1.6.1 --output ../xmhub-plugin-1.6.1.pyz
python ../xmhub-plugin-1.6.1.pyz check .
python ../xmhub-plugin-1.6.1.pyz pack . --key ../source-keys/private.pem --out dist
python ../xmhub-plugin-1.6.1.pyz catalog dist/quicknote-0.1.3.mihub --key ../source-keys/private.pem --out ../quicknote-catalog
```

将已签名的原包上传至对应的 `plugin-quicknote-v<版本>` Release，核对公开下载的文件与本地完全一致，再将生成的清单、签名、公钥和图标发布到 `catalog` 分支根目录。[开发工具和协议](https://github.com/zhao0349/xiaomi-nas-plugin-hub/blob/main/docs/EXTENSION_DEVELOPMENT.md)
