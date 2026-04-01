import socket

host = '127.0.0.1'
port = 12345

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    #Логирование
    try:
        s.connect((host, port))
        print(f"Подключение успешно установлено.")
    except ConnectionRefusedError:
        print(f"Ошибка: Сервер не доступен (отказ в подключении).")
    
    while True:
        message = input("\nВведите сообщение (или 'exit' для выхода): ")
        s.sendall(message.encode('utf-8'))
    
        if message.lower() == 'exit':
            print("Команда выхода отправлена. Ожидание подтверждения...")
        
        data = s.recv(1024)
            
        if not data:
            print("Сервер разорвал соединение неожиданно.")
            break
            
        response = data.decode('utf-8')
        print(f"Ответ сервера: '{response}'")
            
        if message.lower() == 'exit':
            print("Сеанс завершен.")
            break

print("Сокет клиента закрыт.")