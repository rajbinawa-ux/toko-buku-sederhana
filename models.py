from app import db
from flask_login import UserMixin
from datetime import datetime

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50))
    password = db.Column(db.String(255))
    role = db.Column(db.String(20))  # admin/kasir


class Buku(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    judul = db.Column(db.String(100))
    penulis = db.Column(db.String(100))
    harga = db.Column(db.Integer)
    stok = db.Column(db.Integer)


class Transaksi(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    tanggal = db.Column(db.DateTime, default=datetime.utcnow)
    total = db.Column(db.Integer)


class DetailTransaksi(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    transaksi_id = db.Column(db.Integer, db.ForeignKey('transaksi.id'))
    buku_id = db.Column(db.Integer, db.ForeignKey('buku.id'))
    jumlah = db.Column(db.Integer)
    subtotal = db.Column(db.Integer)