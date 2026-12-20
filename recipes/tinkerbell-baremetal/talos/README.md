# Talos Linux via Tinkerbell

Talos is PXE-native. The Image Factory serves an iPXE script per schematic:

```
https://pxe.factory.talos.dev/pxe/<schematic-id>/<version>/metal-amd64
```

## 1. Schematic

Define extensions/kernel args in `schematic.yaml`, upload it to the Image
Factory to get a schematic ID:

```sh
curl -X POST --data-binary @schematic.yaml https://factory.talos.dev/schematics
```

The same schematic content always yields the same ID.

## 2. Boot

Point Smee's iPXE script at the factory script (see `ipxe-chain.txt`), or
mirror the kernel/initramfs locally if the provisioning network has no
internet access. Register the machine in Tinkerbell and enable `allowPXE`
only for the install window.

Talos boots into maintenance mode and waits for a machine config; nothing is
written to disk yet.

## 3. Apply config

```sh
talosctl gen config my-cluster https://192.0.2.11:6443
talosctl apply-config --insecure --nodes 192.0.2.11 --file controlplane.yaml
talosctl bootstrap --nodes 192.0.2.11
```

Set `allowPXE: false` again after installation so a reboot never falls back
into maintenance mode.

## Alternative: booter

Sidero Labs also ships `booter`, a small standalone PXE server for Talos.
If Tinkerbell is only there for Talos, booter is less machinery; Tinkerbell
earns its keep when the same registry also installs other OSes (Proxmox)
or runs pre-install workflows.
