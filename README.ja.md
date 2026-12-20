# TAK LAB Recipes

[TAK LAB NOTE](https://media.tak-lab.com/) の記事に付随するコード置き場です。
各記事の設計・マニフェスト・小さなツールを1つのrepoにまとめ、読者が
そのまま試せる形で置きます。

English: [README.md](README.md)

## レシピ一覧

| レシピ | 内容 | 記事 |
|---|---|---|
| [`recipes/tinkerbell-baremetal/`](recipes/tinkerbell-baremetal/) | TinkerbellでProxmox VE / Talos Linuxをベアメタルへ入れる設計。Hardware/Template/Workflow例、`prepare-iso --pxe` 手順、個体別answer fileサーバー、Talos schematicとiPXE chain例 | [Tinkerbell概要](https://media.tak-lab.com/articles/tinkerbell-bare-metal-provisioning/) / [Tinkerbell×Proxmox設計](https://media.tak-lab.com/articles/tinkerbell-proxmox-auto-install-design/) |

## 追加ルール

- 記事ごとに `recipes/<slug>/` フォルダを1つ作り、英日READMEから記事へ
  リンクする。
- IP/MACはドキュメント用レンジ（`192.0.2.0/24`、`00:00:5e:00:53:xx`）、
  シークレットはプレースホルダで書く。実クレデンシャルはコミットしない。
- 実機未検証のものはレシピのREADMEに未検証と明記する。例は出発点として
  扱い、まず予備機で試すこと。

## ライセンス

Apache-2.0。[LICENSE](LICENSE) を参照してください。
