# TAK LAB Recipes

Companion code for articles on [TAK LAB NOTE](https://media.tak-lab.com/):
designs, manifests, and small tools from each article, kept in one repository
so readers can try them without hunting through prose.

日本語版: [README.ja.md](README.ja.md)

## Recipes

| Recipe | Contents | Article (Japanese) |
|---|---|---|
| [`recipes/tinkerbell-baremetal/`](recipes/tinkerbell-baremetal/) | Install Proxmox VE / Talos Linux on bare metal with Tinkerbell: Hardware/Template/Workflow examples, `prepare-iso --pxe` steps, per-machine answer-file server, Talos schematic + iPXE chain | [Tinkerbell overview](https://media.tak-lab.com/articles/tinkerbell-bare-metal-provisioning/) / [Tinkerbell × Proxmox design](https://media.tak-lab.com/articles/tinkerbell-proxmox-auto-install-design/) |

## How recipes are added

- One folder per article under `recipes/<slug>/`, with its own README
  (English and Japanese) linking back to the article.
- Examples use documentation ranges for IPs/MACs (`192.0.2.0/24`,
  `00:00:5e:00:53:xx`) and placeholder secrets. Replace them with your own
  inventory; never commit real credentials.
- Anything not verified on real hardware is marked as unverified in the
  recipe README. Treat examples as a starting point and test on spare
  equipment first.

## License

Apache-2.0. See [LICENSE](LICENSE).
