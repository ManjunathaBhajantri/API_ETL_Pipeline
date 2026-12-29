from db_connection_api import get_connection_api
import logging

def load_users(valid_users):

    if not valid_users:
        logging.error("Loading Valid User Is Failed.")
        return None
    else:
        connection = get_connection_api()

        if connection is None:
            logging.error("Database Connection Is Failed.")
            return None
        cursor = None
        existing_Ids = set()
        record_to_update = []
        record_to_insert = []
        update_users = []
        insert_users = []
        try:
            load_user = [
                (
                    user["user_id"],
                    user["name"],
                    user["username"],
                    user["email"],
                    user["city"]
                ) 
                for user in valid_users
            ]
            cursor = connection.cursor()
            cursor.execute("""select user_id from dbo.API_Users;""")
            rows = cursor.fetchall()

            for row in rows:
                 existing_Ids.add(row[0])
            for record in load_user:
                if record[0] in existing_Ids:
                    record_to_update.append(record)
                else:
                    record_to_insert.append(record)
                    existing_Ids.add(record[0])

            for record in record_to_update:
                update_user = (
                    record[1],
                    record[2],
                    record[3],
                    record[4],
                    record[0]
                )
                update_users.append(update_user)
            for record in record_to_insert:
                insert_users.append(record)

            if update_users:
                cursor.fast_executemany = True
                cursor.executemany("""
                UPDATE dbo.API_Users
                SET 
                    name = ?,
                    username = ?,
                    email = ?,
                    city = ?
                where user_id = ? 
                 """,update_users)
            if insert_users:
                cursor.fast_executemany = True
                cursor.executemany("""INSERT INTO dbo.API_Users(user_id,name,username,email,city) 
                VALUES(?,?,?,?,?)""",insert_users)
            insert_users_count = len(insert_users)
            update_users_count = len(update_users)
            connection.commit()
            logging.info("User Record Loaded Successfully...")
            logging.info(f"Inserted Users {insert_users_count} Records.")
            logging.info(f"Updated Users {update_users_count} Records...")

            return insert_users_count , update_users_count 

        except Exception as error:
            if connection is not None:
                try:
                    connection.rollback()
                except Exception as rollback_error:
                    logging.error(f"Failed To RollBack:{rollback_error}")
            logging.error(f"Failed To Load Users{error}")
            return None
        finally:
            try:
                if cursor is not None:
                   cursor.close()
            finally:
                connection.close()
            

