from database.DB_connect import DBConnect
from model.artist import Artist

class DAO:

    @staticmethod
    def get_all_artists():
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT *
                FROM artist a
                """
        cursor.execute(query)
        for row in cursor:
            artist = Artist(id=row['id'], name=row['name'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_artisti_filtrati(n_alb):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                    SELECT ar.id, ar.name, COUNT(al.id) AS conteggio
                    FROM album al, artist ar
                    WHERE al.artist_id = ar.id
                    GROUP BY ar.id, ar.name
                    HAVING COUNT(al.id) >= %s;
                    """
        cursor.execute(query, (n_alb,))
        for row in cursor:
            nodo = Artist(id=row['id'], name=row['name'])
            result.append(nodo)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_edges():
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                    select al1.artist_id as a1, al2.artist_id as a2, COUNT(distinct t1.genre_id) as peso
                    from track t1, track t2, album al1, album al2
                    where t1.album_id  = al1.id and t2.album_id = al2.id
                    and t1.genre_id = t2.genre_id and al1.artist_id < al2.artist_id 
                    group by al1.artist_id , al2.artist_id 
                        """
        cursor.execute(query)
        for row in cursor:
            arco = (row["a1"], row["a2"], row["peso"])
            result.append(arco)
        cursor.close()
        conn.close()
        return result