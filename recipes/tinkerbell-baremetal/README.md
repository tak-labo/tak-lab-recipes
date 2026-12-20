# Tinkerbell Bare-Metal Recipes

Design recipes for installing **Proxmox VE** and **Talos Linux** on bare-metal
machines with [Tinkerbell](https://tinkerbell.org/), without walking to each
machine with a USB stick.

日本語版: [README.ja.md](README.ja.md)

## Idea

Tinkerbell's Smee component serves DHCP/PXE/iPXE. Instead of booting HookOS
workflows, point the iPXE script straight at the target OS installer:

- **Proxmox VE** ships official PXE support:
  `proxmox-auto-install-assistant prepare-iso --pxe` produces a
  `vmlinuz`/`initrd` tree, and `--pxe-loader ipxe` emits an iPXE snippet.
  The answer file is fetched over HTTP (`--fetch-from http`), so a small
  server can return a per-machine answer based on the POSTed machine info.
- **Talos Linux** is PXE-native: the Image Factory serves an iPXE script at
  `https://pxe.factory.talos.dev/pxe/<schematic>/<version>/metal-amd64`.
  Chain to it from Smee, then apply a machine config with `talosctl`.

```
machine --PXE--> Smee (DHCP/iPXE) --chain--> Proxmox installer / Talos
                     |                              |
              Hardware registry            answer server (HTTP POST)
              (MAC / IP / allowPXE)        or talosctl apply-config
```

## Layout

| Path | Contents |
|---|---|
| `tinkerbell/` | Hardware / Template / Workflow YAML examples |
| `proxmox/` | `prepare-iso --pxe` steps, iPXE snippet example, answer file example |
| `answer-server/` | Small per-machine answer-file server (Python stdlib only) + tests |
| `talos/` | Image Factory schematic example, iPXE chain example, apply-config steps |

## Safety notes

- Keep `allowPXE: false` by default and flip it on only while installing a
  specific machine. A stray PXE boot must never reinstall a running host.
- The answer server returns **404 for unknown machines** by design.
- Avoid DHCP conflicts: use ProxyDHCP or a dedicated provisioning VLAN.
  Tinkerbell's Smee enables its own DHCP by default.
- Example MAC/IP values use documentation ranges (`00:00:5e:00:53:xx`,
  `192.0.2.0/24`). Replace them with your own inventory.

## Status / unverified

This is a design recipe collection. The following are **not yet verified on
real hardware**: end-to-end PXE boot into the Proxmox installer via Smee,
iPXE script replacement details in Smee, Secure Boot paths, and Rufio
(BMC power control) integration. Treat the examples as a starting point and
test on a spare machine first.

## Related articles (Japanese)

- Tinkerbell overview: https://media.tak-lab.com/articles/tinkerbell-bare-metal-provisioning/
- Tinkerbell × Proxmox design: https://media.tak-lab.com/articles/tinkerbell-proxmox-auto-install-design/

## License

Apache-2.0. See [LICENSE](../../LICENSE).
