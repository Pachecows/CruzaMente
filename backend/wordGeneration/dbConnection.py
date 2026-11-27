from dbCodes import dbname, user, password, host, port 
import psycopg2



def dbEntry():
    try:
        connection = psycopg2.connect(
            dbname=dbname(),
            user=user(),
            password=password(),
            host=host(),
            port=port()
        )

        cursor = connection.cursor()
        return connection, cursor

    except Exception as erro:
        print("Erro ao ligar à base de dados:", erro)

