import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from ml.trainer import train_and_save

if __name__ == "__main__":
    print("Entrenando modelo de cotizacion...")
    metrics = train_and_save(
        dataset_path="dataset_zona_protegida.csv",
        models_dir="models",
    )
    print("Entrenamiento completado:")
    print(f"  R\u00b2:   {metrics['r2']:.4f}")
    print(f"  MAE:  ${metrics['mae']:,.0f} COP")
    print(f"  RMSE: ${metrics['rmse']:,.0f} COP")
