from database import get_connection


def inserisci_auto(marca, modello, anno, prezzo):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        sql = """
            INSERT INTO auto
            (marca, modello, anno, prezzo)
            VALUES (%s, %s, %s, %s)
        """

        cursor.execute(sql, (
            marca, modello, anno, prezzo
        ))

        conn.commit()
        return cursor.lastrowid

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


def leggi_automobili():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)

    try:
        cursor.execute("SELECT * FROM auto")
        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()


def modifica_auto(id, marca, modello, anno, prezzo):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        sql = """
            UPDATE auto
            SET marca = %s, modello = %s, anno = %s, prezzo = %s
            WHERE id = %s
        """

        cursor.execute(sql, (
            marca, modello, anno, prezzo, id
        ))
        conn.commit()

        return cursor.rowcount

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


def elimina_auto(id):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        sql = "DELETE FROM auto WHERE id = %s"

        cursor.execute(sql, (id,))
        conn.commit()

        return cursor.rowcount

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()