# Experiment 1: Identification of Network Hardware and Network Troubleshooting

Computer Networks Laboratory | Presentation (PowerPoint)

## Overview

This repository contains a presentation for **Experiment 1**, which covers identifying standard network hardware components (NIC, switch, router, Ethernet cable) and using network configuration and diagnostic commands to troubleshoot connectivity issues in a small office network.

## Aim

To identify standard network hardware components such as NICs, switches, routers and cables, and to use network configuration and diagnostic commands to troubleshoot connectivity issues in a small office network.

## Objectives

- Identify the functions of a Network Interface Card (NIC), switch, router and Ethernet cable
- View the IP configuration of a Windows computer
- Use basic network configuration and diagnostic commands
- Test connectivity and identify common network problems

## Repository Contents

| File | Description |
|------|-------------|
| `Experiment1_Network_Hardware.pptx` | 15-slide presentation with definitions, examples and diagrams |
| `README.md` | Project description (this file) |

## Slide Outline

| No. | Slide | Content |
|-----|-------|---------|
| 1 | Title | Experiment name |
| 2 | Aim and Objectives | Purpose of the experiment |
| 3 | Small Office Network | PCs, switch, router and Internet diagram |
| 4 | NIC | Definition, MAC address, card diagram |
| 5 | Switch vs Router | Definitions and comparison table |
| 6 | Ethernet Cable | Cat5e/Cat6, RJ45 pin diagram |
| 7 | Standard Network Hardware Components | Figure of NIC, switch, router, cable |
| 8 | Component, Definition and Example | Requirements table |
| 9 | Software Requirements | Definition, examples, software stack diagram |
| 10 | Important Commands and Their Uses | Command reference table |
| 11 | Command Details: Viewing Configuration | `ipconfig`, `ipconfig /all`, `getmac` with sample output |
| 12 | Command Details: Testing Connectivity | `ping`, `nslookup`, `tracert` with sample output |
| 13 | Troubleshooting Flow | Step-by-step ping and DNS test diagram |
| 14 | Common Problems and Quick Checks | Typical faults and fixes |
| 15 | Conclusion | Summary |

## Requirements

**Hardware**

- Computer with a Network Interface Card (NIC)
- Network switch
- Router
- Ethernet cable (Cat5e/Cat6)

**Software**

- Windows 10/11
- Command Prompt (CMD)

## Commands Covered

| Command | Purpose |
|---------|---------|
| `ipconfig` | Displays basic IP configuration |
| `ipconfig /all` | Detailed adapter info: MAC, DHCP, DNS |
| `ping 127.0.0.1` | Tests the local TCP/IP stack |
| `ping 192.168.1.1` | Tests connectivity to the default gateway |
| `ping 8.8.8.8` | Tests reachability of an external IP |
| `nslookup google.com` | Tests DNS name resolution |
| `tracert google.com` | Shows the route to a destination |
| `getmac` | Displays MAC addresses of interfaces |

## Troubleshooting Approach

Test in order. The first step that fails shows where the fault lies.

1. `ping 127.0.0.1` checks the local TCP/IP stack
2. `ping 192.168.1.1` checks the default gateway (cable, switch, NIC, IP settings)
3. `ping 8.8.8.8` checks Internet access by IP (router or ISP link)
4. `nslookup google.com` checks DNS resolution

## How to Use

1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/<your-repo-name>.git
   ```
2. Open `Experiment1_Network_Hardware.pptx` in Microsoft PowerPoint, LibreOffice Impress or Google Slides.
3. Run the commands from the slides in Command Prompt to repeat the experiment.

## Note

The sample command outputs in the slides are typical examples. Results will differ on your own network.

## Author

Your Name | Roll No. | Course / Class
