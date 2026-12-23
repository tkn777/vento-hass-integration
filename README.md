# vento-hass-integration

[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Home Assistant custom integration](https://img.shields.io/badge/Home%20Assistant-Custom%20integration-18BCF2?logo=homeassistant&logoColor=white)](https://www.home-assistant.io/)
[![Lint status](https://github.com/tkn777/vento-hass-integration/actions/workflows/lint.yml/badge.svg?branch=main&event=push)](https://github.com/tkn777/vento-hass-integration/actions/workflows/lint.yml)
[![MIT license](https://img.shields.io/badge/License-MIT-yellow)](LICENSE)

Home Assistant integration for Blauberg VENTO units.

## 🧩 Supported models

This integration targets Blauberg **VENTO Expert** and **VENTO Expert Duo**
units that use the original local smart home protocol. Blauberg documents this
protocol for the **VENTO Expert A50-1 W** and **VENTO Expert Duo A30-1 W**. It
uses `mobile` requests and `master` replies on UDP port 4000.
[Blauberg smart home protocol specification](https://www.nrjbox.se/document/blauberg/smart.home.pdf)

Check the full model name on the unit label. Models marked **V.2** use a
separate protocol with a binary packet header.

Each Home Assistant entry represents one master and its group. If you have
three independently reachable masters, create three entries. If you have one
master with two linked units, create a single entry for the master. The master
controls the group, and the integration uses the slots reported by the master
to show which linked units are online.

## 🏠 Home Assistant OS installation

1. Download `vento-hass-integration-v<VERSION>.zip` from the **Assets** list
   of the release you want. [GitHub releases](https://github.com/tkn777/vento-hass-integration/releases)
2. Open the Home Assistant `config` share from your computer. This is the
   directory containing `configuration.yaml`. [Samba share setup](https://www.home-assistant.io/common-tasks/os/#installing-and-using-the-samba-share-app)
3. Extract the ZIP on your computer. Create `custom_components` inside the
   `config` share if needed, then copy the extracted `blauberg_vento_expert`
   folder into it. The manifest should be at
   `config/custom_components/blauberg_vento_expert/manifest.json`.
4. In Home Assistant, go to **Settings → System**, open the power menu, and
   choose **Restart Home Assistant**. [Restart instructions](https://www.home-assistant.io/common-tasks/general/restarting/#to-restart-home-assistant-from-the-ui)
5. Go to **Settings → Devices & services → Add integration** and search for
   **Blauberg VENTO Expert**. Enter a name and the IPv4 address of your master.
   Home Assistant must be able to reach it on UDP port 4000.

<a name="container-installation"></a>

## 📦 Container installation

1. Download `vento-hass-integration-v<VERSION>.zip` from the **Assets** list
   of the release you want. [GitHub releases](https://github.com/tkn777/vento-hass-integration/releases)
2. Extract the ZIP directly into `/config/custom_components/` in your
   Home Assistant volume. Verify that the container can read
   `/config/custom_components/blauberg_vento_expert/manifest.json`.
3. Restart Home Assistant. For a container named `homeassistant`, run
   `docker restart homeassistant`.
4. Go to **Settings → Devices & services → Add integration** and search for
   **Blauberg VENTO Expert**. Enter a name and the current IPv4 address of a
   master. To change the address later, choose **Reconfigure** from the entry's
   menu. Registered entity IDs are preserved when the address changes.
5. Repeat for each additional master address. Home Assistant must be able to
   reach each address on UDP port 4000. If you use a VLAN firewall, allow
   traffic from the Home Assistant host to those addresses and allow replies.

If you install from a checkout, copy the `custom_components/blauberg_vento_expert`
folder into `/config/custom_components/` and continue with step 3.

The `dashboard-vento.yaml` file contains a standalone dashboard with one
section for each of three masters named `VENTO 1`, `VENTO 2`, and `VENTO 3`.
Create an empty dashboard and paste the file contents into the raw
configuration editor. Adjust the entity IDs and sections if you use different
names, the default entity IDs are already in use, or you have fewer than three
independent masters. You can also copy a section into an existing dashboard.

## ⚙️ Features

| Area | Monitoring and controls |
| --- | --- |
| Operation | On/off, three speeds, manual speed value from 22 to 255, ventilation, heat recovery, and supply air |
| Timers | Normal, night, and party modes, time remaining, night and party durations, and boost run-on time |
| Sensors | Humidity and its threshold, relay and 0–10 V inputs, and the 0–10 V signal and its threshold |
| Status | Boost, sensor triggers, faults, filter maintenance, and filter indicator reset |
| Device group | Reported master IP, number of linked units online, and their active slots |
| Cloud | View and change whether the unit allows cloud control. Home Assistant communicates locally. |

The integration marks values as unavailable when the unit omits them from its
response. Wi-Fi setup, device pairing, and firmware maintenance fall outside the
documented UDP commands for this generation.

## ⏱️ Timer byte order

Timer durations are sent as three-byte values in seconds. In the example
settings reply, `00 70 80` represents eight hours in big-endian order.

In **Auto** mode, the integration selects a byte order when only one
interpretation of the received values falls within the documented range. Timer
duration controls stay disabled until the reply identifies the byte order. You
can select **Big endian** or **Little endian** explicitly under **Reconfigure**.
Check the displayed durations against the app before changing them for the
first time.

The integration reads the current state before sending a toggle command. It
sends the command once even if the device does not acknowledge it. After a
change, it reads the state again and reports any mismatch.

## 🪨 Project Status (December 2026)

This project is a deliberately small, complete integration.

Its feature set is stable and sufficient for its intended purpose.
Future changes will primarily consist of bug fixes, portability improvements, documentation updates, and selected feature enhancements.

A low commit frequency is therefore a sign of maturity, not abandonment.

## 🪶 License

MIT License  
Copyright © 2026-2027 Thomas Kuhlmann

[Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTION.md) · [Security](SECURITY.md)
