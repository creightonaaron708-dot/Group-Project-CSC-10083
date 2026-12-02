from flask_login import LoginManager, UserMixin, login_user
from werkzeug.security import check_password_hash
from database import try_load_table

appLoginManager = LoginManager()

class Staff(UserMixin):
    def __init__(self, id, email, password):
        self.id = id
        self.email = email
        self.password = password

def init_login_manager(app: object):
    """
        Initiates the app login manager, and configures it onto the provided app
    
        Parameters:
            app (object): Flask object associated with the app
    """

    appLoginManager.init_app(app)
    appLoginManager.login_view = "login"

def validate_staff(staffData: object, password: str):
    """
        Ensures that the given data row is valid, and that the input password matches the hashed password in the data row
    
        Parameters:
            staffData (object): Database row containing staff data
            password (str): The unhashed input password

        Returns:
            True if the staff object was successfully created and user logged in, False if otherwise
    """

    if staffData != None and check_password_hash(staffData.password, password):
        login_user(create_staff_obj(staffData))

        return True

    return False

def create_staff_obj(staffData: object):
    """
        Creates the staff object to be stored in the user session using data row values
    
        Parameters:
            staffData (object): Data row to have its values extracted from

        Returns:
            Object: Staff object containing the ID, email and password to be used in the user session
    """ 

    return Staff(id=staffData.id, email=staffData.email, password=staffData.password)

@appLoginManager.user_loader
def load_staff(staffId: str):
    """
        Creates and loads the staff object associated with the user session's staff ID
    
        Parameters:
            staffID (str): The staff's row ID

        Returns:
            Object: Staff object containing the ID, email and password to be used in the user session
            None: Only if the staff ID is not present in the database
    """

    staffList = try_load_table("staff", { "id" : int(staffId)})

    if staffList != None:
        return create_staff_obj(staffList[0])

    return None
