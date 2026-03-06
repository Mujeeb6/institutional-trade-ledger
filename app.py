import os
import psycopg2
from flask import Flask, request, jsonify
from psycopg2.extras import RealDictCursor
from decimal import Decimal
from typing import Any, Dict, List, Tuple

app = Flask(__name__)

# Database Settings
DB_HOST = "localhost"
DB_NAME = "postgres"
DB_USER = "postgres"
DB_PASS = "password"

def get_db_connection():
    """Establishes a connection to the PostgreSQL database."""
    conn = psycopg2.connect(
        host=DB_HOST,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASS
    )
    return conn

def init_db() -> None:
    """Creates the table if it doesn't exist."""
    conn = get_db_connection()
    cur = conn.cursor()
    with open('schema.sql', 'r') as f:
        cur.execute(f.read())
    conn.commit()
    cur.close()
    conn.close()
    print("Database initialized successfully!")

# --- API ENDPOINTS ---

@app.route('/trade', methods=['POST'])
def record_trade() -> Any:
    """
    Records a new trade.
    Example Input: {"description": "Buy Apple Stock", "amount": 150.00}
    """
    data: Dict[str, Any] = request.get_json()
    
    # 1. Validate Input
    if not data or 'amount' not in data or 'description' not in data:
        return jsonify({"error": "Missing description or amount"}), 400

    description: str = data['description']
    amount: str = str(data['amount']) # Convert to string for safety

    # 2. Insert into Ledger
    try:
        conn = get_db_connection()
        cur = conn.cursor()
        cur.execute(
            'INSERT INTO transactions (description, amount) VALUES (%s, %s)',
            (description, amount)
        )
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({"message": "Trade recorded successfully"}), 201
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/balance', methods=['GET'])
def get_balance() -> Any:
    """
    Calculates the current balance by SUMMING the ledger.
    This is the 'Functional' approach: State is derived, not stored.
    """
    conn = get_db_connection()
    cur = conn.cursor()
    
    # Get all transaction amounts
    cur.execute('SELECT amount FROM transactions')
    rows = cur.fetchall() # Returns a list of tuples like [(100.00,), (-50.00,)]
    
    cur.close()
    conn.close()

    # Functional Logic: Sum the list
    # The 'row[0]' extracts the number from the tuple
    amounts: List[Decimal] = [row[0] for row in rows]
    total_balance: Decimal = sum(amounts, start=Decimal('0'))
    return jsonify({
        "current_balance": float(total_balance),
        "transaction_count": len(amounts)
    })

# Initialize DB and start app
if __name__ == '__main__':
    # We initialize the DB every time the app starts for simplicity
    init_db()
    app.run(debug=True, port=5000)