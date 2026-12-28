from pathlib import Path
from app.database.connection import get_db

def create_tables():

    # schema.sql file path
    schema_path = (
        Path(__file__).resolve().parents[2]
        / "sql"
        / "schema.sql"
    )

    # read file
    with open(schema_path, "r", encoding="utf-8") as file:
        sql_script = file.read()

    # get a database connection
    db_generator = get_db()
    db = next(db_generator)

    try:

        # Execute the SQL script
        with db.cursor() as cursor:
            cursor.execute(sql_script)

        # Save the table creation changes
        db.commit()

        print("Database tables created successfully!")

    except Exception as error:
        db.rollback()
        print(f"Database initialization failed: {error}")
        raise

    finally:

        # Close the connection generator
        try:
            next(db_generator)
        except StopIteration:
            pass
