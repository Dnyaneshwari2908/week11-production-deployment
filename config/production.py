class ProductionConfig:
    DEBUG = False
    SECRET_KEY = "production-secret-key"
    SQLALCHEMY_DATABASE_URI = "sqlite:///site.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False