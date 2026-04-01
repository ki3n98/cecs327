import socket

def main():
    # Prompt for IP and port (do not hardcode)
    host = input("Enter server IP address to bind: ")
    port = int(input("Enter port number: "))

    # Create TCP socket
    TCPSocket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    TCPSocket.bind((host, port))
    TCPSocket.listen(5)
    print(f"Server listening on {host}:{port}")

    while True:
        # Accept a new client connection
        incomingSocket, incomingAddress = TCPSocket.accept()
        print(f"Connection from: {incomingAddress}")

        while True:
            # Receive message from client
            myData = incomingSocket.recv(1000).decode("utf-8")
            if not myData:
                # Client disconnected
                break
            print(f"Received: {myData}")

            # Convert to uppercase and send back
            incomingSocket.send(myData.encode("utf-8"))

        incomingSocket.close()
        print("Client disconnected. Waiting for next connection...")

if __name__ == "__main__":
    main()
