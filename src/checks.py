def check_duplicate_emails(cursor):

    query = """
    SELECT email, COUNT(*) AS count
    FROM customers
    WHERE email IS NOT NULL
    GROUP BY email
    HAVING COUNT(*) > 1;
    """

    cursor.execute(query)

    return cursor.fetchall()


def check_null_values(cursor):

    query = """
    SELECT
        SUM(name IS NULL),
        SUM(email IS NULL),
        SUM(age IS NULL),
        SUM(status IS NULL)
    FROM customers;
    """

    cursor.execute(query)

    result = cursor.fetchone()

    return {
        "null_names": result[0] or 0,
        "null_emails": result[1] or 0,
        "null_ages": result[2] or 0,
        "null_status": result[3] or 0
    }


def check_invalid_ages(cursor):

    query = """
    SELECT customer_id, name, age
    FROM customers
    WHERE age IS NOT NULL
    AND (age < 0 OR age > 120);
    """

    cursor.execute(query)

    return cursor.fetchall()


def check_invalid_status(cursor):

    query = """
    SELECT customer_id, name, status
    FROM customers
    WHERE status IS NOT NULL
    AND status NOT IN ('Active', 'Inactive');
    """

    cursor.execute(query)

    return cursor.fetchall()