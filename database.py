from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData, select, insert, update, delete
from sqlalchemy.exc import SQLAlchemyError
import operator as op

db = SQLAlchemy()
dbMetadata = MetaData()

def init_db(app):

    db.init_app(app)

    with app.app_context():
        dbMetadata.reflect(bind=db.engine)

def try_load_table(tableName, conditions=None, operator=op.eq):

    try:
        table = dbMetadata.tables[tableName]
        selectQuery = select(table)

        if conditions != None:
            for column, value in conditions.items():
                selectQuery = selectQuery.where(operator(table.c[column], value)) ## by default, this just means "table.c[column] == value"

        tableResults = db.session.execute(selectQuery)
        tableData = tableResults.fetchall()

        if tableData == []:
            return None

        return tableData
    
    except SQLAlchemyError as e:
        db.session.rollback()
        print(f"Error while selecting/loading from database: {e}")

        return None

def try_insert_into_table(tableName, data):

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

def try_update_table(tableName, conditions, data):

    try:
        table = dbMetadata.tables[tableName]
        updateQuery = update(table)

        for column, value in conditions.items():
            updateQuery = updateQuery.where(table.c[column] == value)

        updateQuery = updateQuery.values(**data)

        db.session.execute(updateQuery)
        db.session.commit()

        return True

    except SQLAlchemyError as e:
        db.session.rollback()
        print(f"Error while updating database: {e}")

        return False

def try_delete_from_table(tableName, conditions):

    try:
        table = dbMetadata.tables[tableName]
        deleteQuery = delete(table)

        for column, value in conditions.items():
            deleteQuery = deleteQuery.where(table.c[column] == value)

        db.session.execute(deleteQuery)
        db.session.commit()

        return True

    except SQLAlchemyError as e:
        db.session.rollback()
        print(f"Error while deleting from database: {e}")
    
        return False