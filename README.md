# Netbird Zero Trust Mesh Network Demo

A working demonstration of Netbird's open-source zero trust networking platform built on WireGuard.

## What it does

This PoC demonstrates Netbird's core functionality: creating secure peer-to-peer mesh networks with centralized access control. It shows how Netbird eliminates the need for traditional VPN gateways by establishing direct encrypted connections between devices while maintaining granular security policies.

Key features demonstrated:
- Peer management and monitoring via REST API
- Network policy enforcement 
- Real-time mesh topology visualization
- Security posture monitoring
- Multi-platform setup simulation

## Setup

Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Network Overview
```bash
python3 netbird_cli.py
```

### List Network Peers  
```bash
python3 netbird_cli.py peers
```

### View Network Policies
```bash
python3 netbird_cli.py policies
```

### Real-time Network Monitor
```bash
python3 mesh_monitor.py
```

### Setup Simulation
```bash
python3 setup_demo.py
```

### API Integration

To use real data instead of demo mode, set your API token:
```bash
export NETBIRD_API_TOKEN="your_token_here"
```

Get your API token from the Netbird dashboard at https://app.netbird.io/

## Architecture

Netbird creates a WireGuard-based overlay network that:
- Establishes peer-to-peer connections automatically
- Uses NAT traversal to work behind firewalls  
- Applies zero trust access policies centrally
- Supports SSO/MFA authentication
- Provides quantum-resistant encryption via Rosenpass

Unlike traditional VPNs, traffic flows directly between peers without routing through central gateways, improving performance and reducing single points of failure.

## Source

Based on Netbird (https://github.com/netbirdio/netbird) - an open-source alternative to proprietary ZTNA solutions like Tailscale or ZeroTier, with 21k+ GitHub stars and active development.