import socket

host = '127.0.0.1'
port = 12345

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((host, port))
    s.listen()
    print(f"Сервер запущен и ожидает подключения на {host} : {port}...")

    conn, addr = s.accept()
    with conn:
        print(f"Подключен клиент: {addr}")
        while True:
            data = conn.recv(1024)
            if not data:
                print("Клиент разорвал соединение ")
                break
            message = data.decode('utf-8')
            print(f"[СЕРВЕР] Получено: '{message}' (байт: {len(data)})")
                
            if message.lower() == 'exit':
                print("[СЕРВЕР] Получена команда выхода. Завершение работы.")
                response = "Сервер завершает работу. До свидания!"
                conn.sendall(response.encode('utf-8'))
                break

            processed_message = message.upper()
            response = f"ЭХО: {processed_message}"
                
            conn.sendall(response.encode('utf-8'))
            print(f"Отправлено: '{response}'")

print("Сокет сервера закрыт.")