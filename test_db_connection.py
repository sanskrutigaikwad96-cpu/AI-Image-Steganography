#!/usr/bin/env python3
"""
Database Connection Test Script
This script tests the MySQL database connection and initializes the database
"""

import sys
import os

# Add the project root to the path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from core.database import test_connection, init_db
from config.settings import MYSQL_CONFIG
import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)


def main():
    """Test the database connection and initialize the database"""
    print("\n" + "="*60)
    print("DATABASE CONNECTION TEST")
    print("="*60 + "\n")
    
    # Display configuration (without password)
    print("📋 Configuration:")
    print(f"   Host: {MYSQL_CONFIG['host']}")
    print(f"   Port: {MYSQL_CONFIG['port']}")
    print(f"   User: {MYSQL_CONFIG['user']}")
    print(f"   Database: {MYSQL_CONFIG['database']}")
    print(f"   Charset: {MYSQL_CONFIG['charset']}\n")
    
    # Test connection
    print("🔄 Testing connection...")
    if test_connection():
        print("✅ Connection test PASSED!\n")
        
        # Initialize database
        print("🔄 Initializing database...")
        try:
            init_db()
            print("✅ Database initialization SUCCESSFUL!\n")
            
            print("="*60)
            print("✨ All tests passed! Database is ready to use.")
            print("="*60 + "\n")
            return 0
        except Exception as e:
            print(f"❌ Database initialization FAILED: {e}\n")
            print("="*60 + "\n")
            return 1
    else:
        print("❌ Connection test FAILED!\n")
        print("="*60)
        print("⚠️  Please check your configuration:")
        print("   1. Ensure MySQL is running")
        print("   2. Verify credentials in .env file")
        print("   3. Check if host and port are correct")
        print("="*60 + "\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
