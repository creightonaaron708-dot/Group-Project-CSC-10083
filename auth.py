from flask_login import LoginManager, UserMixin, login_user
from werkzeug.security import check_password_hash
from database import try_load_table

appLoginManager = LoginManager()

class Staff(UserMixin):
    def __init__(self, id, email, password):
        self.id = id
        self.email = email
        self.password = password

def init_login_manager(app):

    appLoginManager.init_app(app)
    appLoginManager.login_view = "login"

def validate_staff(staffData, password):

    if staffData != None and check_password_hash(staffData.password, password):
        login_user(create_staff_obj(staffData))

        return True

    return False

def create_staff_obj(staffData):

    return Staff(id=staffData.id, email=staffData.email, password=staffData.password)

@appLoginManager.user_loader
def load_staff(staffId):

    staffList = try_load_table("staff", { "id" : int(staffId)})

    if staffList != None:
        return create_staff_obj(staffList[0])

    return None
