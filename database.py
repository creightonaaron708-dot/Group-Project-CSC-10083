from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData, select, insert, update, delete
from sqlalchemy.exc import SQLAlchemyError
import operator as op

db = SQLAlchemy()
dbMetadata = MetaData()

def init_db(app: object):
    """
    Initiates SQLAlchemy, and loads the database into the provided app.

    Parameters:
        app (object): Flask object associated with the app
    """

    db.init_app(app)

    with app.app_context():
        dbMetadata.reflect(bind=db.engine)

def try_load_table(tableName: str, search: dict=None, operator=op.eq):
    """
        Queries the database and returns the result associated with the given conditions (if any)
    
        Parameters:
            tableName (str): Name of the table being accessed
            search (dict): The key (column name) and value (column value) to use in the query search (leave empty to search whole table)
            operator (function): The operator to use in the query search (provide operator from the operator module) - default is an "==" comparison between the conditions

        Returns:
            Sequence: list containing the table rows matching the conditions
    """

    try:
        table = dbMetadata.tables[tableName]
        selectQuery = select(table)

        if search != None:
            for column, value in search.items():
                selectQuery = selectQuery.where(operator(table.c[column], value)) ## by default, this just means "table.c[column] == value"

        tableResults = db.session.execute(selectQuery)
        tableData = tableResults.fetchall()

        return tableData
    
    except SQLAlchemyError as e:
        db.session.rollback()
        print(f"Error while selecting/loading from database: {e}")

        return None

def try_insert_into_table(tableName: str, data: dict):
    """
        Inserts the given data into the given table
        
        Parameters:
            tableName (str): Name of the table being accessed
            data (dict): The key (column name) and value (column value) to use in the insertion.
    
        Returns:
            bool: True if insertion was successful, False if otherwise
    """

    try:
        table = dbMetadata.tables[tableName]
        insertQuery = insert(table).values(**data)

        db.session.execute(insertQuery)
        db.session.commit()

        return True

    except SQLAlchemyError as e:
        db.session.rollback()
        print(f"Error while inserting into database: {e}")

        return False

def try_update_table(tableName: str, rowSearch: dict, data: dict):
    """
        Updates the row in the table with the given data
        
        Parameters:
            tableName (str): Name of the table being accessed
            rowSearch (dict): The key (column name) and value (column value) used to search and retrieve the required row
            data (dict): The data (value) to supply to the given row column (key)
    
        Returns:
            bool: True if update was successful, False if otherwise
        """

    try:
        table = dbMetadata.tables[tableName]
        updateQuery = update(table)

        for column, value in rowSearch.items():
            updateQuery = updateQuery.where(table.c[column] == value)

        updateQuery = updateQuery.values(**data)

        db.session.execute(updateQuery)
        db.session.commit()

        return True

    except SQLAlchemyError as e:
        db.session.rollback()
        print(f"Error while updating database: {e}")

        return False