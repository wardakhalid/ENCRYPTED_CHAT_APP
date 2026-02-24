{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "9dd803fc-a8eb-472e-bb44-a4d2be4503fc",
   "metadata": {},
   "outputs": [
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter your name:  Warda Khalid\n",
      " Hello\n"
     ]
    }
   ],
   "source": [
    "import socket\n",
    "import threading\n",
    "from cryptography.fernet import Fernet\n",
    "\n",
    "KEY = b'4iKWswp-rjzx4XO4rrxnYJ7t2TCpvOqL2zndM9rwYh4='\n",
    "cipher = Fernet(KEY)\n",
    "\n",
    "HOST = 'localhost'\n",
    "PORT = 55000\n",
    "\n",
    "client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)\n",
    "client.connect((HOST, PORT))\n",
    "\n",
    "nickname = input(\"Enter your name: \")\n",
    "\n",
    "def receive():\n",
    "    while True:\n",
    "        try:\n",
    "            encrypted = client.recv(4096)\n",
    "            if not encrypted:\n",
    "                break\n",
    "            message = cipher.decrypt(encrypted).decode()\n",
    "            print(message)\n",
    "        except:\n",
    "            print(\"Connection closed\")\n",
    "            client.close()\n",
    "            break\n",
    "\n",
    "def write():\n",
    "    while True:\n",
    "        msg = input(\"\")\n",
    "        full = f\"{nickname}: {msg}\"\n",
    "        encrypted = cipher.encrypt(full.encode())\n",
    "        client.send(encrypted)\n",
    "\n",
    "threading.Thread(target=receive).start()\n",
    "threading.Thread(target=write).start()"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "bbd3798c-e391-4240-bf85-dfed43eaa2ac",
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
