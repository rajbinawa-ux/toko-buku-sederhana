from flask import Blueprint, render_template, request, redirect
from app.models import User
from app import db
from werkzeug.security import generate_password_hash, check_password_hash

auth = Blueprint('auth', __name__)

@auth.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        user = User(
            username=request.form['username'],
            password=generate_password_hash(request.form['password']),
            role='admin'
        )
        db.session.add(user)
        db.session.commit()
        return redirect('/login')

    return render_template('register.html')