from database.DB_connect import DBConnect
from model.stazione import Stazione
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    @staticmethod
    def get_all_stazioni(anno):
        """
        Restituisce tutte le stazioni
        :return: un dizionario di tutte le stazioni
        """
        conn = DBConnect.get_connection()
        result = {}

        cursor = conn.cursor(dictionary=True)
        query = """SELECT DISTINCT stazione.id, stazione.nome, stazione.localita 
                   FROM stazione, tratta
                   WHERE (stazione.id = tratta.id_stazione1 OR stazione.id = tratta.id_stazione2)
                         AND tratta.anno <= %s"""

        cursor.execute(query, (anno,))

        for row in cursor:
            result[row["id"]] = Stazione(**row)

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_tratte(anno):
        """
        Restituisce tutte le tratte
        :return: lista di tutte le tratte
        """
        conn = DBConnect.get_connection()
        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT id, id_stazione1, id_stazione2 
                   FROM tratta
                   WHERE tratta.anno <= %s"""

        cursor.execute(query, (anno,))

        for row in cursor:
            result.append(Tratta(**row))

        cursor.close()
        conn.close()
        return result


