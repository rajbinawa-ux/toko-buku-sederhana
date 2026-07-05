from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    
    db.init_app(app)
    
    # Impor model agar tabel terbaca
    from app import models
    
    # --- DAFTARKAN BLUEPRINT DI SINI ---
    from app.routes.auth import auth
    from app.routes.buku import buku
    from app.routes.dashboard import dashboard
    from app.routes.transaksi import transaksi

    app.register_blueprint(auth)
    app.register_blueprint(buku)
    app.register_blueprint(dashboard)
    app.register_blueprint(transaksi)
    
    return app