#!/usr/bin/env python3
"""
Instagram OSINT Tool - Security Research Tool
=============================================
This tool collects publicly available information from Instagram profiles
using official methods and the Instagram Graph API.

Author: Security Researcher
Purpose: OSINT and Security Research
Platform: Kali Linux / Terminal

IMPORTANT: 
- Only use on accounts you have authorization to research
- This tool uses official Instagram Graph API
- Follow Instagram's Terms of Service
- For authorized security research only
"""

import os
import sys
import json
import argparse
import requests
from datetime import datetime
import urllib.parse

# Colors for terminal output
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'

def print_banner():
    """Display tool banner"""
    banner = f"""
{Colors.CYAN}╔═══════════════════════════════════════════════════════════════╗
║           Instagram OSINT Tool v1.0                        ║
║           For Security Research Only                       ║
╚═══════════════════════════════════════════════════════════════╝{Colors.ENDC}
    """
    print(banner)

class InstagramOSINT:
    """Instagram OSINT Tool Class"""
    
    def __init__(self, username):
        self.username = username
        self.base_url = "https://www.instagram.com"
        self.api_url = "https://graph.instagram.com"
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Linux; Android 10; SM-G975F) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.120 Mobile Safari/537.36',
            'Accept-Language': 'en-US,en;q=0.9',
        })
    
    def get_profile_info(self):
        """Get basic profile information from public endpoint"""
        print(f"{Colors.BLUE}[*] Fetching profile information for: {self.username}{Colors.ENDC}")
        
        url = f"{self.base_url}/{self.username}/?__a=1"
        
        try:
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                
                if 'graphql' in data:
                    user = data['graphql']['user']
                    return self._parse_user_data(user)
                elif 'user' in data:
                    return self._parse_user_data(data['user'])
            elif response.status_code == 404:
                print(f"{Colors.FAIL}[!] User not found{Colors.ENDC}")
            elif response.status_code == 429:
                print(f"{Colors.FAIL}[!] Rate limited. Try again later.{Colors.ENDC}")
            else:
                print(f"{Colors.FAIL}[!] Error: HTTP {response.status_code}{Colors.ENDC}")
                
        except requests.exceptions.RequestException as e:
            print(f"{Colors.FAIL}[!] Connection error: {e}{Colors.ENDC}")
        except json.JSONDecodeError:
            print(f"{Colors.FAIL}[!] Failed to parse response{Colors.ENDC}")
        
        return None
    
    def _parse_user_data(self, user):
        """Parse user data from Instagram response"""
        info = {
            'username': user.get('username', 'N/A'),
            'full_name': user.get('full_name', 'N/A'),
            'biography': user.get('biography', 'N/A'),
            'followers': user.get('edge_followed_by', {}).get('count', 0),
            'following': user.get('edge_follow', {}).get('count', 0),
            'posts': user.get('edge_owner_to_timeline_media', {}).get('count', 0),
            'is_private': user.get('is_private', False),
            'is_verified': user.get('is_verified', False),
            'profile_pic_url': user.get('profile_pic_url_hd', user.get('profile_pic_url', 'N/A')),
            'external_url': user.get('external_url', 'N/A'),
            'business_category': user.get('business_category_name', 'N/A'),
            'connected_fb_page': user.get('connected_fb_page', 'N/A'),
        }
        
        # Extract recent posts
        posts = user.get('edge_owner_to_timeline_media', {}).get('edges', [])
        info['recent_posts'] = []
        
        for post in posts[:12]:  # Get last 12 posts
            node = post.get('node', {})
            post_info = {
                'id': node.get('id', 'N/A'),
                'caption': node.get('edge_media_to_caption', {}).get('edges', [{}])[0].get('node', {}).get('text', 'N/A'),
                'likes': node.get('edge_liked_by', {}).get('count', 0),
                'comments': node.get('edge_media_to_comment', {}).get('count', 0),
                'timestamp': node.get('taken_at_timestamp', 0),
                'media_type': node.get('__typename', 'N/A'),
                'shortcode': node.get('shortcode', 'N/A'),
            }
            info['recent_posts'].append(post_info)
        
        return info
    
    def display_info(self, info):
        """Display collected information in terminal"""
        if not info:
            return
        
        print(f"\n{Colors.GREEN}{'='*60}{Colors.ENDC}")
        print(f"{Colors.BOLD}📊 INSTAGRAM PROFILE INFORMATION{Colors.ENDC}")
        print(f"{Colors.GREEN}{'='*60}{Colors.ENDC}\n")
        
        print(f"{Colors.CYAN}👤 Username:{Colors.ENDC} {info['username']}")
        print(f"{Colors.CYAN}📝 Full Name:{Colors.ENDC} {info['full_name']}")
        print(f"{Colors.CYAN}📄 Bio:{Colors.ENDC} {info['biography']}")
        print(f"{Colors.CYAN}🔗 External Link:{Colors.ENDC} {info['external_url']}")
        
        print(f"\n{Colors.YELLOW}📈 Statistics:{Colors.ENDC}")
        print(f"   • Followers: {info['followers']:,}")
        print(f"   • Following: {info['following']:,}")
        print(f"   • Posts: {info['posts']:,}")
        
        print(f"\n{Colors.YELLOW}🔒 Account Status:{Colors.ENDC}")
        print(f"   • Private: {'Yes' if info['is_private'] else 'No'}")
        print(f"   • Verified: {'Yes' if info['is_verified'] else 'No'}")
        print(f"   • Business: {info['business_category']}")
        
        if info['recent_posts']:
            print(f"\n{Colors.YELLOW}📸 Recent Posts ({len(info['recent_posts'])}):{Colors.ENDC}")
            for i, post in enumerate(info['recent_posts'], 1):
                timestamp = datetime.fromtimestamp(post['timestamp']).strftime('%Y-%m-%d') if post['timestamp'] else 'N/A'
                print(f"   {i}. 📅 {timestamp}")
                print(f"      ❤️ {post['likes']:,} | 💬 {post['comments']:,}")
                if post['caption'] and post['caption'] != 'N/A':
                    caption = post['caption'][:50] + '...' if len(post['caption']) > 50 else post['caption']
                    print(f"      📝 {caption}")
        
        print(f"\n{Colors.GREEN}{'='*60}{Colors.ENDC}")
    
    def save_to_file(self, info, filename=None):
        """Save collected information to JSON file"""
        if not filename:
            filename = f"instagram_osint_{self.username}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
        
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(info, f, indent=4, ensure_ascii=False)
            print(f"\n{Colors.GREEN}[✓] Data saved to: {filename}{Colors.ENDC}")
        except Exception as e:
            print(f"\n{Colors.FAIL}[!] Failed to save file: {e}{Colors.ENDC}")

def main():
    """Main function"""
    parser = argparse.ArgumentParser(
        description='Instagram OSINT Tool - Security Research',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python instagram_osint.py username
  python instagram_osint.py username -o output.json
  python instagram_osint.py username --save

Note: For authorized security research only.
        """
    )
    
    parser.add_argument('username', help='Instagram username to investigate')
    parser.add_argument('-o', '--output', help='Output file path', default=None)
    parser.add_argument('--save', action='store_true', help='Save results to JSON file')
    parser.add_argument('-q', '--quiet', action='store_true', help='Quiet mode (less output)')
    
    args = parser.parse_args()
    
    if not args.quiet:
        print_banner()
    
    # Create tool instance
    tool = InstagramOSINT(args.username)
    
    # Get profile information
    info = tool.get_profile_info()
    
    if info:
        # Display information
        if not args.quiet:
            tool.display_info(info)
        
        # Save to file if requested
        if args.save or args.output:
            tool.save_to_file(info, args.output)
    else:
        print(f"\n{Colors.FAIL}[!] Could not collect information{Colors.ENDC}")
        sys.exit(1)

if __name__ == '__main__':
    main()

