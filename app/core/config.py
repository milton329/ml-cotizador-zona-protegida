from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Cotizador Zona Protegida"
    dataset_path: str = "dataset_zona_protegida.csv"
    models_dir: str = "models"

    model_config = {"env_file": ".env"}


settings = Settings()
