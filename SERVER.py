{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "df6f41cd-1344-4743-9f51-a0eb46b6800c",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Requirement already satisfied: cryptography in c:\\users\\lenovo 14\\anaconda3\\lib\\site-packages (43.0.0)\n",
      "Requirement already satisfied: cffi>=1.12 in c:\\users\\lenovo 14\\anaconda3\\lib\\site-packages (from cryptography) (1.17.1)\n",
      "Requirement already satisfied: pycparser in c:\\users\\lenovo 14\\anaconda3\\lib\\site-packages (from cffi>=1.12->cryptography) (2.21)\n",
      "Note: you may need to restart the kernel to use updated packages.\n"
     ]
    }
   ],
   "source": [
    "pip install cryptography"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "8e6f16df-9d2f-4419-9ef3-4c71f999c33e",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "b'4iKWswp-rjzx4XO4rrxnYJ7t2TCpvOqL2zndM9rwYh4='\n"
     ]
    }
   ],
   "source": [
    "from cryptography.fernet import Fernet\n",
    "print(Fernet.generate_key())"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "c473d566-221c-4a01-9c5d-18b9c3c6b44c",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "[SERVER STARTED]\n",
      "[NEW CONNECTION] ('127.0.0.1', 53340)\n",
      "[MESSAGE from ('127.0.0.1', 53340)] Warda: Warda\n",
      "[NEW CONNECTION] ('127.0.0.1', 49963)\n",
      "[MESSAGE from ('127.0.0.1', 49963)] Warda Khalid: Hello\n",
      "[DISCONNECTED] ('127.0.0.1', 53340)\n"
     ]
    }
   ],
   "source": [
    "import socket\n",
    "import threading\n",
    "from cryptography.fernet import Fernet\n",
    "\n",
    "# Generate once and paste same key in client\n",
    "# print(Fernet.generate_key())\n",
    "KEY = b'4iKWswp-rjzx4XO4rrxnYJ7t2TCpvOqL2zndM9rwYh4='\n",
    "cipher = Fernet(KEY)\n",
    "\n",
    "HOST = 'localhost'\n",
    "PORT = 55000\n",
    "\n",
    "server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)\n",
    "server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)\n",
    "server.bind((HOST, PORT))\n",
    "server.listen()\n",
    "\n",
    "clients = []\n",
    "\n",
    "def broadcast(message, sender=None):\n",
    "    for client in clients:\n",
    "        if client != sender:\n",
    "            try:\n",
    "                client.send(message)\n",
    "            except:\n",
    "                clients.remove(client)\n",
    "\n",
    "def handle_client(client, addr):\n",
    "    print(f\"[NEW CONNECTION] {addr}\")\n",
    "    while True:\n",
    "        try:\n",
    "            encrypted = client.recv(4096)\n",
    "            if not encrypted:\n",
    "                break\n",
    "\n",
    "            # decrypt for logging only\n",
    "            try:\n",
    "                decrypted = cipher.decrypt(encrypted).decode()\n",
    "                print(f\"[MESSAGE from {addr}] {decrypted}\")\n",
    "            except:\n",
    "                print(\"[DECRYPT ERROR]\")\n",
    "\n",
    "            broadcast(encrypted, client)\n",
    "\n",
    "        except:\n",
    "            break\n",
    "\n",
    "    clients.remove(client)\n",
    "    client.close()\n",
    "    print(f\"[DISCONNECTED] {addr}\")\n",
    "\n",
    "def start():\n",
    "    print(\"[SERVER STARTED]\")\n",
    "    while True:\n",
    "        client, addr = server.accept()\n",
    "        clients.append(client)\n",
    "        thread = threading.Thread(target=handle_client, args=(client, addr))\n",
    "        thread.start()\n",
    "\n",
    "start()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "8fec9fcc-c2fc-412a-8c5f-69489c40561d",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.12.7"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
