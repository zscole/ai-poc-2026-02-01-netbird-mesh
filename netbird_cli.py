#!/usr/bin/env python3

import requests
import json
import os
import sys
import subprocess
import platform
from datetime import datetime
from typing import Dict, List, Optional

class NetbirdAPI:
    """Netbird API client for managing mesh network peers and policies."""
    
    def __init__(self, api_url: str = "https://api.netbird.io", api_token: str = None):
        self.base_url = api_url.rstrip('/')
        self.session = requests.Session()
        
        # Try to get token from env if not provided
        token = api_token or os.environ.get('NETBIRD_API_TOKEN')
        if token:
            self.session.headers.update({
                'Authorization': f'Token {token}',
                'Content-Type': 'application/json'
            })
        
        # Demo mode - we'll simulate responses for educational purposes
        self.demo_mode = not bool(token)
        if self.demo_mode:
            print("Running in demo mode - simulating API responses")
    
    def _make_request(self, method: str, endpoint: str, **kwargs) -> Dict:
        """Make API request or return demo data."""
        if self.demo_mode:
            return self._get_demo_response(endpoint)
        
        try:
            response = self.session.request(
                method, 
                f"{self.base_url}/api{endpoint}",
                **kwargs
            )
            response.raise_for_status()
            return response.json() if response.content else {}
        except requests.RequestException as e:
            print(f"API Error: {e}")
            return {}
    
    def _get_demo_response(self, endpoint: str) -> Dict:
        """Return simulated responses for demo purposes."""
        demo_responses = {
            '/peers': [
                {
                    "id": "demo_peer_001",
                    "name": "dev-laptop",
                    "created_at": "2024-01-15T10:30:00Z",
                    "ip": "10.64.0.10",
                    "connection_ip": "203.0.113.45",
                    "connected": True,
                    "last_seen": datetime.now().isoformat() + "Z",
                    "os": f"{platform.system()} {platform.release()}",
                    "kernel_version": platform.version().split()[0] if platform.version() else "unknown",
                    "version": "0.24.0",
                    "groups": [
                        {"id": "grp_001", "name": "developers", "peers_count": 3},
                        {"id": "grp_002", "name": "all-users", "peers_count": 12}
                    ],
                    "accessible_peers_count": 8
                },
                {
                    "id": "demo_peer_002", 
                    "name": "prod-server",
                    "created_at": "2024-01-10T09:15:00Z",
                    "ip": "10.64.0.20",
                    "connection_ip": "198.51.100.30",
                    "connected": True,
                    "last_seen": datetime.now().isoformat() + "Z",
                    "os": "Linux 6.2.0",
                    "kernel_version": "6.2.0-39-generic",
                    "version": "0.24.0",
                    "groups": [
                        {"id": "grp_003", "name": "servers", "peers_count": 5},
                        {"id": "grp_002", "name": "all-users", "peers_count": 12}
                    ],
                    "accessible_peers_count": 12
                }
            ],
            '/groups': [
                {
                    "id": "grp_001",
                    "name": "developers",
                    "peers_count": 3,
                    "issued": "api"
                },
                {
                    "id": "grp_002", 
                    "name": "all-users",
                    "peers_count": 12,
                    "issued": "api"
                },
                {
                    "id": "grp_003",
                    "name": "servers", 
                    "peers_count": 5,
                    "issued": "api"
                }
            ],
            '/policies': [
                {
                    "id": "pol_001",
                    "name": "allow-dev-to-servers",
                    "description": "Allow developers access to server resources",
                    "enabled": True,
                    "query": "",
                    "sources": [{"id": "grp_001", "name": "developers"}],
                    "destinations": [{"id": "grp_003", "name": "servers"}],
                    "bidirectional": False,
                    "protocol": "all",
                    "action": "accept"
                },
                {
                    "id": "pol_002",
                    "name": "internal-mesh-traffic",
                    "description": "Allow all internal mesh communication", 
                    "enabled": True,
                    "query": "",
                    "sources": [{"id": "grp_002", "name": "all-users"}],
                    "destinations": [{"id": "grp_002", "name": "all-users"}],
                    "bidirectional": True,
                    "protocol": "all", 
                    "action": "accept"
                }
            ],
            '/accounts': {
                "id": "acc_demo_001",
                "domain": "demo.netbird.io",
                "domain_category": "private",
                "created_at": "2024-01-01T00:00:00Z",
                "peer_groups_enabled": True,
                "peer_groups_enabled_web": True,
                "peer_groups_enabled_api": True
            }
        }
        
        return demo_responses.get(endpoint, {})
    
    def list_peers(self) -> List[Dict]:
        """List all peers in the network."""
        return self._make_request('GET', '/peers')
    
    def list_groups(self) -> List[Dict]:
        """List all groups."""
        return self._make_request('GET', '/groups')
    
    def list_policies(self) -> List[Dict]:
        """List all network policies."""
        return self._make_request('GET', '/policies')
    
    def get_account_info(self) -> Dict:
        """Get account information."""
        return self._make_request('GET', '/accounts')

def format_peer_info(peer: Dict) -> str:
    """Format peer information for display."""
    status = "🟢 Online" if peer.get('connected') else "🔴 Offline"
    groups = ", ".join([g['name'] for g in peer.get('groups', [])])
    
    return f"""
Peer: {peer['name']} ({peer['id'][:12]}...)
  Status: {status}
  IP: {peer['ip']}
  External IP: {peer.get('connection_ip', 'Unknown')}
  OS: {peer.get('os', 'Unknown')}
  Version: {peer.get('version', 'Unknown')}
  Groups: {groups or 'None'}
  Accessible Peers: {peer.get('accessible_peers_count', 0)}
  Last Seen: {peer.get('last_seen', 'Unknown')}
"""

def format_policy_info(policy: Dict) -> str:
    """Format policy information for display."""
    status = "✅ Enabled" if policy.get('enabled') else "❌ Disabled"
    sources = ", ".join([s['name'] for s in policy.get('sources', [])])
    destinations = ", ".join([d['name'] for d in policy.get('destinations', [])])
    
    return f"""
Policy: {policy['name']} ({policy['id'][:12]}...)
  Status: {status}
  Description: {policy.get('description', 'No description')}
  Sources: {sources}
  Destinations: {destinations}
  Protocol: {policy.get('protocol', 'all')}
  Bidirectional: {policy.get('bidirectional', False)}
"""

def simulate_network_setup():
    """Simulate setting up a mesh network."""
    print("🔧 Netbird Mesh Network Setup Simulation")
    print("=" * 50)
    
    setup_steps = [
        "Installing Netbird agent...",
        "Generating peer keys...", 
        "Registering with management server...",
        "Establishing WireGuard tunnels...",
        "Applying network policies...",
        "Mesh network ready!"
    ]
    
    import time
    for step in setup_steps:
        print(f"⏳ {step}")
        time.sleep(0.5)
    
    print("\n✅ Mesh network established!")
    print("🌐 All peers can now communicate securely through encrypted tunnels")

def main():
    """Main CLI interface."""
    if len(sys.argv) > 1:
        command = sys.argv[1]
    else:
        command = 'overview'
    
    # Initialize API client
    api = NetbirdAPI()
    
    if command == 'peers':
        print("📱 Netbird Peers")
        print("=" * 40)
        peers = api.list_peers()
        if peers:
            for peer in peers:
                print(format_peer_info(peer))
        else:
            print("No peers found or API unavailable")
    
    elif command == 'groups':
        print("👥 Netbird Groups")
        print("=" * 40)
        groups = api.list_groups()
        if groups:
            for group in groups:
                print(f"Group: {group['name']} ({group['peers_count']} peers)")
        else:
            print("No groups found or API unavailable")
    
    elif command == 'policies':
        print("🛡️ Network Policies")
        print("=" * 40)
        policies = api.list_policies()
        if policies:
            for policy in policies:
                print(format_policy_info(policy))
        else:
            print("No policies found or API unavailable")
    
    elif command == 'account':
        print("🏢 Account Information")
        print("=" * 40)
        account = api.get_account_info()
        if account:
            print(f"Domain: {account.get('domain', 'Unknown')}")
            print(f"Created: {account.get('created_at', 'Unknown')}")
            print(f"Groups Enabled: {account.get('peer_groups_enabled', False)}")
        else:
            print("Account info unavailable")
    
    elif command == 'setup':
        simulate_network_setup()
    
    elif command == 'help':
        print("""
Netbird CLI Demo

Commands:
  overview  - Show network overview (default)
  peers     - List all network peers
  groups    - List peer groups
  policies  - Show network policies
  account   - Display account information
  setup     - Simulate network setup
  help      - Show this help

Environment Variables:
  NETBIRD_API_TOKEN - Your Netbird API token for real data

Note: Without an API token, demo data is shown for educational purposes.
        """)
    
    else:  # default overview
        print("🌐 Netbird Zero Trust Network Overview")
        print("=" * 45)
        
        # Show account info
        account = api.get_account_info()
        if account:
            print(f"Network Domain: {account.get('domain', 'demo.netbird.io')}")
        
        # Show peer summary
        peers = api.list_peers()
        if peers:
            online_peers = sum(1 for p in peers if p.get('connected'))
            print(f"Peers: {len(peers)} total, {online_peers} online")
        
        # Show group summary  
        groups = api.list_groups()
        if groups:
            print(f"Groups: {len(groups)} configured")
        
        # Show policy summary
        policies = api.list_policies()
        if policies:
            enabled_policies = sum(1 for p in policies if p.get('enabled'))
            print(f"Policies: {enabled_policies}/{len(policies)} active")
        
        print(f"\nRun '{sys.argv[0]} help' for more commands")

if __name__ == '__main__':
    main()