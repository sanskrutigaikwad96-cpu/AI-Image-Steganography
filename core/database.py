import mysql.connector
from mysql.connector import Error, pooling
from datetime import datetime
import logging

from config.settings import MYSQL_CONFIG

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create connection pool for better performance
try:
    connection_pool = pooling.MySQLConnectionPool(
        pool_name="steganography_pool",
        pool_size=5,
        **MYSQL_CONFIG
    )
    logger.info("✓ MySQL connection pool created successfully")
except Error as err:
    logger.error(f"✗ Failed to create connection pool: {err}")
    connection_pool = None


def get_db_connection():
    """Get a connection from the pool with error handling"""
    try:
        if connection_pool is None:
            raise Error("Connection pool not initialized")
        conn = connection_pool.get_connection()
        logger.info("✓ Database connection established")
        return conn
    except Error as err:
        logger.error(f"✗ Database connection failed: {err}")
        raise


def init_db():
    """Initialize database and create tables if they don't exist"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Create database if it doesn't exist
        create_db_query = f"CREATE DATABASE IF NOT EXISTS {MYSQL_CONFIG['database']}"
        cursor.execute(create_db_query)
        logger.info(f"✓ Database '{MYSQL_CONFIG['database']}' ensured")
        
        # Create history table
        create_table_query = """
        CREATE TABLE IF NOT EXISTS history (
            id INT AUTO_INCREMENT PRIMARY KEY,
            operation VARCHAR(100) NOT NULL,
            filename VARCHAR(255),
            payload_size INT,
            encryption VARCHAR(100),
            mse FLOAT,
            psnr FLOAT,
            ssim FLOAT,
            ai_label VARCHAR(100),
            ai_confidence FLOAT,
            attack VARCHAR(100),
            notes TEXT,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
            INDEX idx_created_at (created_at),
            INDEX idx_operation (operation)
        ) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci
        """
        cursor.execute(create_table_query)
        conn.commit()
        logger.info("✓ Table 'history' created successfully")
        
    except Error as err:
        logger.error(f"✗ Error initializing database: {err}")
        raise
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


def log_history(
    operation,
    filename=None,
    payload_size=None,
    encryption=None,
    mse=None,
    psnr=None,
    ssim=None,
    ai_label=None,
    ai_confidence=None,
    attack=None,
    notes=None,
):
    """Log an operation to the history table"""
    try:
        init_db()
        conn = get_db_connection()
        cursor = conn.cursor()
        
        created_at = datetime.utcnow().isoformat(sep=" ", timespec="seconds")
        
        insert_query = """
        INSERT INTO history (
            operation,
            filename,
            payload_size,
            encryption,
            mse,
            psnr,
            ssim,
            ai_label,
            ai_confidence,
            attack,
            notes,
            created_at
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        
        values = (
            operation,
            filename,
            payload_size,
            encryption,
            mse,
            psnr,
            ssim,
            ai_label,
            ai_confidence,
            attack,
            notes,
            created_at,
        )
        
        cursor.execute(insert_query, values)
        conn.commit()
        logger.info(f"✓ History logged: {operation}")
        
    except Error as err:
        logger.error(f"✗ Error logging history: {err}")
        raise
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


def fetch_history(limit=50):
    """Fetch history records from the database"""
    try:
        init_db()
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        
        query = """
        SELECT id, operation, filename, payload_size, encryption, mse, psnr, ssim, 
               ai_label, ai_confidence, attack, notes, created_at 
        FROM history 
        ORDER BY id DESC 
        LIMIT %s
        """
        
        cursor.execute(query, (limit,))
        rows = cursor.fetchall()
        logger.info(f"✓ Fetched {len(rows)} history records")
        return rows
        
    except Error as err:
        logger.error(f"✗ Error fetching history: {err}")
        return []
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


def test_connection():
    """Test the database connection"""
    conn = None
    cursor = None
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT 1")
        result = cursor.fetchone()
        logger.info("✓ Database connection test successful")
        return True
    except Error as err:
        logger.error(f"✗ Database connection test failed: {err}")
        return False
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
