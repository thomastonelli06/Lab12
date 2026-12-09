from database.DB_connect import DBConnect
from model.magazzino import Magazzino


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO
    def get_nodi(self):
        cnx = DBConnect().get_connection()
        result = {}
        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM magazzino"
        cursor.execute(query)
        for row in cursor:
            magazzino = Magazzino(**row)
            result[magazzino.id] = magazzino

        return result

    def get_archi(self, anno):
        cnx = DBConnect().get_connection()
        result = {}
        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM rotta WHERE anno <= %s"
        cursor.execute(query, (anno,))

        for row in cursor:
            id_magazz1 = row["id_magazzino1"]
            magazz1 =
            magazzino = Magazzino(**row)
            result[magazzino.id] = magazzino

        return result

