import csv
import logging
from pathlib import Path

from .database import create_connection
from .checks import (
    check_duplicate_emails,
    check_null_values,
    check_invalid_ages,
    check_invalid_status
)


# ==========================================
# PROJECT DIRECTORIES
# ==========================================

BASE_DIR = Path(__file__).resolve().parent.parent

REPORTS_DIR = BASE_DIR / "reports"
LOGS_DIR = BASE_DIR / "logs"

REPORTS_DIR.mkdir(exist_ok=True)
LOGS_DIR.mkdir(exist_ok=True)


# ==========================================
# LOGGING CONFIGURATION
# ==========================================

LOG_FILE = LOGS_DIR / "monitoring.log"

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_monitoring():

    logging.info("Database monitoring started.")

    connection = None
    cursor = None

    try:

        # ==========================================
        # CONNECT TO DATABASE
        # ==========================================

        connection = create_connection()
        cursor = connection.cursor()

        logging.info("Successfully connected to MySQL.")

        print("=" * 60)
        print("        SQL DATABASE MONITORING SYSTEM")
        print("=" * 60)

        print("\nSuccessfully connected to MySQL!")


        # ==========================================
        # TOTAL RECORDS
        # ==========================================

        cursor.execute("SELECT COUNT(*) FROM customers")

        total_records = cursor.fetchone()[0]


        # ==========================================
        # RUN MONITORING CHECKS
        # ==========================================

        duplicates = check_duplicate_emails(cursor)

        null_values = check_null_values(cursor)

        invalid_ages = check_invalid_ages(cursor)

        invalid_statuses = check_invalid_status(cursor)


        # ==========================================
        # CALCULATE ISSUES
        # ==========================================

        duplicate_count = len(duplicates)

        null_count = sum(null_values.values())

        invalid_age_count = len(invalid_ages)

        invalid_status_count = len(invalid_statuses)

        total_issues = (
            duplicate_count
            + null_count
            + invalid_age_count
            + invalid_status_count
        )


        # ==========================================
        # DATABASE HEALTH
        # ==========================================

        if total_issues == 0:
            health_status = "HEALTHY"
        else:
            health_status = "UNHEALTHY"


        # ==========================================
        # DISPLAY REPORT
        # ==========================================

        print("\n")
        print("=" * 60)
        print("              DATABASE HEALTH REPORT")
        print("=" * 60)

        print(f"Total Records       : {total_records}")
        print(f"Duplicate Issues    : {duplicate_count}")
        print(f"NULL Issues         : {null_count}")
        print(f"Invalid Age Issues  : {invalid_age_count}")
        print(f"Invalid Status      : {invalid_status_count}")
        print(f"Total Issues        : {total_issues}")

        print("-" * 60)

        print(f"Overall Health      : {health_status}")

        print("=" * 60)


        # ==========================================
        # SAVE CSV REPORT
        # ==========================================

        report_file = REPORTS_DIR / "database_health_report.csv"

        with open(
            report_file,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Metric",
                "Value"
            ])

            writer.writerow([
                "Total Records",
                total_records
            ])

            writer.writerow([
                "Duplicate Issues",
                duplicate_count
            ])

            writer.writerow([
                "NULL Issues",
                null_count
            ])

            writer.writerow([
                "Invalid Age Issues",
                invalid_age_count
            ])

            writer.writerow([
                "Invalid Status Issues",
                invalid_status_count
            ])

            writer.writerow([
                "Total Issues",
                total_issues
            ])

            writer.writerow([
                "Database Health",
                health_status
            ])


        print("\nCSV report saved successfully.")

        logging.info(
            f"Monitoring completed. "
            f"Total records={total_records}, "
            f"Total issues={total_issues}, "
            f"Health={health_status}"
        )


    except Exception as error:

        logging.error(
            f"Monitoring failed: {error}"
        )

        print("\n❌ Monitoring failed.")
        print(f"Error: {error}")


    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()

        logging.info("Database connection closed.")
        logging.info("Database monitoring finished.")