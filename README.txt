Microburbs – For Sale Explorer
=================================

Quick start
-----------
1) Open a terminal in this folder and run a local server:

   Python 3:
     python3 -m http.server 5500
   Then open http://localhost:5500/index.html

If the API is blocked by CORS
-----------------------------
1) Install deps and start the proxy:
     pip install flask flask-cors requests
     python proxy.py

2) Edit index.html and change the API constant near the top:
     const API = "http://localhost:5050/proxy";

3) Refresh your browser.
