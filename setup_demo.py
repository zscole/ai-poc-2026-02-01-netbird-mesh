#!/usr/bin/env python3

import json
import subprocess
import platform
import sys
import os
from datetime import datetime

class NetbirdSetupDemo:
    """Demonstrate Netbird setup and configuration."""
    
    def __init__(self):
        self.os_type = platform.system().lower()
        self.setup_completed = False
    
    def check_requirements(self):
        """Check system requirements for Netbird."""
        print("🔍 Checking System Requirements")
        print("=" * 40)
        
        requirements = {
            "Operating System": self._check_os_support(),
            "WireGuard Support": self._check_wireguard(),
            "Network Connectivity": self._check_network(),
            "Privileges": self._check_privileges()
        }
        
        for req, status in requirements.items():
            icon = "✅" if status else "❌"
            print(f"{icon} {req}")
        
        all_good = all(requirements.values())
        print(f"\n{'✅ System ready for Netbird' if all_good else '❌ Some requirements not met'}")
        return all_good
    
    def _check_os_support(self):
        """Check if OS is supported."""
        supported = ['linux', 'darwin', 'windows']
        return self.os_type in supported
    
    def _check_wireguard(self):
        """Check WireGuard availability."""
        try:
            # Try to find WireGuard
            if self.os_type == 'linux':
                result = subprocess.run(['modprobe', '-n', 'wireguard'], 
                                      capture_output=True, text=True)
                return result.returncode == 0
            elif self.os_type == 'darwin':
                # On macOS, check for wireguard-tools via brew
                result = subprocess.run(['which', 'wg'], 
                                      capture_output=True, text=True)
                return result.returncode == 0
            return True  # Assume available on other platforms
        except:
            return False
    
    def _check_network(self):
        """Check network connectivity."""
        try:
            import socket
            socket.create_connection(("8.8.8.8", 53), timeout=3)
            return True
        except:
            return False
    
    def _check_privileges(self):
        """Check if running with appropriate privileges."""
        if self.os_type in ['linux', 'darwin']:
            return os.geteuid() == 0 or os.access('/dev/net/tun', os.R_OK | os.W_OK)
        return True  # Assume OK on Windows
    
    def show_installation_commands(self):
        """Show installation commands for different platforms."""
        print("\n📦 Installation Commands")
        print("=" * 35)
        
        commands = {
            'linux': {
                'Ubuntu/Debian': 'curl -fsSL https://pkgs.netbird.io/debian/public.key | sudo apt-key add - && echo "deb https://pkgs.netbird.io/debian stable main" | sudo tee /etc/apt/sources.list.d/netbird.list && sudo apt update && sudo apt install netbird',
                'RHEL/CentOS': 'curl -fsSL https://pkgs.netbird.io/centos/netbird.repo | sudo tee /etc/yum.repos.d/netbird.repo && sudo yum install netbird',
                'Arch Linux': 'yay -S netbird-bin'
            },
            'darwin': {
                'Homebrew': 'brew install netbirdio/tap/netbird',
                'Direct Download': 'Download from https://github.com/netbirdio/netbird/releases'
            },
            'windows': {
                'Chocolatey': 'choco install netbird',
                'Direct Download': 'Download MSI from https://github.com/netbirdio/netbird/releases'
            }
        }
        
        if self.os_type in commands:
            for method, command in commands[self.os_type].items():
                print(f"\n{method}:")
                print(f"  {command}")
        else:
            print("Visit https://github.com/netbirdio/netbird/releases for downloads")
    
    def simulate_peer_setup(self):
        """Simulate setting up a peer."""
        print("\n⚙️ Peer Setup Simulation")
        print("=" * 35)
        
        setup_steps = [
            ("Initializing Netbird client", "netbird status"),
            ("Authenticating with SSO", "netbird login"),
            ("Generating peer keys", "Generating WireGuard keypair..."),
            ("Registering with management", "Peer registered successfully"),
            ("Applying network policies", "Policies synchronized"),
            ("Starting WireGuard tunnel", "Tunnel interface created"),
            ("Establishing connections", "Connected to 3 peers")
        ]
        
        import time
        for i, (description, command) in enumerate(setup_steps, 1):
            print(f"\n{i}. {description}")
            print(f"   $ {command}")
            time.sleep(1)
            print("   ✅ Complete")
        
        print("\n🎉 Peer setup complete!")
        print("Your device is now part of the secure mesh network")
        self.setup_completed = True
    
    def show_configuration_options(self):
        """Show various configuration options."""
        print("\n⚙️ Configuration Options")
        print("=" * 35)
        
        config_example = {
            "management-url": "https://api.netbird.io",
            "admin-url": "https://app.netbird.io", 
            "interface-name": "wt0",
            "wireguard-port": 51820,
            "log-level": "info",
            "disable-auto-connect": False,
            "server-sso-enabled": True
        }
        
        print("Sample configuration (netbird.json):")
        print(json.dumps(config_example, indent=2))
        
        print(f"\nConfiguration file locations:")
        if self.os_type == 'linux':
            print("  System: /etc/netbird/config.json")
            print("  User: ~/.netbird/config.json")
        elif self.os_type == 'darwin':
            print("  System: /etc/netbird/config.json") 
            print("  User: ~/Library/Application Support/netbird/config.json")
        elif self.os_type == 'windows':
            print("  System: C:\\Program Files\\Netbird\\config.json")
            print("  User: %APPDATA%\\netbird\\config.json")
    
    def show_network_policies_example(self):
        """Show example network policies."""
        print("\n🛡️ Example Network Policies")
        print("=" * 40)
        
        policies = [
            {
                "name": "developers-to-staging",
                "description": "Allow developers access to staging servers",
                "source_groups": ["developers"],
                "destination_groups": ["staging-servers"],
                "ports": ["22", "80", "443"],
                "protocol": "tcp"
            },
            {
                "name": "admin-full-access", 
                "description": "Full network access for administrators",
                "source_groups": ["administrators"],
                "destination_groups": ["all-resources"],
                "ports": ["*"],
                "protocol": "all"
            },
            {
                "name": "deny-production-access",
                "description": "Block access to production from dev machines",
                "source_groups": ["dev-machines"],
                "destination_groups": ["production-servers"],
                "action": "deny"
            }
        ]
        
        for i, policy in enumerate(policies, 1):
            print(f"{i}. {policy['name']}")
            print(f"   Description: {policy['description']}")
            print(f"   Sources: {', '.join(policy['source_groups'])}")
            print(f"   Destinations: {', '.join(policy['destination_groups'])}")
            if 'ports' in policy:
                print(f"   Ports: {', '.join(policy['ports'])}")
            print(f"   Action: {policy.get('action', 'allow')}")
            print()
    
    def show_cli_commands(self):
        """Show useful CLI commands."""
        print("\n💻 Useful CLI Commands")
        print("=" * 30)
        
        commands = [
            ("netbird status", "Show connection status"),
            ("netbird up", "Connect to the network"),
            ("netbird down", "Disconnect from network"),
            ("netbird login", "Authenticate with SSO"),
            ("netbird logout", "Clear authentication"),
            ("netbird list", "List accessible peers"),
            ("netbird ssh peer-name", "SSH to a peer"),
            ("netbird version", "Show version info")
        ]
        
        for command, description in commands:
            print(f"  {command:<20} - {description}")

def main():
    """Main demo runner."""
    demo = NetbirdSetupDemo()
    
    print("🌐 Netbird Setup and Configuration Demo")
    print("=" * 50)
    print("This demo shows how to set up and configure Netbird")
    print("for zero trust mesh networking.\n")
    
    # Run through demo steps
    demo.check_requirements()
    demo.show_installation_commands()
    demo.simulate_peer_setup()
    demo.show_configuration_options()
    demo.show_network_policies_example()
    demo.show_cli_commands()
    
    print("\n📚 Next Steps:")
    print("1. Install Netbird using the commands above")
    print("2. Run 'netbird login' to authenticate")
    print("3. Configure network policies via the web UI")
    print("4. Add more peers to build your mesh network")
    print("5. Monitor connections with 'netbird status'")
    
    print(f"\n🔗 Learn More:")
    print("  Documentation: https://docs.netbird.io/")
    print("  GitHub: https://github.com/netbirdio/netbird")
    print("  Community: https://netbird.io/slack")

if __name__ == '__main__':
    main()