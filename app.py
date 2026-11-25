import yaml
from flask import Flask
from app import db  # Імпортуємо db з нашого пакету app

app = Flask(__name__)

# Зчитування конфігурації
with open('app/config/app.yml', 'r') as file:
    config = yaml.safe_load(file)
    db_config = config['database']

app.config['SQLALCHEMY_DATABASE_URI'] = (
    f"mysql+mysqlconnector://{db_config['user']}:{db_config['password']}"
    f"@{db_config['host']}:{db_config['port']}/{db_config['db_name']}"
)
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Прив'язуємо ініціалізовану db до нашого Flask-додатка
db.init_app(app)

# Імпортуємо всі домени ПІСЛЯ ініціалізації db
from app.my_project.auth.domain.user import User
from app.my_project.auth.domain.address import Address
from app.my_project.auth.domain.watch_model import WatchModel
from app.my_project.auth.domain.feature import Feature
from app.my_project.auth.domain.watch_model_feature import WatchModelFeature
from app.my_project.auth.domain.watch import Watch
from app.my_project.auth.domain.watch_note import WatchNote
from app.my_project.auth.domain.alert_type import AlertType
from app.my_project.auth.domain.alert_history import AlertHistory
from app.my_project.auth.domain.emergency_contact import EmergencyContact
from app.my_project.auth.domain.watch_hardware_settings import WatchHardwareSettings
from app.my_project.auth.domain.heart_rate_log import HeartRateLog
from app.my_project.auth.domain.location_log import LocationLog
from app.my_project.auth.domain.battery_log import BatteryLog

# Реєстрація всіх Blueprint
from app.my_project.auth.route.user_route import user_bp
from app.my_project.auth.route.address_route import address_bp
from app.my_project.auth.route.watch_model_route import watch_model_bp
from app.my_project.auth.route.feature_route import feature_bp
from app.my_project.auth.route.watch_route import watch_bp
from app.my_project.auth.route.watch_note_route import watch_note_bp
from app.my_project.auth.route.alert_type_route import alert_type_bp
from app.my_project.auth.route.alert_history_route import alert_history_bp
from app.my_project.auth.route.emergency_contact_route import emergency_contact_bp
from app.my_project.auth.route.watch_hardware_settings_route import watch_hardware_settings_bp
from app.my_project.auth.route.heart_rate_log_route import heart_rate_log_bp
from app.my_project.auth.route.location_log_route import location_log_bp
from app.my_project.auth.route.battery_log_route import battery_log_bp
from app.my_project.auth.route.stored_procedures_route import sp_bp

app.register_blueprint(user_bp)
app.register_blueprint(address_bp)
app.register_blueprint(watch_model_bp)
app.register_blueprint(feature_bp)
app.register_blueprint(watch_bp)
app.register_blueprint(watch_note_bp)
app.register_blueprint(alert_type_bp)
app.register_blueprint(alert_history_bp)
app.register_blueprint(emergency_contact_bp)
app.register_blueprint(watch_hardware_settings_bp)
app.register_blueprint(heart_rate_log_bp)
app.register_blueprint(location_log_bp)
app.register_blueprint(battery_log_bp)
app.register_blueprint(sp_bp)

# Створення таблиць
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)
