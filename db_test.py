from db import open_ssh_tunnel, get_db_conn

def test_db_connection():
    print("▶ SSH 터널 연결 시도")

    try:
        with open_ssh_tunnel() as tunnel:
            tunnel.start()
            print(f"✔ SSH OK (local port: {tunnel.local_bind_port})")

            print("▶ MySQL 연결 시도")
            conn = get_db_conn(tunnel)

            try:
                print("✔ MySQL 연결 성공")
                with conn.cursor() as cursor:
                    cursor.execute("SELECT 1")
                    print("✔ SELECT 1:", cursor.fetchone())
            finally:
                conn.close()
                print("✔ MySQL 연결 종료")

    except Exception as e:
        print("❌ DB 연결 실패")
        print(e)

if __name__ == "__main__":
    test_db_connection()
