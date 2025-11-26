# from flask import render_template, request, redirect, session, url_for
#
# from models import Person
#
# def register_routes(app,db):
#
#     @app.route('/signup', methods = ['GET', 'POST'])
#     def signup():
#         # people = Person.query.all()
#         if request.method == 'POST':
#             try:
#                 name = request.form['name']
#                 email = request.form['email']
#                 password = request.form['password']
#                 age = request.form['age']
#                 mobile = request.form['mobile']
#                 cnic = request.form['cnic']
#
#                 new_person = Person(
#                     name=name,
#                     email=email,
#                     password=password,
#                     age=age,
#                     mobile=mobile,
#                     cnic=cnic
#
#                 )
#                 db.session.add(new_person)
#                 db.session.commit()
#                 return redirect('/login')
#
#             except Exception as e:
#                 db.session.rollback()
#                 print(f"Error: {e}")
#                 return "Error creating account. Please try again."
#         # GET request - show the signup form
#         return render_template('signup.html')
#
#     @app.route('/login', methods = ['GET', 'POST'])
#     def login():
#         if request.method == 'POST':
#             try:
#                 email = request.form['email']
#                 user =  Person.query.filter_by(email=email).first()
#                 if user:
#                     return redirect('/dashboard')
#                 else:
#                     # User not found
#                     return render_template('login.html', error="User not found. Please sign up first.")
#             except Exception as e:
#                 print(f"Login error: {e}")
#                 return render_template('login.html', error="Login failed. Please try again.")
#
#         return render_template('login.html')
#
#
#     @app.route('/dashboard')
#     def dashboard():
#         return render_template('home.html')
#
#     # @app.route('/logout')
#     # def logout():
#     #     session.pop('name', None)
#     #     return redirect('/login')

from flask import render_template, request, redirect, session, url_for, flash
import re
from models import Person


def register_routes(app, db):
    # Validation functions
    def validate_email(email):
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return re.match(pattern, email) is not None

    def validate_mobile(mobile):
        # Pakistani mobile number format: 03XXXXXXXXX
        pattern = r'^03[0-9]{9}$'
        return re.match(pattern, mobile) is not None

    def validate_cnic(cnic):
        # CNIC format: XXXXX-XXXXXXX-X
        pattern = r'^[0-9]{5}-[0-9]{7}-[0-9]{1}$'
        return re.match(pattern, cnic) is not None

    def validate_age(age):
        try:
            age_int = int(age)
            return 13 <= age_int <= 100
        except:
            return False

    def validate_password(password):
        # At least 8 characters, 1 uppercase, 1 lowercase, 1 number
        if len(password) < 8:
            return False, "Password must be at least 8 characters long"
        if not re.search(r'[A-Z]', password):
            return False, "Password must contain at least one uppercase letter"
        if not re.search(r'[a-z]', password):
            return False, "Password must contain at least one lowercase letter"
        if not re.search(r'[0-9]', password):
            return False, "Password must contain at least one number"
        return True, ""

    @app.route('/signup', methods=['GET', 'POST'])
    def signup():
        if request.method == 'POST':
            try:
                # Get form data
                name = request.form['name'].strip()
                email = request.form['email'].strip().lower()
                password = request.form['password']
                age = request.form['age']
                mobile = request.form['mobile'].strip()
                cnic = request.form['cnic'].strip()

                # Validations
                errors = []

                # Check if email already exists
                existing_user = Person.query.filter_by(email=email).first()
                if existing_user:
                    errors.append("Email already registered. Please use a different email.")

                # Validate email format
                if not validate_email(email):
                    errors.append("Please enter a valid email address.")

                # Validate password strength
                is_valid_password, password_error = validate_password(password)
                if not is_valid_password:
                    errors.append(password_error)

                # Validate mobile number
                if not validate_mobile(mobile):
                    errors.append("Please enter a valid Pakistani mobile number (03XXXXXXXXX).")

                # Validate CNIC
                if not validate_cnic(cnic):
                    errors.append("Please enter a valid CNIC (XXXXX-XXXXXXX-X).")

                # Validate age
                if not validate_age(age):
                    errors.append("Age must be between 13 and 100 years.")

                # Validate name
                if len(name) < 2:
                    errors.append("Name must be at least 2 characters long.")

                # If there are errors, return to form with errors
                if errors:
                    return render_template('signup.html', errors=errors)

                # Create new user if all validations pass
                new_person = Person(
                    name=name,
                    email=email,
                    password=password,  # In production, hash this password!
                    age=age,
                    mobile=mobile,
                    cnic=cnic
                )

                db.session.add(new_person)
                db.session.commit()

                # Store user in session
                session['user_id'] = new_person.id
                session['user_email'] = new_person.email
                session['user_name'] = new_person.name

                return redirect('/dashboard')

            except Exception as e:
                db.session.rollback()
                print(f"Error: {e}")
                return render_template('signup.html', errors=["An error occurred. Please try again."])

        return render_template('signup.html')

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            try:
                email = request.form['email'].strip().lower()
                password = request.form['password']  # Get password for validation

                user = Person.query.filter_by(email=email).first()

                if user:
                    # Check password (in production, use hashed passwords!)
                    if user.password == password:
                        # Store user in session
                        session['user_id'] = user.id
                        session['user_email'] = user.email
                        session['user_name'] = user.name
                        return redirect('/dashboard')
                    else:
                        return render_template('login.html', error="Invalid password.")
                else:
                    return render_template('login.html', error="User not found. Please sign up first.")

            except Exception as e:
                print(f"Login error: {e}")
                return render_template('login.html', error="Login failed. Please try again.")

        return render_template('login.html')

    @app.route('/dashboard')
    def dashboard():
        # Check if user is logged in
        if 'user_id' not in session:
            return redirect('/login')

        return render_template('home.html',
                               user_name=session.get('user_name', 'User'))

    @app.route('/logout')
    def logout():
        # Clear the session
        session.clear()
        return redirect('/login')