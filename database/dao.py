from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from model.rotta import Rotta


class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """
    # TODO
    def get_magazzini(self):
        cnx = DBConnect.get_connection()
        result = {}
        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM magazzino"
        cursor.execute(query)
        for row in cursor:
            magazzino = Magazzino(**row)
            result[magazzino.id] = magazzino

        return result

    def get_rotte(self, anno):
        cnx = DBConnect.get_connection()
        result = {}
        cursor = cnx.cursor(dictionary=True)
        query = "SELECT * FROM rotta WHERE anno <= %s"
        cursor.execute(query, (anno,))

        magazzini = self.get_magazzini()
        result = {}

        for row in cursor:
            magazz1 = magazzini[row["id_magazzino1"]]
            magazz2 = magazzini[row["id_magazzino2"]]
            rotta = Rotta(
                id=row["id"],
                id_magazzino1=magazz1,
                id_magazzino2=magazz2,
                distanza=row["distanza"],
                tipo_strada=row["tipo_strada"],
                durata=row["durata"],
                anno=row["anno"]
            )
            result[rotta.id] = rotta

        return result






