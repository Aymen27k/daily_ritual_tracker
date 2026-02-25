from datetime import datetime, timedelta
from dotenv import load_dotenv
import os
from flask import Flask, render_template, redirect, url_for, request, session, flash
from database import db
from models import Ritual, User
from ritual_form import RitualForm
from auth_routes import auth
from flask_login import LoginManager, login_required, current_user, logout_user

load_dotenv()

# --- INITIALIZATION ---
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv("POSTGRES_URL")

# SECURITY: Set session lifetime to 2 hours (or 1 minute for your current test)
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(hours=2)

db.init_app(app)
app.register_blueprint(auth)

login_manager = LoginManager()
login_manager.init_app(app)


# This prevents the "401 Unauthorized" page and redirects to login instead
login_manager.login_view = "auth.login"
login_manager.login_message = "Identity session expired. Please re-verify."
login_manager.login_message_category = "info"

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(user_id)

# --- SMART FOOTER CONTEXT ---
@app.context_processor
def inject_year():
    """Makes {{ current_year }} available in all templates automatically."""
    return {'current_year': datetime.utcnow().year}

with app.app_context():
    db.create_all()

# --- RECOVERY LOGIC ---
def fix_existing_timestamps():
    """Converts old string-based dates into sortable TIMESTAMP objects."""
    rituals = Ritual.query.filter(Ritual.ritual_date == None).all()
    for r in rituals:
        try:
            combined_str = f"{r.date} {r.begin_time}"
            r.ritual_date = datetime.strptime(combined_str, "%d %B, %Y %H:%M")
        except Exception:
            continue
    db.session.commit()

# --- ROUTES ---

@app.route("/")
def home():
    if current_user.is_authenticated:
        return redirect(url_for('user_hub'))
    return render_template("index.html")

@app.route("/user_hub")
@login_required
def user_hub():
    # Refresh the session timer on every interaction
    session.permanent = True
    return render_template("user_hub.html")

@app.route("/add", methods=['GET','POST'])
@login_required
def add_ritual():
    session.permanent = True
    form = RitualForm()
    if form.validate_on_submit():
        session_start = form.begin_time.data.strip()
        session_end = form.finish_time.data.strip()
        extra_comment = form.comment.data.strip()
        
        now = datetime.now()
        date_str = now.strftime("%d %B, %Y")
        
        try:
            combined_dt = datetime.strptime(f"{now.strftime('%Y-%m-%d')} {session_start}", "%Y-%m-%d %H:%M")
        except Exception:
            combined_dt = now

        new_ritual = Ritual(
            user_id=current_user.id,
            date=date_str, 
            begin_time=session_start, 
            finish_time=session_end,
            comment=extra_comment,
            ritual_date=combined_dt 
        )
        
        db.session.add(new_ritual)
        db.session.commit()
        return redirect(url_for('view_rituals'))

    return render_template("add_ritual.html", form=form)

@app.route("/view_rituals")
@login_required
def view_rituals():
    session.permanent = True
    fix_existing_timestamps() 
    
    sort_order = request.args.get('sort', 'desc')
    year = request.args.get('year', '')
    month = request.args.get('month', '')

    query = Ritual.query.filter_by(user_id=current_user.id)

    if year:
        query = query.filter(Ritual.date.contains(year))
    if month:
        months = ["January", "February", "March", "April", "May", "June",
                  "July", "August", "September", "October", "November", "December"]
        month_name = months[int(month)-1]
        query = query.filter(Ritual.date.contains(month_name))

    if sort_order == 'asc':
        rituals = query.order_by(Ritual.ritual_date.asc()).all()
    else:
        rituals = query.order_by(Ritual.ritual_date.desc()).all()

    return render_template("view_rituals.html", rituals=rituals, sort_order=sort_order, year=year, month=month)

@app.route("/edit_ritual/<int:ritual_id>", methods=['GET','POST'])
@login_required
def edit_ritual(ritual_id):
    session.permanent = True
    ritual_to_edit = db.session.query(Ritual).filter_by(id=ritual_id, user_id=current_user.id).first_or_404()
    form = RitualForm(obj=ritual_to_edit)

    if form.validate_on_submit():
        ritual_to_edit.begin_time = form.begin_time.data
        ritual_to_edit.finish_time = form.finish_time.data
        ritual_to_edit.comment = form.comment.data
        
        try:
            combined_str = f"{ritual_to_edit.date} {ritual_to_edit.begin_time}"
            ritual_to_edit.ritual_date = datetime.strptime(combined_str, "%d %B, %Y %H:%M")
        except Exception:
            pass

        db.session.commit()
        return redirect(url_for('view_rituals'))
    return render_template("edit_ritual.html", form=form, ritual_id=ritual_id)

@app.route("/delete/<int:ritual_id>")
@login_required
def delete_ritual(ritual_id):
    session.permanent = True
    ritual_to_delete = db.session.query(Ritual).filter_by(id=ritual_id, user_id=current_user.id).first_or_404()
    db.session.delete(ritual_to_delete)
    db.session.commit()
    return redirect(url_for('view_rituals'))

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000, debug=True)
