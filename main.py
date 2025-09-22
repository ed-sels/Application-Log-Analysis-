import random
import time
from datetime import datetime

# Log levels and components
log_levels = ["INFO", "WARNING", "ERROR"]
components = ["AuthService", "AppServer", "Database", "PaymentService", "InventoryService"]

# Example messages
messages = {
    "INFO": [
        "User login successful - userID: {id}",
        "Payment processed successfully - TransactionID: TXN{id}",
        "Product inventory updated - ProductID: {id}",
        "Scaling additional server instance initiated",
    ],
    "WARNING": [
        "High memory usage detected: {value}% utilization",
        "Query execution time unusually high ({value} seconds)",
        "CPU usage spiked to {value}%",
    ],
    "ERROR": [
        "Database connection timeout for query: SELECT * FROM users WHERE status='active'",
        "Payment failed: Gateway connection timeout - TransactionID: TXN{id}",
        "Repeated database connection timeout - pool limit exceeded",
        "Service response delayed: {value}ms latency detected",
    ]
}

def generate_log():
    level = random.choice(log_levels)
    component = random.choice(components)
    message_template = random.choice(messages[level])

    # Replace placeholders with random values
    message = message_template.format(
        id=random.randint(1000, 9999),
        value=random.randint(50, 5000)
    )

    timestamp = datetime.now().strftime("[%Y-%m-%d %H:%M:%S]")
    return f"{timestamp} {level:<7} [{component}] - {message}"

# Generate logs continuously
with open("application_logs.txt", "a") as log_file:
    for _ in range(20):  # Generate 20 logs
        log_entry = generate_log()
        print(log_entry)
        log_file.write(log_entry + "\n")
        time.sleep(1)  # 1-second delay between logs
