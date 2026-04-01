import socket
import ipaddress

def client_program():
    # Prompt user for server IP and port
    host = input("Enter server IP address: ")
    port_str = input("Enter port number: ")

    # Validate IP address
    try:
        ipaddress.ip_address(host)
    except ValueError:
        print("Error: Invalid IP address.")
        return

    # Validate port number
    try:
        port = int(port_str)
        if port < 1 or port > 65535:
            raise ValueError
    except ValueError:
        print("Error: Invalid port number. Must be between 1 and 65535.")
        return

    # Create TCP socket and connect to server
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client_socket.connect((host, port))
    except ConnectionRefusedError:
        print("Error: Connection refused. Make sure the server is running.")
        return

    print("Connected to server. Type your message (or 'quit' to exit):")

    # Loop to send multiple messages
    while True:
        message = input("Enter message: ")
        if message.lower() == "quit":
            break

        client_socket.send(message.encode("utf-8"))

        # Receive and display the server's response
        data = client_socket.recv(1024).decode("utf-8")
        print(f"Server response: {data}")

    client_socket.close()

if __name__ == '__main__':
    client_program()
