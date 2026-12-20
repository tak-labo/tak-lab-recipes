# Proxmox VE via Tinkerbell

## 1. Build the PXE tree (official tooling)

```sh
# On a machine with proxmox-auto-install-assistant installed:
proxmox-auto-install-assistant prepare-iso proxmox-ve_9.0-1.iso \
  --fetch-from http \
  --url http://192.0.2.10:8080/answer \
  --pxe \
  --pxe-loader ipxe
```

This produces a `vmlinuz`/`initrd` tree plus an iPXE snippet. Serve the tree
over HTTP from the provisioning network and adapt the snippet (see
`ipxe-snippet.txt`).

Notes:

- `--fetch-from http`: the installer POSTs machine info (MACs, DMI data) to
  the answer URL. Redirects are not followed; use the final URL directly.
- For HTTPS with a self-signed certificate, pin the fingerprint
  (`--cert-fingerprint`). An auth token, if used, is embedded in the ISO in
  plain text — treat the PXE tree as a secret.
- Tagged VLAN for the installer network: `--vlan-id` (Proxmox VE 9.3-1+).

## 2. Answer file

See `answer.toml` for a minimal example and `../answer-server/` for a small
server that returns a per-machine answer and 404s unknown machines.

## 3. Boot

Register the machine in Tinkerbell (`../tinkerbell/hardware.yaml`), set
`allowPXE: true` only for the install window, power on, and watch the
installer fetch its answer. Set `allowPXE: false` again afterwards.
