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

页面位于 `ui/`，业务入口是 `backend/app.py` 的 WSGI `application`。 修改 `plugin.json` 中的版本后，可用开发工具检查项目或生成开发模式手动安装包。

```sh
# 首次在本仓库目录中获取与发布工作流一致的 SDK，开发机需要 Git 与 Python 3.11 或更高版本
git init ../xmhub-sdk-src
git -C ../xmhub-sdk-src fetch --depth=1 https://github.com/zhao0349/xiaomi-nas-plugin-hub.git 95dbe9f7cbbe54255bcbdbee643609343a56f2e8
git -C ../xmhub-sdk-src checkout --detach FETCH_HEAD
python ../xmhub-sdk-src/scripts/build_plugin_sdk.py --output ../xmhub-plugin.pyz

python ../xmhub-plugin.pyz check .
python ../xmhub-plugin.pyz dev . --port 8000
# 打开终端打印的本机地址，预览结束后按 Ctrl+C
python ../xmhub-plugin.pyz pack . --unsigned --out dist
```

GitHub Actions 的 **发布插件** 工作流从主分支发布当前 `plugin.json` 版本。维护者需配置长期 P-256 私钥的 Actions Secret `PLUGIN_SOURCE_SIGNING_KEY`。工作流会公开已签名的发行附件，回读并验证，再更新同仓库的 `catalog` 分支。[开发工具和协议](https://github.com/zhao0349/xiaomi-nas-plugin-hub/blob/95dbe9f7cbbe54255bcbdbee643609343a56f2e8/docs/EXTENSION_DEVELOPMENT.md)
