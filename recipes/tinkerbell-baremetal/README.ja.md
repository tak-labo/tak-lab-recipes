# Tinkerbell Bare-Metal Recipes

[Tinkerbell](https://tinkerbell.org/) で **Proxmox VE** と **Talos Linux** を
ベアメタルへ入れる設計レシピ集です。USBメモリを持って各マシンへ歩く代わりに、
PXEブートでインストーラへ直行させます。

English: [README.md](README.md)

## 考え方

TinkerbellのSmeeがDHCP/PXE/iPXEを担います。HookOSワークフローを起動する代わりに、
iPXEスクリプトの行き先を対象OSのインストーラへ変えます。

- **Proxmox VE** は公式にPXE対応です。
  `proxmox-auto-install-assistant prepare-iso --pxe` で `vmlinuz`/`initrd`
  ツリーが生成され、`--pxe-loader ipxe` でiPXE用スニペットも出ます。
  answer fileはHTTP取得（`--fetch-from http`）にし、小さなサーバーが
  POSTされたマシン情報で個体ごとに返し分けます。
- **Talos Linux** はPXE前提の作りです。Image Factoryが
  `https://pxe.factory.talos.dev/pxe/<schematic>/<version>/metal-amd64`
  でiPXEスクリプトを配布するので、Smeeからchainし、`talosctl` で
  machine configを適用します。

## 構成

| パス | 内容 |
|---|---|
| `tinkerbell/` | Hardware / Template / Workflow のYAML例 |
| `proxmox/` | `prepare-iso --pxe` 手順、iPXEスニペット例、answer file例 |
| `answer-server/` | 個体別answer fileサーバー（Python標準ライブラリのみ）＋テスト |
| `talos/` | Image Factory schematic例、iPXE chain例、apply-config手順 |

## 安全面

- `allowPXE` は既定で `false` にし、インストールする個体だけ一時的に有効化します。
  稼働中ホストが誤って再インストールされないようにするためです。
- answerサーバーは未知の個体には **404** を返します。
- DHCP競合を避けてください。ProxyDHCPか、プロビジョニング専用VLANを使います。
  Smeeは既定で自前DHCPが有効です。
- 例示のMAC/IPはドキュメント用レンジ（`00:00:5e:00:53:xx`、`192.0.2.0/24`）です。
  自分の台帳の値に置き換えてください。

## 未検証範囲

設計レシピ集です。以下は**実機未検証**です: Smee経由でProxmoxインストーラへの
PXEブート一式、SmeeのiPXEスクリプト差し替えの具体、Secure Boot経路、
Rufio（BMC電源制御）連携。まず予備機で試してください。

## 関連記事

- Tinkerbell概要: https://media.tak-lab.com/articles/tinkerbell-bare-metal-provisioning/
- Tinkerbell×Proxmox設計: https://media.tak-lab.com/articles/tinkerbell-proxmox-auto-install-design/

## ライセンス

Apache-2.0。[LICENSE](../../LICENSE) を参照してください。
